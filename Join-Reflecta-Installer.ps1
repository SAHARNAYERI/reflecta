$ErrorActionPreference = 'Stop'
$base = Join-Path $PSScriptRoot 'Reflecta-Windows-Installer.zip'
$parts = @(Get-ChildItem -LiteralPath $PSScriptRoot -Filter 'Reflecta-Windows-Installer.zip.part*' -File | Sort-Object Name)
if (-not $parts.Count) { throw 'No installer parts were found beside this script.' }
for ($i = 0; $i -lt $parts.Count; $i++) {
    $expected = 'Reflecta-Windows-Installer.zip.part{0:D3}' -f ($i + 1)
    if ($parts[$i].Name -ne $expected) { throw "Missing or out-of-order installer part: $expected" }
}
$output = [IO.File]::Open($base,[IO.FileMode]::Create,[IO.FileAccess]::Write,[IO.FileShare]::None)
$buffer = New-Object byte[] (4MB)
try {
    foreach ($part in $parts) {
        $input = [IO.File]::OpenRead($part.FullName)
        try { while (($count = $input.Read($buffer,0,$buffer.Length)) -gt 0) { $output.Write($buffer,0,$count) } }
        finally { $input.Dispose() }
    }
} finally { $output.Dispose() }
Write-Host "Joined $($parts.Count) parts into $base"
Write-Host 'Extract the ZIP, then run Install-Reflecta.cmd.'
