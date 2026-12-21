# Runs only on the authorized SQ10 DC-CYPHER lab host as a local SYSTEM task.
# This intentionally frees TCP/445 and TCP/389 for one bounded CA callback test.
# A separate scheduled watchdog invokes SQ10-Recover-ParentDC.ps1 if this fails.

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][System.Net.IPAddress]$ListenerIp,
    [string]$BaseDirectory = 'C:\ProgramData\SQ10-DC-CYPHER-Recovery'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$base = $BaseDirectory
$listener = Join-Path $base 'SQ10-Temp-Listener'
$recovery = Join-Path $base 'SQ10-Recover-ParentDC.ps1'
$wrapper = Join-Path $listener 'run_windows.py'
$python = Join-Path $listener 'python.exe'
$secrets = Join-Path $listener 'secrets.json'
$workdir = Join-Path $base 'poc-output'
$statusPath = Join-Path $base 'poc-status.txt'
$baseline = Join-Path $base 'baseline.json'
$watchdogName = 'SQ10-DC-CYPHER-Recovery'
$pocProcess = $null

function Write-Status([string]$message) {
    try {
        Add-Content -LiteralPath $statusPath -Value ('{0:o} {1}' -f [DateTime]::UtcNow, $message) -Encoding UTF8 -ErrorAction Stop
    }
    catch { } # Logging must never prevent local service recovery.
}

function Stop-LabService([string]$name) {
    $service = Get-Service -Name $name -ErrorAction Stop
    if ($service.Status -eq 'Stopped') { Write-Status "$name already stopped by dependency handling"; return }
    if ($service.Status -ne 'Running') { throw "Unexpected initial state $name=$($service.Status)" }
    Write-Status "Stopping $name"
    Stop-Service -Name $name -Force -ErrorAction Stop
    $service = Get-Service -Name $name -ErrorAction Stop
    $service.WaitForStatus('Stopped', [TimeSpan]::FromSeconds(90))
    Write-Status "Stopped $name"
}

try {
    Set-Content -LiteralPath $statusPath -Value ('{0:o} Starting bounded SQ10 test' -f [DateTime]::UtcNow) -Encoding UTF8
    foreach ($path in @($recovery, $wrapper, $python, $secrets)) {
        if (-not (Test-Path -LiteralPath $path)) { throw "Required file missing: $path" }
    }
    if (Test-Path -LiteralPath $baseline) { throw 'Existing baseline; refusing to overwrite it' }
    if ((Get-Service -Name Schedule).Status -ne 'Running') { throw 'Task Scheduler is not running' }
    New-Item -ItemType Directory -Path $workdir -Force | Out-Null

    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $recovery -CaptureOnly -StateDirectory $base -ListenerScriptPath $wrapper
    if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $baseline)) { throw "Baseline capture failed: $LASTEXITCODE" }
    Write-Status 'Service baseline captured'

    $start = (Get-Date).AddMinutes(10).ToString('HH:mm')
    $watchdogCommand = "powershell.exe -NoProfile -ExecutionPolicy Bypass -File `"$recovery`" -StateDirectory `"$base`""
    $createOutput = & schtasks.exe /Create /SC MINUTE /MO 1 /ST $start /DU '00:30' /TN $watchdogName /TR $watchdogCommand /RU SYSTEM /RL HIGHEST /F 2>&1
    if ($LASTEXITCODE -ne 0) { throw "Watchdog creation failed: $createOutput" }
    $nextRun = (Get-ScheduledTaskInfo -TaskName $watchdogName -ErrorAction Stop).NextRunTime
    if ($nextRun -le (Get-Date).AddMinutes(7)) { throw "Watchdog next run is too early: $nextRun" }
    Write-Status "Watchdog armed next=$($nextRun.ToString('o'))"

    & sc.exe config LanmanServer 'start=' disabled | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "Could not temporarily disable LanmanServer triggers: $LASTEXITCODE" }
    Write-Status 'LanmanServer startup temporarily Disabled; baseline retains original mode'
    Stop-LabService 'LanmanServer'
    Stop-LabService 'srv2'
    Stop-LabService 'srvnet'
    Stop-LabService 'NTDS'
    $blocked = @()
    for ($attempt = 1; $attempt -le 12; $attempt++) {
        $blocked = @(Get-NetTCPConnection -State Listen -ErrorAction SilentlyContinue | Where-Object { $_.LocalPort -in @(445, 389) })
        if ($blocked.Count -eq 0) { break }
        $serviceStates = (Get-Service -Name LanmanServer,srv2,srvnet,NTDS | ForEach-Object { "$($_.Name)=$($_.Status)" }) -join ','
        Write-Status "Ports still occupied on check $attempt; services=$serviceStates; listeners=$(($blocked | ForEach-Object { "$($_.LocalAddress):$($_.LocalPort):$($_.OwningProcess)" }) -join ',')"
        Start-Sleep -Seconds 3
    }
    if ($blocked.Count -gt 0) {
        throw "Port still occupied: $(($blocked | ForEach-Object { "$($_.LocalPort):$($_.OwningProcess)" }) -join ',')"
    }
    Write-Status 'TCP/445 and TCP/389 are free; starting one CA callback test'

    $pocProcess = Start-Process -FilePath $python -ArgumentList @($wrapper, '--secrets', $secrets, '--listener', $ListenerIp.ToString(), '--workdir', $workdir) -WorkingDirectory $workdir -WindowStyle Hidden -PassThru
    try {
        Wait-Process -Id $pocProcess.Id -Timeout 300 -ErrorAction Stop
        $pocProcess.Refresh()
        Write-Status "PoC process exited code=$($pocProcess.ExitCode)"
    }
    catch {
        Write-Status "PoC wait failed or timed out: $_"
        if (-not $pocProcess.HasExited) { Stop-Process -Id $pocProcess.Id -Force -ErrorAction SilentlyContinue }
    }
    $log = Join-Path $workdir 'run.log'
    Write-Status "PoC log present=$((Test-Path -LiteralPath $log))"
    Write-Status "PFX files=$(@(Get-ChildItem -LiteralPath $workdir -Filter '*.pfx' -File -ErrorAction SilentlyContinue).Count)"
}
catch {
    Write-Status "Test error: $_"
}
finally {
    try {
        if ($pocProcess -and -not $pocProcess.HasExited) {
            Stop-Process -Id $pocProcess.Id -Force -ErrorAction SilentlyContinue
        }
    }
    catch { }
    if (Test-Path -LiteralPath $baseline) {
        Write-Status 'Invoking local recovery'
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $recovery -StateDirectory $base
        Write-Status "Local recovery exit=$LASTEXITCODE"
    }
    else {
        Write-Status 'No baseline captured; core services were not changed'
    }
}
