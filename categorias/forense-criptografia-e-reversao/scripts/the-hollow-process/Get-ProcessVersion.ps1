<#
.SYNOPSIS
Collects original file names for processes running from writable locations.
.NOTES
OUTPUT csv
#>
Get-CimInstance Win32_Process |
    Where-Object {
        $_.ExecutablePath -and
        $_.ExecutablePath -match '\\(Temp|ProgramData)\\'
    } |
    ForEach-Object {
        $item = Get-Item -LiteralPath $_.ExecutablePath -ErrorAction SilentlyContinue
        if ($item) {
            [pscustomobject]@{
                ProcessId = $_.ProcessId
                ProcessName = $_.Name
                Path = $_.ExecutablePath
                OriginalFilename = $item.VersionInfo.OriginalFilename
                FileDescription = $item.VersionInfo.FileDescription
                ProductName = $item.VersionInfo.ProductName
            }
        }
    }
