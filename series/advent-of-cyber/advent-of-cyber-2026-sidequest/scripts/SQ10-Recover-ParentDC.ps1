# Local-only recovery for the authorized SQ10 DC-CYPHER lab host.
# PowerShell 5.1 / Windows Server 2019. This script does not stop services
# unless it is restoring a core service that was already stopped at capture.
# Run -CaptureOnly BEFORE any temporary listener or service change.
# The scheduled watchdog runs this same file without -CaptureOnly, as SYSTEM.

[CmdletBinding()]
param(
    [switch]$CaptureOnly,
    [string]$StateDirectory = 'C:\ProgramData\SQ10-DC-CYPHER-Recovery',
    [string]$WatchdogTaskName = 'SQ10-DC-CYPHER-Recovery',
    [string]$ListenerScriptPath = 'C:\ProgramData\SQ10-DC-CYPHER-Recovery\SQ10-Temp-Listener\certighost.py'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$manifestPath = Join-Path $StateDirectory 'baseline.json'
$logPath = Join-Path $StateDirectory 'recovery.log'
$coreNames = @('LanmanServer', 'srv2', 'srvnet', 'NTDS')
$mutex = New-Object System.Threading.Mutex($false, 'Global\SQ10_DCCYPHER_Recovery')
$hasMutex = $false

function Write-Log {
    param([string]$Message)
    $line = ('{0:o} {1}' -f [DateTime]::UtcNow, $Message)
    Add-Content -LiteralPath $logPath -Value $line -Encoding UTF8
}

function Get-StartTypeToken {
    param($Entry)
    switch ([int]$Entry.StartValue) {
        0 { return 'boot' }
        1 { return 'system' }
        2 {
            if ([int]$Entry.DelayedAutoStart -eq 1) { return 'delayed-auto' }
            return 'auto'
        }
        3 { return 'demand' }
        4 { return 'disabled' }
        default { throw "Unsupported start value for $($Entry.Name): $($Entry.StartValue)" }
    }
}

function Set-OriginalStartType {
    param($Entry, [switch]$TemporaryDemandForRunningDisabled)
    $token = Get-StartTypeToken $Entry
    if ($TemporaryDemandForRunningDisabled -and $token -eq 'disabled' -and $Entry.WasRunning) {
        $token = 'demand'
    }
    $regPath = 'HKLM:\SYSTEM\CurrentControlSet\Services\' + $Entry.Name
    $properties = Get-ItemProperty -LiteralPath $regPath -ErrorAction Stop
    $currentStart = [int]$properties.Start
    $currentDelay = 0
    if ($properties.PSObject.Properties['DelayedAutoStart']) {
        $currentDelay = [int]$properties.DelayedAutoStart
    }
    $desiredStart = switch ($token) {
        'boot' { 0 } 'system' { 1 } 'auto' { 2 }
        'delayed-auto' { 2 } 'demand' { 3 } 'disabled' { 4 }
    }
    $desiredDelay = if ($token -eq 'delayed-auto') { 1 } else { 0 }
    if ($currentStart -eq $desiredStart -and ($currentStart -ne 2 -or $currentDelay -eq $desiredDelay)) {
        return
    }
    & sc.exe config $Entry.Name 'start=' $token | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "sc.exe config $($Entry.Name) start= $token failed: $LASTEXITCODE"
    }
    Write-Log "Configured $($Entry.Name) start=$token"
}

function Get-CurrentStatus {
    param([string]$Name)
    return (Get-Service -Name $Name -ErrorAction Stop).Status.ToString()
}

function Start-IfNeeded {
    param([string]$Name)
    if ((Get-CurrentStatus $Name) -eq 'Running') { return $true }
    $response = (& sc.exe start $Name 2>&1 | Out-String).Trim()
    $exit = $LASTEXITCODE
    Write-Log "Start $Name exit=$exit $response"
    return ((Get-CurrentStatus $Name) -eq 'Running')
}

function Stop-UniqueListener {
    param([string]$Marker)
    if ([string]::IsNullOrWhiteSpace($Marker)) {
        throw 'Listener marker is empty; refusing to identify a process.'
    }
    $candidateNames = @('python.exe', 'python3.exe', 'pythonw.exe', 'py.exe')
    $matches = @(Get-CimInstance -ClassName Win32_Process -ErrorAction Stop |
        Where-Object {
            ($candidateNames -contains $_.Name) -and
            $_.CommandLine -and
            ($_.CommandLine.IndexOf($Marker, [StringComparison]::OrdinalIgnoreCase) -ge 0)
        })
    if ($matches.Count -gt 1) {
        throw "More than one Python process contains the exact listener path: $($matches.Count)"
    }
    if ($matches.Count -eq 0) {
        Write-Log 'No matching temporary listener process is running.'
        return
    }
    $listenerProcessId = [int]$matches[0].ProcessId
    Write-Log "Stopping temporary listener PID=$listenerProcessId (exact script-path match)."
    Stop-Process -Id $listenerProcessId -Force -ErrorAction Stop
    for ($attempt = 0; $attempt -lt 10; $attempt++) {
        if (-not (Get-Process -Id $listenerProcessId -ErrorAction SilentlyContinue)) { break }
        Start-Sleep -Seconds 1
    }
    if (Get-Process -Id $listenerProcessId -ErrorAction SilentlyContinue) {
        throw "Temporary listener PID=$listenerProcessId did not terminate."
    }
    Write-Log "Temporary listener PID=$listenerProcessId terminated."
}

function Save-Baseline {
    if (Test-Path -LiteralPath $manifestPath) {
        throw "Baseline already exists at $manifestPath; refusing to overwrite it."
    }
    $seen = New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::OrdinalIgnoreCase)
    $orderedNames = New-Object 'System.Collections.Generic.List[string]'
    function Add-WithDependents {
        param([string]$Name)
        if (-not $seen.Add($Name)) { return }
        $service = Get-Service -Name $Name -ErrorAction Stop
        [void]$orderedNames.Add($service.Name)
        foreach ($dependent in $service.DependentServices) {
            Add-WithDependents $dependent.Name
        }
    }
    foreach ($name in $coreNames) { Add-WithDependents $name }
    $entries = foreach ($name in $orderedNames) {
        $service = Get-Service -Name $name -ErrorAction Stop
        if ($service.Status -notin @('Running', 'Stopped')) {
            throw "Service $name is transitioning ($($service.Status)); capture later."
        }
        $regPath = 'HKLM:\SYSTEM\CurrentControlSet\Services\' + $name
        $properties = Get-ItemProperty -LiteralPath $regPath -ErrorAction Stop
        $delayed = 0
        if ($properties.PSObject.Properties['DelayedAutoStart']) {
            $delayed = [int]$properties.DelayedAutoStart
        }
        [pscustomobject]@{
            Name = $name
            WasRunning = ($service.Status -eq 'Running')
            OriginalStatus = $service.Status.ToString()
            StartValue = [int]$properties.Start
            DelayedAutoStart = $delayed
        }
    }
    $baseline = [pscustomobject]@{
        HostName = $env:COMPUTERNAME
        CapturedAtUtc = [DateTime]::UtcNow.ToString('o')
        WatchdogTaskName = $WatchdogTaskName
        ListenerScriptPath = $ListenerScriptPath
        Services = @($entries)
    }
    $tempPath = $manifestPath + '.tmp'
    $baseline | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $tempPath -Encoding UTF8
    Move-Item -LiteralPath $tempPath -Destination $manifestPath -ErrorAction Stop
    Write-Log "Captured baseline to $manifestPath ($($entries.Count) services)."
}

try {
    if (-not (Test-Path -LiteralPath $StateDirectory)) {
        New-Item -ItemType Directory -Path $StateDirectory -Force | Out-Null
    }
    try { $hasMutex = $mutex.WaitOne(0) }
    catch [System.Threading.AbandonedMutexException] { $hasMutex = $true }
    if (-not $hasMutex) { exit 2 }

    if ($CaptureOnly) {
        Save-Baseline
        exit 0
    }

    if (-not (Test-Path -LiteralPath $manifestPath)) {
        throw "Baseline missing: $manifestPath"
    }
    $baseline = Get-Content -LiteralPath $manifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($baseline.HostName -ne $env:COMPUTERNAME) {
        throw "Baseline host $($baseline.HostName) differs from $env:COMPUTERNAME"
    }
    $entries = @($baseline.Services)
    foreach ($name in $coreNames) {
        if (-not @($entries | Where-Object { $_.Name -eq $name }).Count) {
            throw "Baseline missing core service $name"
        }
    }
    Write-Log 'Recovery started.'
    Stop-UniqueListener ([string]$baseline.ListenerScriptPath)

    # Restore startup modes first. An originally running but disabled service
    # needs demand-start temporarily; its disabled mode is restored afterwards.
    foreach ($entry in $entries) {
        try { Set-OriginalStartType $entry -TemporaryDemandForRunningDisabled }
        catch { Write-Log "Startup restore error for $($entry.Name): $_" }
    }

    $priority = @('srvnet', 'srv2', 'LanmanServer', 'NTDS')
    $startOrder = @($priority) + @($entries | ForEach-Object { $_.Name } |
        Where-Object { $priority -notcontains $_ })
    $startOrder = @($startOrder | Select-Object -Unique)
    for ($pass = 1; $pass -le 8; $pass++) {
        $missing = @($entries | Where-Object {
            $_.WasRunning -and (Get-CurrentStatus $_.Name) -ne 'Running'
        })
        if ($missing.Count -eq 0) { break }
        Write-Log "Start pass ${pass}: $($missing.Name -join ', ')"
        foreach ($name in $startOrder) {
            $entry = $entries | Where-Object { $_.Name -eq $name } | Select-Object -First 1
            if ($entry -and $entry.WasRunning) {
                try { [void](Start-IfNeeded $name) }
                catch { Write-Log "Start error for ${name}: $_" }
            }
        }
        Start-Sleep -Seconds 5
    }

    # Only the four core services can be stopped here. Other dependents that
    # were initially stopped are left alone to avoid stopping unrelated work.
    foreach ($name in $coreNames) {
        $entry = $entries | Where-Object { $_.Name -eq $name } | Select-Object -First 1
        if ($entry -and -not $entry.WasRunning -and (Get-CurrentStatus $name) -eq 'Running') {
            $response = (& sc.exe stop $name 2>&1 | Out-String).Trim()
            Write-Log "Return originally stopped core ${name}: $response"
        }
    }

    foreach ($entry in $entries | Where-Object { $_.WasRunning -and ([int]$_.StartValue -eq 4) }) {
        try { Set-OriginalStartType $entry }
        catch { Write-Log "Final disabled start mode error for $($entry.Name): $_" }
    }

    $failed = New-Object 'System.Collections.Generic.List[string]'
    foreach ($entry in $entries) {
        $status = Get-CurrentStatus $entry.Name
        if ($entry.WasRunning -and $status -ne 'Running') {
            [void]$failed.Add("$($entry.Name) is $status (was Running)")
        }
        $regPath = 'HKLM:\SYSTEM\CurrentControlSet\Services\' + $entry.Name
        $properties = Get-ItemProperty -LiteralPath $regPath -ErrorAction Stop
        $currentStart = [int]$properties.Start
        $currentDelay = 0
        if ($properties.PSObject.Properties['DelayedAutoStart']) {
            $currentDelay = [int]$properties.DelayedAutoStart
        }
        if ($currentStart -ne [int]$entry.StartValue) {
            [void]$failed.Add("$($entry.Name) start=$currentStart (was $($entry.StartValue))")
        }
        if ($currentStart -eq 2 -and $currentDelay -ne [int]$entry.DelayedAutoStart) {
            [void]$failed.Add("$($entry.Name) delayed-auto=$currentDelay (was $($entry.DelayedAutoStart))")
        }
    }
    foreach ($name in $coreNames) {
        $entry = $entries | Where-Object { $_.Name -eq $name } | Select-Object -First 1
        if (-not $entry.WasRunning -and (Get-CurrentStatus $name) -ne 'Stopped') {
            [void]$failed.Add("$name is not Stopped (was stopped)")
        }
    }
    try {
        $listeners = @(Get-NetTCPConnection -State Listen -ErrorAction Stop)
        $smbEntry = $entries | Where-Object { $_.Name -eq 'LanmanServer' } | Select-Object -First 1
        if ($smbEntry.WasRunning -and -not @($listeners | Where-Object {
            $_.LocalPort -eq 445 -and $_.OwningProcess -eq 4
        }).Count) {
            [void]$failed.Add('TCP/445 is not listening under System PID 4')
        }
        $ntdsEntry = $entries | Where-Object { $_.Name -eq 'NTDS' } | Select-Object -First 1
        $ldapListeners = @($listeners | Where-Object { $_.LocalPort -eq 389 })
        $ldapRestored = $false
        foreach ($listener in $ldapListeners) {
            $owner = Get-Process -Id $listener.OwningProcess -ErrorAction SilentlyContinue
            if ($owner -and $owner.ProcessName -eq 'lsass') { $ldapRestored = $true; break }
        }
        if ($ntdsEntry.WasRunning -and -not $ldapRestored) {
            [void]$failed.Add('TCP/389 is not listening under lsass.exe')
        }
    }
    catch { [void]$failed.Add("Could not verify restored listeners: $_") }
    if ($failed.Count -gt 0) {
        Write-Log "Recovery incomplete: $($failed -join '; ')"
        exit 1
    }

    Write-Log 'All originally running services and startup modes are restored.'
    $taskName = [string]$baseline.WatchdogTaskName
    if ($taskName -eq 'SQ10-DC-CYPHER-Recovery') {
        $response = (& schtasks.exe /Delete /TN $taskName /F 2>&1 | Out-String).Trim()
        Write-Log "Watchdog self-delete exit=$LASTEXITCODE $response"
    }
    exit 0
}
catch {
    try { Write-Log "Recovery failed: $_" } catch { }
    exit 1
}
finally {
    if ($hasMutex) { $mutex.ReleaseMutex() }
    $mutex.Dispose()
}
