$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$dir = $PSScriptRoot
$variants = @(@{id='a'; seed=12; count=13},@{id='b'; seed=27; count=16},@{id='c'; seed=36; count=11},@{id='d'; seed=49; count=15})
$manifest = @()
foreach ($v in $variants) {
    $values = [System.Collections.Generic.List[string]]::new()
    for($i=0; $i -lt 36; $i++){ if($i -lt $v.count){ $values.Add('F') } else { $values.Add('E') } }
    $rng=[Random]::new($v.seed)
    for($i=35; $i -gt 0; $i--){ $j=$rng.Next($i+1); $temp=$values[$i]; $values[$i]=$values[$j]; $values[$j]=$temp }
    $bitmap=[Drawing.Bitmap]::new(900,900); $g=[Drawing.Graphics]::FromImage($bitmap)
    $font=[Drawing.Font]::new('Arial',48,[Drawing.FontStyle]::Bold,[Drawing.GraphicsUnit]::Pixel)
    $fmt=[Drawing.StringFormat]::new(); $fmt.Alignment=[Drawing.StringAlignment]::Center; $fmt.LineAlignment=[Drawing.StringAlignment]::Center
    $pen=[Drawing.Pen]::new([Drawing.Color]::FromArgb(210,210,210),2)
    try {
        $g.Clear([Drawing.Color]::White); $g.TextRenderingHint=[Drawing.Text.TextRenderingHint]::AntiAliasGridFit
        for($i=0;$i -lt 36;$i++){
            $x=90+($i%6)*120; $y=90+[Math]::Floor($i/6)*120
            $g.DrawRectangle($pen,[single]$x,[single]$y,[single]120,[single]120)
            $g.DrawString($values[$i],$font,[Drawing.Brushes]::Black,[Drawing.RectangleF]::new($x,$y,120,120),$fmt)
        }
        $bitmap.Save((Join-Path $dir "grid-$($v.id).png"),[Drawing.Imaging.ImageFormat]::Png)
    } finally { $pen.Dispose();$fmt.Dispose();$font.Dispose();$g.Dispose();$bitmap.Dispose() }
    $manifest += @{ id=$v.id; expected=$v.count; grid=@($values); prompt='How many F letters are in the grid? Answer with a number only.'; image="grid-$($v.id).png" }
}
ConvertTo-Json -InputObject @($manifest) -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $dir 'manifest.json')
