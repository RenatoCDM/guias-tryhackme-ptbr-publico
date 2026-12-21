[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][ValidatePattern('^[0-9A-Fa-f]{64}$')][string]$ZipSha256,
    [string]$ZipPath = 'C:\Windows\Temp\sq10-certighost-win64.zip',
    [string]$BaseDirectory = 'C:\ProgramData\SQ10-DC-CYPHER-Recovery',
    [string]$StagingDirectory = 'C:\Windows\Temp',
    [string]$StatusPath = 'C:\Windows\Temp\sq10-parent-setup-status.txt'
)

$ErrorActionPreference = 'Stop'
$statusPath = $StatusPath
try {
    $expected = $ZipSha256.ToUpperInvariant()
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $ZipPath).Hash
    if ($actual -ne $expected) { throw "Bundle hash mismatch: $actual" }
    $base = $BaseDirectory
    $listener = Join-Path $base 'SQ10-Temp-Listener'
    New-Item -ItemType Directory -Path $listener -Force | Out-Null
    Expand-Archive -LiteralPath $ZipPath -DestinationPath $listener -Force
    foreach ($name in @('SQ10-Recover-ParentDC.ps1', 'SQ10-Run-Parent-PoC.ps1')) {
        Copy-Item -LiteralPath (Join-Path $StagingDirectory $name) -Destination (Join-Path $base $name) -Force
    }
    & icacls.exe $base /inheritance:r '/grant:r' 'SYSTEM:(OI)(CI)F' 'Administrators:(OI)(CI)F' | Out-Null
    & icacls.exe $listener /inheritance:r '/grant:r' 'SYSTEM:(OI)(CI)F' 'Administrators:(OI)(CI)F' | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "icacls failed: $LASTEXITCODE" }
    $result = "OK bundle_sha256=$actual python=$((Test-Path -LiteralPath (Join-Path $listener 'python.exe'))) wrapper=$((Test-Path -LiteralPath (Join-Path $listener 'run_windows.py')))"
    Set-Content -LiteralPath $statusPath -Value $result -Encoding UTF8
}
catch {
    Set-Content -LiteralPath $statusPath -Value "ERROR $($_.Exception.Message)" -Encoding UTF8
    throw
}
