# N1GHT Bot - vypnutie bota (aj tunela a Spotify widgetu).
# Najprv slusne cez lokalne API, ak to nepojde, cez PID subor.
$root = $PSScriptRoot
if (-not $root) { $root = Split-Path -Parent $MyInvocation.MyCommand.Path }

function Test-BotPort {
    try {
        $client = New-Object System.Net.Sockets.TcpClient
        $client.Connect('127.0.0.1', 8765)
        $ok = $client.Connected
        $client.Close()
        return $ok
    } catch { return $false }
}

if (-not (Test-BotPort)) {
    Write-Host 'N1GHT Bot nebezi (dashboard na porte 8765 neodpoveda).'
    exit 0
}

try {
    Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8765/api/shutdown' `
        -Headers @{ 'X-N1GHT-Dashboard' = '1' } `
        -ContentType 'application/json' -Body '{}' -TimeoutSec 5 | Out-Null
    Write-Host 'Poslal som botovi prikaz na vypnutie...'
} catch {
    Write-Host 'API vypnutie nepreslo, skusam cez PID subor.'
}

for ($i = 0; $i -lt 10; $i++) {
    Start-Sleep -Milliseconds 500
    if (-not (Test-BotPort)) {
        Write-Host 'N1GHT Bot je vypnuty (aj tunel a Spotify widget).'
        exit 0
    }
}

$pidFile = Join-Path $root 'n1ght-bot.pid'
if (Test-Path $pidFile) {
    $botPid = (Get-Content $pidFile -Raw).Trim()
    if ($botPid -match '^\d+$') {
        Write-Host "Bot stale bezi, ukoncujem proces $botPid aj s podprocesmi..."
        & taskkill /PID $botPid /T /F | Out-Null
        Start-Sleep -Seconds 1
        if (-not (Test-BotPort)) {
            Write-Host 'N1GHT Bot je vypnuty.'
            exit 0
        }
    }
}
Write-Host 'Bota sa nepodarilo vypnut. Pozri Spravcu uloh (pythonw / N1GHT-Bot)'
Write-Host 'a logy v logs\n1ght-bot.log.'
exit 1
