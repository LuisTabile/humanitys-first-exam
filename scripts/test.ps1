$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = Split-Path -Parent $PSScriptRoot
foreach ($id in @('a','b','c','d')) {
    $path = Join-Path $root "tasks/card-$id.png"
    if (-not (Test-Path -LiteralPath $path)) { throw "Missing $path" }
    $image = [System.Drawing.Image]::FromFile($path)
    try {
        if ($image.Width -ne 1000 -or $image.Height -ne 700) { throw "Unexpected dimensions: $path" }
        if ($image.RawFormat.Guid -ne [System.Drawing.Imaging.ImageFormat]::Png.Guid) { throw "Not a PNG: $path" }
    } finally { $image.Dispose() }
    Write-Output "PASS: card-$id.png is a readable 1000 x 700 PNG"
}
