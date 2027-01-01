# Balenie N1GHT Bot do MSIX pre Microsoft Store (Windows + Windows SDK).
# Použitie (PowerShell v koreni repozitára, po builde exe):
#   .\store\build-msix.ps1 -ExePath .\dist\N1GHT-Bot.exe
# Vytvorí store\package\ a store\N1GHT-Bot.msix (nepodpísaný; Store ho
# po certifikácii podpíše sám). Na lokálny test treba vlastný certifikát.
param(
    [string]$ExePath = ".\dist\N1GHT-Bot.exe",
    [string]$Version = "1.6.0.0"
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$pkg = Join-Path $PSScriptRoot "package"
if (Test-Path $pkg) { Remove-Item $pkg -Recurse -Force }
New-Item -ItemType Directory -Path "$pkg\Assets" -Force | Out-Null

Copy-Item (Join-Path $root $ExePath) "$pkg\N1GHT-Bot.exe"
# Ikony z loga appky (static/icon-512.png); Store chce presné rozmery,
# preto ich pred odoslaním skontroluj/nahrad vygenerovanými assetmi
# z Visual Studio Asset Generator alebo Partner Center.
Copy-Item "$root\static\icon-512.png" "$pkg\Assets\StoreLogo.png"
Copy-Item "$root\static\icon-512.png" "$pkg\Assets\Square150x150Logo.png"
Copy-Item "$root\static\icon-192.png" "$pkg\Assets\Square44x44Logo.png"
Copy-Item "$root\static\icon-512.png" "$pkg\Assets\Wide310x150Logo.png"

$manifest = Get-Content "$PSScriptRoot\AppxManifest.xml" -Raw
$manifest = $manifest -replace 'Version="[0-9.]+"', "Version=`"$Version`""
Set-Content "$pkg\AppxManifest.xml" $manifest -Encoding UTF8
if ($manifest -match "NAHRADIT") {
    Write-Warning "Manifest este obsahuje NAHRADIT hodnoty z Partner Center!"
}

$makeAppx = Get-ChildItem "${env:ProgramFiles(x86)}\Windows Kits\10\bin\*\x64\makeappx.exe" |
    Sort-Object FullName -Descending | Select-Object -First 1
if (-not $makeAppx) { throw "makeappx.exe sa nenasiel - nainstaluj Windows SDK." }
& $makeAppx.FullName pack /d $pkg /p "$PSScriptRoot\N1GHT-Bot.msix" /o
Write-Host "Hotovo: store\N1GHT-Bot.msix (nahraj do Partner Center)"
