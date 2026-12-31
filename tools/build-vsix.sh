#!/usr/bin/env bash
# Đóng gói extension VS Code thành vscode/build/lieu-theme.vsix (không cần vsce).
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
ver="$(python3 -c "import json;print(json.load(open('$root/vscode/package.json'))['version'])")"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/extension"
cp -R "$root/vscode/package.json" "$root/vscode/themes" "$tmp/extension/"
cat > "$tmp/extension.vsixmanifest" <<XML
<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Language="en-US" Id="lieu-theme" Version="$ver" Publisher="personal" />
    <DisplayName>Liễu</DisplayName>
    <Description xml:space="preserve">Liễu (Willow) color theme, dark and light</Description>
    <Categories>Themes</Categories>
    <Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.70.0" /></Properties>
  </Metadata>
  <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code" /></Installation>
  <Dependencies />
  <Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" /></Assets>
</PackageManifest>
XML
cat > "$tmp/[Content_Types].xml" <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension=".json" ContentType="application/json" /><Default Extension=".vsixmanifest" ContentType="text/xml" /></Types>
XML
mkdir -p "$root/vscode/build"; rm -f "$root/vscode/build/lieu-theme.vsix"
(cd "$tmp" && zip -qr "$root/vscode/build/lieu-theme.vsix" '[Content_Types].xml' extension.vsixmanifest extension)
echo "$root/vscode/build/lieu-theme.vsix (v$ver)"
