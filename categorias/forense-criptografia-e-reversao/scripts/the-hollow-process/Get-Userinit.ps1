<#
.SYNOPSIS
Read the Winlogon Userinit registry value through a Kansa collection.

.NOTES
OUTPUT csv
#>

$path = 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon'
$entry = Get-ItemProperty -LiteralPath $path -Name Userinit -ErrorAction Stop
[pscustomobject]@{
    RegistryPath = $path
    ValueName = 'Userinit'
    Value = $entry.Userinit
}
