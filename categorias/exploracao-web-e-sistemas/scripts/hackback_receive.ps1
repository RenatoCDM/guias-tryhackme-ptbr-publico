param(
    [Parameter(Mandatory = $true)][string]$BindAddress,
    [Parameter(Mandatory = $true)][string]$OutputFile,
    [int]$Port = 18085
)

$listener = [System.Net.Sockets.TcpListener]::new(
    [System.Net.IPAddress]::Parse($BindAddress), $Port
)
$listener.Start()
Write-Output "Waiting for one file on ${BindAddress}:${Port}"
try {
    $client = $listener.AcceptTcpClient()
    try {
        $inputStream = $client.GetStream()
        $outputStream = [System.IO.File]::Create($OutputFile)
        try {
            $inputStream.CopyTo($outputStream)
        }
        finally {
            $outputStream.Close()
        }
    }
    finally {
        $client.Close()
    }
}
finally {
    $listener.Stop()
}
Write-Output "Saved $OutputFile"
