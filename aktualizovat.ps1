# N1GHT Bot - AKTUALIZOVAT: jedno tlacidlo na vsetko.
# Spusta sa cez AKTUALIZOVAT.bat (ten tento skript najprv skopiruje do
# TEMP, aby sa pocas aktualizacie neprepisal sam, a na konci vzdy
# caka na Enter, takze okno sa nezavrie samo). Postup:
#   1. vypne beziaceho bota (ak nejaky bezi) a pocka, kym je uplne
#      vypnuty - az potom sa subory daju bezpecne prepisat
#   2. zalohuje nastavenia, rozbali novy zip cez priecinok bota
#      a nastavenia obnovi (tokeny ani body sa nestratia)
#   3. zapne noveho bota a overi, ze dashboard odpoveda novou verziou
# Vsetko sa zapisuje aj do suboru aktualizacia.log vedla bota.
param([string]$AppDir = $PSScriptRoot)
$ErrorActionPreference = 'Stop'
$AppDir = $AppDir.TrimEnd('\').TrimEnd('"')
$protected = @('.env', 'config.json', 'points.json',
               'outro-events.json', 'giveaway-history.json',
               'welcomed-users.json')
$logFile = Join-Path $AppDir 'aktualizacia.log'
$script:tmpDir = $null

function Log([string]$msg) {
    $line = '[{0}] {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $msg
    Write-Host $msg
    try { Add-Content -Path $logFile -Value $line -Encoding UTF8 }
    catch { }
}

function Fail([string]$msg) {
    if ($script:tmpDir) {
        Remove-Item $script:tmpDir -Recurse -Force `
            -ErrorAction SilentlyContinue
    }
    Log ''
    Log "CHYBA: $msg"
    Log 'Aktualizacia NEPREBEHLA. Pozri hlasku vyssie, pripadne'
    Log "subor aktualizacia.log v priecinku: $AppDir"
    exit 1
}

function Get-BotVersion([string]$dir) {
    $init = Join-Path $dir 'n1ght_stream_bot\__init__.py'
    if (-not (Test-Path $init)) { return $null }
    $m = Select-String -Path $init -Pattern '__version__\s*=\s*"([^"]+)"' |
        Select-Object -First 1
    if ($m) { return $m.Matches[0].Groups[1].Value }
    return $null
}

function Test-BotPort {
    try {
        $client = New-Object System.Net.Sockets.TcpClient
        $client.Connect('127.0.0.1', 8765)
        $ok = $client.Connected
        $client.Close()
        return $ok
    } catch { return $false }
}

function Get-BotProcessId {
    $pidFile = Join-Path $AppDir 'n1ght-bot.pid'
    if (-not (Test-Path $pidFile)) { return $null }
    $raw = (Get-Content $pidFile -Raw -ErrorAction SilentlyContinue)
    if (-not $raw) { return $null }
    $raw = $raw.Trim()
    if ($raw -notmatch '^\d+$') { return $null }
    $proc = Get-Process -Id ([int]$raw) -ErrorAction SilentlyContinue
    if ($proc) { return [int]$raw }
    return $null
}

function Test-BotRunning {
    if (Test-BotPort) { return $true }
    if (Get-BotProcessId) { return $true }
    return $false
}

function Wait-BotStopped([int]$seconds) {
    $deadline = (Get-Date).AddSeconds($seconds)
    while ((Get-Date) -lt $deadline) {
        if (-not (Test-BotRunning)) { return $true }
        Start-Sleep -Milliseconds 500
    }
    return (-not (Test-BotRunning))
}

# Krok 1: vypni bota a pockaj na uplne vypnutie. Ak sa vypnut
# nepodari, aktualizacia sa ani nezacne (nic sa neprepise).
function Stop-BotCompletely {
    if (-not (Test-BotRunning)) {
        Log 'Bot nebezi, nie je co vypinat.'
        return
    }
    Log 'Vypinam beziaceho bota...'
    $stopScript = Join-Path $AppDir 'stop-windows.ps1'
    if (Test-Path $stopScript) {
        & powershell -NoProfile -ExecutionPolicy Bypass -File $stopScript
    }
    if (Wait-BotStopped 20) {
        Log 'Bot je uplne vypnuty.'
        return
    }
    $botPid = Get-BotProcessId
    if ($botPid) {
        Log "Bot stale bezi, ukoncujem proces $botPid aj s podprocesmi..."
        & taskkill /PID $botPid /T /F | Out-Null
        if (Wait-BotStopped 10) {
            Log 'Bot je uplne vypnuty.'
            return
        }
    }
    Fail ('Bota sa nepodarilo vypnut, takze som nic nezmenil. ' +
          'Vypni ho cez VYPNUT.bat alebo Spravcu uloh ' +
          '(pythonw / N1GHT-Bot) a spusti AKTUALIZOVAT.bat znova.')
}

function Start-Bot {
    $startBat = Join-Path $AppDir 'start-windows.bat'
    if (-not (Test-Path $startBat)) {
        Fail 'Chyba start-windows.bat, bota neviem zapnut.'
    }
    Start-Process -FilePath $startBat -WorkingDirectory $AppDir
}

# Pockaj na dashboard; vrat beziacu verziu, 'auth' ak dashboard bezi
# ale pyta heslo (verziu vtedy nevieme precitat), inak $null.
function Wait-DashboardVersion([int]$seconds) {
    $deadline = (Get-Date).AddSeconds($seconds)
    while ((Get-Date) -lt $deadline) {
        Start-Sleep -Seconds 1
        try {
            $status = Invoke-RestMethod `
                -Uri 'http://127.0.0.1:8765/api/status' -TimeoutSec 2
            if ($status.version) { return [string]$status.version }
        } catch {
            $code = $null
            try { $code = [int]$_.Exception.Response.StatusCode }
            catch { }
            if ($code -eq 401) { return 'auth' }
        }
    }
    return $null
}

try {
    Log '=== N1GHT Bot - aktualizacia (jedno tlacidlo) ==='
    Log "Priecinok bota: $AppDir"
    $oldVersion = Get-BotVersion $AppDir
    if ($oldVersion) { Log "Aktualna verzia bota: $oldVersion" }
    Log ''

    # Najdi zip: najprv vedla bota, potom najnovsi v Stiahnutych.
    $zip = Join-Path $AppDir 'n1ght-stream-bot.zip'
    if (-not (Test-Path $zip)) {
        $downloads = Join-Path $env:USERPROFILE 'Downloads'
        $found = Get-ChildItem -Path $downloads `
            -Filter 'n1ght-stream-bot*.zip' -ErrorAction SilentlyContinue |
            Sort-Object LastWriteTime -Descending | Select-Object -First 1
        if ($found) { $zip = $found.FullName }
    }
    if (-not (Test-Path $zip)) {
        Fail ('Nenasiel som n1ght-stream-bot.zip ani vedla bota, ani ' +
              'v priecinku Stiahnute (Downloads). Stiahni novy zip ' +
              'a spusti AKTUALIZOVAT.bat znova. Bot bezi dalej ' +
              'bez zmeny.')
    }
    Log "Nasiel som aktualizaciu: $zip"

    # Rozbal do docasneho priecinka a over, ze je to naozaj bot.
    $script:tmpDir = Join-Path $env:TEMP ('n1ght-update-' +
        [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $script:tmpDir | Out-Null
    try {
        Expand-Archive -Path $zip -DestinationPath $script:tmpDir -Force
    } catch {
        Fail "Zip sa nepodarilo rozbalit: $($_.Exception.Message)"
    }
    $src = $script:tmpDir
    if (-not (Test-Path (Join-Path $src 'main.py'))) {
        $inner = Join-Path $script:tmpDir 'n1ght-stream-bot'
        if (Test-Path (Join-Path $inner 'main.py')) { $src = $inner }
    }
    if (-not (Test-Path (Join-Path $src 'main.py'))) {
        Fail 'V zipe nie je N1GHT Bot (chyba main.py). Nic som nezmenil.'
    }
    $newVersion = Get-BotVersion $src
    if ($newVersion) { Log "Verzia v zipe: $newVersion" }
    if ($newVersion -and $oldVersion -and $newVersion -eq $oldVersion) {
        Log 'POZNAMKA: V zipe je rovnaka verzia, aku uz mas.'
        Log 'Pokracujem aj tak (preinstalovanie tej istej verzie).'
    }
    Log 'Zip je v poriadku.'
    Log ''

    # Over, ze bota budeme vediet na konci zapnut - skor, nez ho
    # vypneme, nech nezostane vypnuty.
    $canStart = (Get-Command pythonw -ErrorAction SilentlyContinue) -or
        (Get-Command python -ErrorAction SilentlyContinue) -or
        (Test-Path (Join-Path $AppDir 'N1GHT-Bot.exe')) -or
        (Test-Path (Join-Path $src 'N1GHT-Bot.exe'))
    if (-not $canStart) {
        Fail ('Nenasiel som Python ani N1GHT-Bot.exe, takze by som ' +
              'bota po aktualizacii nevedel zapnut. Nic som ' +
              'nezmenil. Nainstaluj Python 3 z python.org ' +
              '(zaskrtni "Add python.exe to PATH").')
    }

    # Krok 1/3: vypni beziaceho bota.
    Log '--- Krok 1/3: vypnutie bota ---'
    Stop-BotCompletely
    Log ''

    # Krok 2/3: zaloha, kopirovanie novej verzie, obnova nastaveni.
    Log '--- Krok 2/3: aktualizacia suborov ---'
    $stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
    $backup = Join-Path $AppDir "zaloha-$stamp"
    try {
        New-Item -ItemType Directory -Path $backup | Out-Null
        foreach ($name in $protected) {
            $file = Join-Path $AppDir $name
            if (Test-Path $file) { Copy-Item $file $backup -Force }
        }
        Log "Zaloha nastaveni: $backup"

        Log 'Kopirujem nove subory...'
        Get-ChildItem -Path $src -Force | ForEach-Object {
            if ($protected -contains $_.Name) { return }
            if ($_.Name -like 'zaloha-*') { return }
            if ($_.Name -eq 'aktualizacia.log') { return }
            Copy-Item $_.FullName -Destination $AppDir -Recurse -Force
        }

        # Zmaz __pycache__, nech Python nacita urcite novy kod.
        Get-ChildItem -Path $AppDir -Directory -Recurse `
            -Filter '__pycache__' -ErrorAction SilentlyContinue |
            Remove-Item -Recurse -Force -ErrorAction SilentlyContinue

        foreach ($name in $protected) {
            $file = Join-Path $backup $name
            if (Test-Path $file) {
                Copy-Item $file (Join-Path $AppDir $name) -Force
            }
        }
    } catch {
        $copyError = $_.Exception.Message
        Log "Kopirovanie zlyhalo: $copyError"
        Log 'Skusam bota znova zapnut, nech nezostane vypnuty...'
        try { Start-Bot } catch { }
        Fail ('Aktualizacia suborov zlyhala. Nastavenia su v zalohe ' +
              "$backup. Skus AKTUALIZOVAT.bat znova.")
    }
    Log 'Nastavenia, tokeny a body su zachovane.'
    Remove-Item $script:tmpDir -Recurse -Force -ErrorAction SilentlyContinue
    $script:tmpDir = $null
    Log ''

    # Krok 3/3: zapni noveho bota a over verziu.
    Log '--- Krok 3/3: zapnutie noveho bota ---'
    Log 'Zapinam bota...'
    Start-Bot
    Log 'Cakam na dashboard (http://127.0.0.1:8765)...'
    $running = Wait-DashboardVersion 60

    # Ak bezi ina verzia (stary proces), skus jeden restart navyse.
    if ($running -and $running -ne 'auth' -and $newVersion -and
            $running -ne $newVersion) {
        Log "Bezi verzia $running namiesto $newVersion, skusam restart..."
        Stop-BotCompletely
        Start-Bot
        $running = Wait-DashboardVersion 60
    }

    Log ''
    if ($running -eq 'auth') {
        Log 'Dashboard odpoveda (pyta heslo, verziu neviem precitat).'
        Log 'HOTOVO: N1GHT Bot je aktualizovany a bezi.'
    } elseif ($running) {
        Log "Dashboard odpoveda, bezi verzia: $running"
        if ($newVersion -and $running -ne $newVersion) {
            Fail ("Subory su aktualizovane, ale bezi verzia $running " +
                  "namiesto $newVersion. Skus VYPNUT.bat a potom " +
                  'ZAPNUT.bat, pripadne restartuj PC.')
        }
        Log 'HOTOVO: N1GHT Bot je aktualizovany a bezi nova verzia.'
    } else {
        Fail ('Subory su aktualizovane, ale dashboard do 60 sekund ' +
              'neodpovedal. Skus ZAPNUT.bat a pozri logy bota ' +
              'v priecinku logs.')
    }
    if (Test-Path (Join-Path $AppDir 'n1ght-stream-bot\main.py')) {
        Log ''
        Log 'POZOR: V priecinku bota je este vnoreny priecinok'
        Log 'n1ght-stream-bot (z rucneho rozbalenia zipu). Nepouzivaj'
        Log 'subory z neho - bot bezi z tohto priecinka. Vnoreny'
        Log 'priecinok mozes zmazat.'
    }
    Log 'Dashboard: zastupca na ploche alebo http://127.0.0.1:8765'
    exit 0
} catch {
    Fail $_.Exception.Message
}
