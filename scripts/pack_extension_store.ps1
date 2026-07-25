# Build Chrome Web Store upload zip.
# Zip root must contain manifest.json (not a nested folder).

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$Ext = Join-Path $Root "extension"
$Dist = Join-Path $Root "dist"
$Manifest = Get-Content (Join-Path $Ext "manifest.json") -Raw | ConvertFrom-Json
$Version = $Manifest.version
$Name = "ScenarioReplayChart-Launcher-$Version-chrome-web-store.zip"
$Out = Join-Path $Dist $Name
$Alias = Join-Path $Dist "STORE_SUBMIT_THIS.zip"

New-Item -ItemType Directory -Force -Path $Dist | Out-Null
if (Test-Path $Out) { Remove-Item $Out -Force }
if (Test-Path $Alias) { Remove-Item $Alias -Force }

# Compress extension/* so manifest.json is at zip root
Compress-Archive -Path (Join-Path $Ext "*") -DestinationPath $Out -Force
Copy-Item $Out $Alias -Force

Write-Host "Store upload zip:"
Write-Host "  $Out"
Write-Host "Easy find alias:"
Write-Host "  $Alias"
Get-Item $Out, $Alias | Format-Table Name, Length, FullName -AutoSize
