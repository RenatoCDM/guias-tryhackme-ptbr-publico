param(
    [Parameter(Mandatory = $true)][string]$BindAddress,
    [int]$Port = 18086
)

$listener = [System.Net.Sockets.TcpListener]::new(
    [System.Net.IPAddress]::Parse($BindAddress), $Port
)
$listener.Start()
Write-Output "Listening on ${BindAddress}:${Port}"
try {
    while ($true) {
        $client = $listener.AcceptTcpClient()
        try {
            $stream = $client.GetStream()
            $buffer = [byte[]]::new(16384)
            $length = $stream.Read($buffer, 0, $buffer.Length)
            $request = [System.Text.Encoding]::ASCII.GetString($buffer, 0, $length)
            Write-Output ($request -split "`r?`n")[0]
            $response = [System.Text.Encoding]::ASCII.GetBytes("HTTP/1.1 200 OK`r`nContent-Length: 2`r`nConnection: close`r`n`r`nOK")
            $stream.Write($response, 0, $response.Length)
        }
        finally {
            $client.Close()
        }
    }
}
finally {
    $listener.Stop()
}
