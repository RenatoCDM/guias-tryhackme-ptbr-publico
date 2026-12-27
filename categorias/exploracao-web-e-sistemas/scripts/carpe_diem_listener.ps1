param(
    [Parameter(Mandatory = $true)]
    [string]$BindAddress,
    [int]$Port = 18083,
    [Parameter(Mandatory = $true)]
    [string]$ScriptPath
)

$listener = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Parse($BindAddress), $Port)
$listener.Start()
Write-Output "LISTENING $BindAddress`:$Port"

try {
    while ($true) {
        $client = $listener.AcceptTcpClient()
        try {
            $client.ReceiveTimeout = 4000
            $stream = $client.GetStream()
            $reader = [System.IO.StreamReader]::new($stream)
            $request = $reader.ReadLine()
            if (-not $request) { continue }
            while ($true) {
                $header = $reader.ReadLine()
                if ($null -eq $header -or $header.Length -eq 0) { break }
            }
            Write-Output "$($client.Client.RemoteEndPoint) $request"
            $path = $request.Split(' ')[1]
            if ($path -like '/payload.js*') {
                $body = Get-Content -LiteralPath $ScriptPath -Raw -Encoding UTF8
                $mime = 'application/javascript'
            } else {
                $body = 'ok'
                $mime = 'text/plain'
            }
            $bytes = [System.Text.Encoding]::UTF8.GetBytes($body)
            $response = "HTTP/1.1 200 OK`r`nContent-Type: $mime`r`nAccess-Control-Allow-Origin: *`r`nContent-Length: $($bytes.Length)`r`nConnection: close`r`n`r`n"
            $head = [System.Text.Encoding]::ASCII.GetBytes($response)
            $stream.Write($head, 0, $head.Length)
            $stream.Write($bytes, 0, $bytes.Length)
            $stream.Flush()
        } catch {
            Write-Output "ERROR $($_.Exception.Message)"
        } finally {
            $client.Close()
        }
    }
} finally {
    $listener.Stop()
}
