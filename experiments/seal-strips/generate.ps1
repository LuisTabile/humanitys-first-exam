$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$variants=@(@{id='a'; correct=3; seed=51},@{id='b'; correct=5; seed=68},@{id='c'; correct=2; seed=79},@{id='d'; correct=4; seed=93})
$manifest=@()
foreach($v in $variants){
 $bitmap=[Drawing.Bitmap]::new(1100,1000); $g=[Drawing.Graphics]::FromImage($bitmap)
 $font=[Drawing.Font]::new('Arial',34,[Drawing.FontStyle]::Bold,[Drawing.GraphicsUnit]::Pixel); $line=[Drawing.Pen]::new([Drawing.Color]::Black,4); $border=[Drawing.Pen]::new([Drawing.Color]::FromArgb(145,145,145),2); $blue=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml('#1976bd')); $paper=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(255,251,233)); $rng=[Random]::new($v.seed)
 $items=@()
 try {
  $g.Clear([Drawing.Color]::White); $g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias; $g.TextRenderingHint=[Drawing.Text.TextRenderingHint]::AntiAliasGridFit
  for($i=1;$i -le 5;$i++){
   $top=30+($i-1)*190; $mid=$top+75
   $g.FillRectangle($paper,130,$top,900,150); $g.DrawRectangle($border,130,$top,900,150)
   $g.DrawString([string]$i,$font,[Drawing.Brushes]::Black,[single]35,[single]($top+50))
   $points=@()
   $cross=$rng.Next(0,3)
   for($j=0;$j -lt 3;$j++){
    $x=260+$j*250+$rng.Next(-30,31); $y=if ($i -ne $v.correct -and $j -eq $cross) {$mid} elseif (($i+$j)%2 -eq 0) {$mid-45} else {$mid+45}
    $g.FillEllipse($blue,$x-22,$y-22,44,44); $points+=@(@{x=$x;y=$y})
   }
   $g.DrawLine($line,130,$mid,1030,$mid)
   $hits=@($points | Where-Object {[Math]::Abs($_.y-$mid) -lt 22}).Count
   $items+=@{strip=$i;hits=$hits;points=$points;line_y=$mid}
  }
  $bitmap.Save((Join-Path $PSScriptRoot "strips-$($v.id).png"),[Drawing.Imaging.ImageFormat]::Png)
 } finally {$paper.Dispose();$blue.Dispose();$border.Dispose();$line.Dispose();$font.Dispose();$g.Dispose();$bitmap.Dispose()}
 $valid=@($items | Where-Object {$_.hits -eq 0}); if ($valid.Count -ne 1 -or $valid[0].strip -ne $v.correct) {throw 'Invalid scene'}
 $manifest+=@{id=$v.id;expected=$v.correct;image="strips-$($v.id).png";prompt='Which numbered paper strip can be cut along its black line without cutting any blue stickers? Answer with the number only.';reworded='On which numbered strip does the black line miss all the blue stickers? Answer with only the number.';strips=$items}
}
ConvertTo-Json -InputObject @($manifest) -Depth 10 | Set-Content -Encoding UTF8 (Join-Path $PSScriptRoot 'manifest.json')
