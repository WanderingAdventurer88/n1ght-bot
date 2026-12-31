# N1GHT Bot - odstrani autostart a zastupcu dashboardu z plochy.
# Beziaceho bota nevypina (na to je stop-windows.bat).
$startup = [Environment]::GetFolderPath('Startup')
$desktop = [Environment]::GetFolderPath('Desktop')
$removed = $false
foreach ($path in @(
    (Join-Path $startup 'N1GHT Bot.lnk'),
    (Join-Path $desktop 'N1GHT Bot.lnk'),
    (Join-Path $desktop 'N1GHT Bot.url')
)) {
    if (Test-Path $path) {
        Remove-Item $path -Force
        Write-Host "Odstranene: $path"
        $removed = $true
    }
}
if (-not $removed) {
    Write-Host 'Nenasiel som ziadny autostart ani zastupcu - asi uz boli odstranene.'
} else {
    Write-Host 'Autostart je prec. Bot sa po zapnuti PC uz sam nespusti;'
    Write-Host 'rucne ho spustis cez start-windows.bat.'
}
