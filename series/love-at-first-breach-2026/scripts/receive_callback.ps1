param(
    [Parameter(Mandatory = $true)]
    [string]$BindIP,
    [ValidateRange(1, 65535)]
    [int]$Port = 8000
)

# Receptor HTTP mínimo para as Lab Machines Cupid's Matchmaker e Speed Chatting.
# Use o IPv4 da interface VPN do Windows quando a Kali utiliza essa conexão.
$address = [System.Net.IPAddress]::Parse($BindIP)
if ($address.AddressFamily -ne [System.Net.Sockets.AddressFamily]::InterNetwork) {
    throw 'Informe um endereço IPv4 da VPN.'
}

$listener = [System.Net.Sockets.TcpListener]::new($address, $Port)
$listener.Start()
Write-Host "Aguardando callback em http://${BindIP}:$Port/ (Ctrl+C para encerrar)"

try {
    while ($true) {
        $client = $listener.AcceptTcpClient()
        try {
            $stream = $client.GetStream()
            $stream.ReadTimeout = 5000
            $buffer = New-Object byte[] 8192
            $received = $stream.Read($buffer, 0, $buffer.Length)
            if ($received -gt 0) {
                $request = [System.Text.Encoding]::ASCII.GetString($buffer, 0, $received)
                $firstLine = ($request -split "`r?`n", 2)[0]
                if ($firstLine -match '^GET\s+(\S+)\s+HTTP/') {
                    $path = $Matches[1]
                    Write-Host "Recebido: $path"
                    Write-Host "Decodificado: $([System.Uri]::UnescapeDataString($path))"
                }
            }

            $body = [System.Text.Encoding]::UTF8.GetBytes('OK')
            $headers = [System.Text.Encoding]::ASCII.GetBytes("HTTP/1.1 200 OK`r`nContent-Type: text/plain; charset=utf-8`r`nContent-Length: 2`r`nConnection: close`r`n`r`n")
            $stream.Write($headers, 0, $headers.Length)
            $stream.Write($body, 0, $body.Length)
        }
        catch [System.IO.IOException] {
            Write-Warning "Conexão HTTP interrompida: $($_.Exception.Message)"
        }
        finally {
            $client.Close()
        }
    }
}
finally {
    $listener.Stop()
}
