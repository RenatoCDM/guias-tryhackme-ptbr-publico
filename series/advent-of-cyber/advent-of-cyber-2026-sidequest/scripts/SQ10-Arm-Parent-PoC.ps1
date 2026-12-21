[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][System.Net.IPAddress]$ListenerIp,
    [string]$BaseDirectory = 'C:\ProgramData\SQ10-DC-CYPHER-Recovery',
    [string]$TaskName = 'SQ10-Parent-PoC',
    [string]$StatusPath = 'C:\Windows\Temp\sq10-arm-status.txt',
    [ValidateRange(1,5)][int]$DelayMinutes = 2
)

$ErrorActionPreference = 'Stop'
$taskName = $TaskName
$script = Join-Path $BaseDirectory 'SQ10-Run-Parent-PoC.ps1'
$status = $StatusPath
$registered = $false
try {
    if (-not (Test-Path -LiteralPath $script)) { throw "Runner missing: $script" }
    if (Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue) { throw 'Runner task already exists' }
    $action = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$script`" -ListenerIp $($ListenerIp.ToString()) -BaseDirectory `"$BaseDirectory`""
    $trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes($DelayMinutes)
    Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -User 'SYSTEM' -RunLevel Highest | Out-Null
    $registered = $true
    $nextRun = (Get-ScheduledTaskInfo -TaskName $taskName).NextRunTime
    $minutesUntilRun = ($nextRun - (Get-Date)).TotalMinutes
    if ($minutesUntilRun -lt 0.5 -or $minutesUntilRun -gt ($DelayMinutes + 2)) { throw "Unexpected next run: $nextRun" }
    Set-Content -LiteralPath $status -Value "OK task=$taskName next=$($nextRun.ToString('o'))" -Encoding UTF8
}
catch {
    if ($registered) { Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction SilentlyContinue }
    Set-Content -LiteralPath $status -Value "ERROR $($_.Exception.Message)" -Encoding UTF8
    throw
}
