$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$cases=@(@{id='h';seed=701;count=8},@{id='i';seed=721;count=7},@{id='j';seed=741;count=9},@{id='k';seed=761;count=6})
$colors=@('#1671C5','#D52D36','#158248','#E07212')
$manifest=@()
foreach($v in $cases){
 $rnd=[Random]::new($v.seed);$flags=[Collections.Generic.List[bool]]::new()
 for($i=0;$i -lt 15;$i++){$flags.Add($i -lt $v.count)}
 for($i=14;$i -gt 0;$i--){$j=$rnd.Next($i+1);$a=$flags[$i];$flags[$i]=$flags[$j];$flags[$j]=$a}
 $bmp=[Drawing.Bitmap]::new(1500,1040);$g=[Drawing.Graphics]::FromImage($bmp);$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $border=[Drawing.Pen]::new([Drawing.Color]::FromArgb(70,70,70),3);$bg=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(255,250,238));$pairs=@()
 try {
  $g.Clear([Drawing.Color]::White)
  for($i=0;$i -lt 15;$i++){
   $x=25+($i%5)*295;$y=25+[Math]::Floor($i/5)*340
   $g.FillRectangle($bg,$x,$y,270,300);$g.DrawRectangle($border,$x,$y,270,300)
   $g.DrawLine($border,$x,$y+210,$x+135,$y+275);$g.DrawLine($border,$x+270,$y+210,$x+135,$y+275)
   $a=$rnd.Next(4);$b=if($flags[$i]){($a+1+$rnd.Next(3))%4}else{$a}
   $brush1=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($colors[$a]));$brush2=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($colors[$b]))
   try{$g.FillRectangle($brush1,$x+45,$y+65,65,85);$g.FillRectangle($brush2,$x+160,$y+65,65,85)}finally{$brush1.Dispose();$brush2.Dispose()}
   $pairs+=@{first=$colors[$a];second=$colors[$b];different=($a -ne $b); x=$x;y=$y}
  }
  $bmp.Save((Join-Path $PSScriptRoot "envelopes-$($v.id).png"),[Drawing.Imaging.ImageFormat]::Png)
 }finally{$border.Dispose();$bg.Dispose();$g.Dispose();$bmp.Dispose()}
 $correct=@($pairs|Where-Object {$_.first -ne $_.second}).Count;if($correct -ne $v.count){throw 'Bad count'}
 $manifest+=@{id=$v.id;expected=$correct;image="envelopes-$($v.id).png";prompt='How many envelopes have two stamps of different colors? Answer with a number only.';reworded='Count the envelopes whose two stamps are not the same color. Give only the number.';pairs=$pairs}
}
ConvertTo-Json -InputObject @($manifest) -Depth 10 | Set-Content -Encoding UTF8 (Join-Path $PSScriptRoot 'manifest.json')
