$ErrorActionPreference = 'Stop'
$logPath = Join-Path $env:TEMP 'k2-callbacks.log'
$listener = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Any, 8000)
$listener.Start()
try {
    while ($true) {
        $client = $listener.AcceptTcpClient()
        try {
            $client.ReceiveTimeout = 5000
            $stream = $client.GetStream()
            $reader = [System.IO.StreamReader]::new($stream)
            $firstLine = $reader.ReadLine()
            Add-Content -LiteralPath $logPath -Value "$(Get-Date -Format o) $($client.Client.RemoteEndPoint) $firstLine"
            $body = [System.Text.Encoding]::UTF8.GetBytes('ok')
            $header = [System.Text.Encoding]::ASCII.GetBytes("HTTP/1.1 200 OK`r`nContent-Type: text/plain`r`nContent-Length: 2`r`nConnection: close`r`n`r`n")
            $stream.Write($header, 0, $header.Length)
            $stream.Write($body, 0, $body.Length)
        } finally {
            $client.Close()
        }
    }
} finally {
    $listener.Stop()
}
