# N1GHT Bot - autostart po prihlaseni do Windows + zastupca
# dashboardu na ploche. Spusta sa cez install-autostart.bat.
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
if (-not $root) { $root = Split-Path -Parent $MyInvocation.MyCommand.Path }

# Co sa ma spustat: prednostne pythonw + main.py (aktualna verzia
# z priecinka), inak N1GHT-Bot.exe vedla skriptu.
$pythonw = Get-Command pythonw -ErrorAction SilentlyContinue
$exe = Join-Path $root 'N1GHT-Bot.exe'
if ($pythonw -and (Test-Path (Join-Path $root 'main.py'))) {
    $target = $pythonw.Source
    $arguments = '"' + (Join-Path $root 'main.py') + '" --no-browser'
} elseif (Test-Path $exe) {
    $target = $exe
    $arguments = '--no-browser'
} else {
    Write-Host 'Nenasiel sa pythonw ani N1GHT-Bot.exe.'
    Write-Host 'Nainstaluj Python 3 z python.org (zaskrtni "Add python.exe to PATH")'
    Write-Host 'alebo si vyrob .exe cez build-windows.bat a skus znova.'
    exit 1
}

$shell = New-Object -ComObject WScript.Shell

# 1) Autostart: zastupca v priecinku "Po spusteni" (shell:startup).
$startup = [Environment]::GetFolderPath('Startup')
$link = $shell.CreateShortcut((Join-Path $startup 'N1GHT Bot.lnk'))
$link.TargetPath = $target
$link.Arguments = $arguments
$link.WorkingDirectory = $root
$link.Description = 'N1GHT stream bot - autostart po prihlaseni'
$link.Save()
Write-Host "Autostart nastaveny: $startup\N1GHT Bot.lnk"
Write-Host 'Po zapnuti PC a prihlaseni sa bot, tunel aj Spotify widget'
Write-Host 'spustia sami, bez CMD okna a bez otvarania prehliadaca.'

# 2) Zastupca dashboardu na ploche: Chrome/Edge v rezime aplikacie
#    (--app), inak obycajny internetovy odkaz.
$desktop = [Environment]::GetFolderPath('Desktop')
$browserCandidates = @(
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
    "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
    "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe",
    "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe",
    "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
)
$browser = $browserCandidates | Where-Object { Test-Path $_ } | Select-Object -First 1
if ($browser) {
    $dash = $shell.CreateShortcut((Join-Path $desktop 'N1GHT Bot.lnk'))
    $dash.TargetPath = $browser
    $dash.Arguments = '--app=http://127.0.0.1:8765'
    $dash.WorkingDirectory = $root
    $dash.Description = 'N1GHT Bot - ovladaci dashboard'
    $dash.Save()
    Write-Host "Na ploche pribudol zastupca 'N1GHT Bot' (dashboard ako aplikacia)."
} else {
    $urlFile = Join-Path $desktop 'N1GHT Bot.url'
    Set-Content -Path $urlFile -Encoding ASCII -Value @(
        '[InternetShortcut]', 'URL=http://127.0.0.1:8765/')
    Write-Host "Na ploche pribudol odkaz 'N1GHT Bot' (dashboard v prehliadaci)."
}

# 3) Ak bot prave nebezi, rovno ho spusti (skryto), nech nemusis
#    cakat na restart PC.
$running = $false
try {
    $client = New-Object System.Net.Sockets.TcpClient
    $client.Connect('127.0.0.1', 8765)
    $running = $client.Connected
    $client.Close()
} catch { $running = $false }
if ($running) {
    Write-Host 'Bot uz bezi, nechavam ho tak.'
} else {
    Start-Process -FilePath $target -ArgumentList $arguments -WorkingDirectory $root -WindowStyle Hidden
    Write-Host 'Bot som rovno spustil na pozadi.'
}
Write-Host ''
Write-Host 'Hotovo. Dashboard otvoris zastupcom na ploche alebo na'
Write-Host 'http://127.0.0.1:8765 . Vypnutie bota: stop-windows.bat.'
Write-Host 'Odstranenie autostartu: uninstall-autostart.bat.'
