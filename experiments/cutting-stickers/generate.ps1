$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$variants=@(@{id='a'; count=7; seed=121},@{id='b'; count=9; seed=155},@{id='c'; count=11; seed=197},@{id='d'; count=8; seed=223})
$manifest=@()
foreach($v in $variants){
 $bitmap=[Drawing.Bitmap]::new(1500,650);$g=[Drawing.Graphics]::FromImage($bitmap);$border=[Drawing.Pen]::new([Drawing.Color]::FromArgb(160,160,160),3);$cut=[Drawing.Pen]::new([Drawing.Color]::Black,4);$paper=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(255,251,233));$blue=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml('#1976bd'));$rng=[Random]::new($v.seed)
 $flags=[System.Collections.Generic.List[bool]]::new(); for($i=0;$i -lt 20;$i++){$flags.Add($i -lt $v.count)}; for($i=19;$i -gt 0;$i--){$j=$rng.Next($i+1);$tmp=$flags[$i];$flags[$i]=$flags[$j];$flags[$j]=$tmp}
 $points=@()
 try {
  $g.Clear([Drawing.Color]::White);$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias;$g.FillRectangle($paper,50,50,1400,550);$g.DrawRectangle($border,50,50,1400,550)
  for($i=0;$i -lt 20;$i++){
   $x=100+($i*68);$y=if($flags[$i]){325}elseif($i%2 -eq 0){215}else{435}
   $g.FillEllipse($blue,$x-22,$y-22,44,44);$points+=@{x=$x;y=$y;crosses=$flags[$i]}
  }
  $g.DrawLine($cut,50,325,1450,325);$bitmap.Save((Join-Path $PSScriptRoot "cut-$($v.id).png"),[Drawing.Imaging.ImageFormat]::Png)
 } finally {$blue.Dispose();$paper.Dispose();$cut.Dispose();$border.Dispose();$g.Dispose();$bitmap.Dispose()}
 $count=@($points | Where-Object {[Math]::Abs($_.y-325) -lt 22}).Count;if($count -ne $v.count){throw 'Invalid count'}
 $manifest+=@{id=$v.id;expected=$count;image="cut-$($v.id).png";prompt='How many blue stickers would be cut by scissors following the black line? Answer with a number only.';reworded='How many blue stickers does the black line pass through? Give only the number.';points=$points}
}
ConvertTo-Json -InputObject @($manifest) -Depth 10 | Set-Content -Encoding UTF8 (Join-Path $PSScriptRoot 'manifest.json')
