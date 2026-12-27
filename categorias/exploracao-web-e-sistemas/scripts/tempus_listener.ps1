param(
    [Parameter(Mandatory = $true)]
    [string]$BindAddress,
    [int]$Port = 9001
)

$listener = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Parse($BindAddress), $Port)
$listener.Start()
Write-Host "Listening on $BindAddress`:$Port"
try {
    $client = $listener.AcceptTcpClient()
    Write-Host "Connected from $($client.Client.RemoteEndPoint)"
    $stream = $client.GetStream()
    $buffer = New-Object byte[] 65536
    while ($client.Connected) {
        $command = Read-Host 'sh'
        if ($null -eq $command) { break }
        $bytes = [System.Text.Encoding]::UTF8.GetBytes($command + "`n")
        try { $stream.Write($bytes, 0, $bytes.Length) } catch { break }
        $deadline = [DateTime]::UtcNow.AddSeconds(2)
        while ([DateTime]::UtcNow -lt $deadline) {
            if ($stream.DataAvailable) {
                $count = $stream.Read($buffer, 0, $buffer.Length)
                if ($count -le 0) { break }
                Write-Host ([System.Text.Encoding]::UTF8.GetString($buffer, 0, $count)) -NoNewline
                $deadline = [DateTime]::UtcNow.AddMilliseconds(600)
            } else {
                Start-Sleep -Milliseconds 100
            }
        }
        if ($command -eq 'exit') { break }
    }
    $client.Close()
}
finally {
    $listener.Stop()
}
