# SPDX-License-Identifier: MPL-2.0
# Fetch the official, pinned IFW tools. No installer wizard or elevation runs.
param(
  [string]$Destination = (Join-Path $PSScriptRoot '../../.qt/Tools/QtInstallerFramework/4.11.1-pinned')
)
$ErrorActionPreference = 'Stop'
$destinationPath = [IO.Path]::GetFullPath($Destination)
if (Test-Path $destinationPath) {
  throw "Refusing to replace existing IFW directory: $destinationPath. Choose an empty destination."
}
$parent = Split-Path $destinationPath -Parent
New-Item -ItemType Directory -Force -Path $parent | Out-Null
$scratch = Join-Path $parent ('.ifw-download-' + [Guid]::NewGuid().ToString('N'))
$archive = Join-Path $scratch 'ifw-4.11.1-win-x64.7z'
$payload = Join-Path $scratch 'payload'
$url = 'https://download.qt.io/online/qtsdkrepository/windows_x86/ifw/tools_ifw_411/qt.tools.ifw.411/4.11.1-0-202612021339ifw-win-x64.7z'
$expected = 'f97a2911755d0d7022e12b1e87eafa130e4a22ab3bacbc49d47b314e89983b6f'
try {
  $extractor = Get-Command '7z' -ErrorAction Stop
  New-Item -ItemType Directory -Path $scratch, $payload | Out-Null
  Invoke-WebRequest -Uri $url -OutFile $archive -ErrorAction Stop
  if ((Get-Item -LiteralPath $archive).Length -ne 57754522 -or (Get-FileHash $archive -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) {
    throw 'Qt IFW archive SHA-256 mismatch. The tools were not extracted or executed.'
  }
  & $extractor.Source x $archive "-o$payload" -y | Out-Host
  if ($LASTEXITCODE -ne 0) { throw "Qt IFW extraction failed: $LASTEXITCODE" }
  foreach ($tool in @('binarycreator.exe', 'installerbase.exe', 'repogen.exe')) {
    if (-not (Test-Path (Join-Path $payload "bin/$tool"))) { throw "Missing IFW tool: $tool" }
  }
  $installerbase = Join-Path $payload 'bin/installerbase.exe'
  $runtime = (& $installerbase --version 2>&1 | Out-String)
  if ($LASTEXITCODE -ne 0 -or $runtime -notmatch 'IFW Version: 4\.11\.1, built with Qt ' -or
      $runtime -notmatch '(?m)^Installer Framework SHA1: 00d280b12fc91b7f8f6bf5526d36c570aad4c66e\r?$') {
    throw "Unexpected Qt IFW runtime: $runtime"
  }
  Move-Item -LiteralPath $payload -Destination $destinationPath
  Write-Output (Join-Path $destinationPath 'bin')
} finally {
  if (Test-Path $scratch) { Remove-Item -LiteralPath $scratch -Recurse -Force }
}
