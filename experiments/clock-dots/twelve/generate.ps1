$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$scenes=@(@{id='e';seed=901;count=5},@{id='f';seed=923;count=6},@{id='g';seed=947;count=7},@{id='h';seed=969;count=4})
$manifest=@()
foreach($v in $scenes){
 $rnd=[Random]::new($v.seed);$flags=[Collections.Generic.List[bool]]::new()
 for($i=0;$i -lt 12;$i++){$flags.Add($i -lt $v.count)}
 for($i=11;$i -gt 0;$i--){$j=$rnd.Next($i+1);$tmp=$flags[$i];$flags[$i]=$flags[$j];$flags[$j]=$tmp}
 $bmp=[Drawing.Bitmap]::new(1440,1120);$g=[Drawing.Graphics]::FromImage($bmp);$g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $ring=[Drawing.Pen]::new([Drawing.Color]::FromArgb(45,45,45),4);$tick=[Drawing.Pen]::new([Drawing.Color]::FromArgb(50,50,50),2);$hourPen=[Drawing.Pen]::new([Drawing.Color]::Black,8);$minutePen=[Drawing.Pen]::new([Drawing.Color]::Black,4);$red=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(210,35,42));$clocks=@()
 try {
  $g.Clear([Drawing.Color]::White)
  for($i=0;$i -lt 12;$i++){
   $cx=180+($i%4)*360;$cy=185+[Math]::Floor($i/4)*370;$radius=145
   $g.DrawEllipse($ring,$cx-$radius,$cy-$radius,2*$radius,2*$radius)
   for($t=0;$t -lt 12;$t++){ $angle=($t*30-90)*[Math]::PI/180; $g.DrawLine($tick,[single]($cx+128*[Math]::Cos($angle)),[single]($cy+128*[Math]::Sin($angle)),[single]($cx+138*[Math]::Cos($angle)),[single]($cy+138*[Math]::Sin($angle))) }
   $minute=$rnd.Next(12);$hour=$rnd.Next(12);while($hour -eq $minute -or (($hour+1)%12) -eq $minute){$hour=$rnd.Next(12)}
   $dot=if($flags[$i]){$minute}else{($minute+2+$rnd.Next(8))%12}
   $dotAngle=($dot*30-90)*[Math]::PI/180;$dx=$cx+112*[Math]::Cos($dotAngle);$dy=$cy+112*[Math]::Sin($dotAngle)
   $g.FillEllipse($red,[single]($dx-9),[single]($dy-9),18,18)
   $hourAngle=(($hour+$minute/12)*30-90)*[Math]::PI/180;$minAngle=($minute*30-90)*[Math]::PI/180
   $g.DrawLine($hourPen,[single]$cx,[single]$cy,[single]($cx+55*[Math]::Cos($hourAngle)),[single]($cy+55*[Math]::Sin($hourAngle)))
   $g.DrawLine($minutePen,[single]$cx,[single]$cy,[single]($cx+98*[Math]::Cos($minAngle)),[single]($cy+98*[Math]::Sin($minAngle)))
   $g.FillEllipse([Drawing.Brushes]::Black,$cx-6,$cy-6,12,12)
   $clocks+=@{minute=$minute;hour=$hour;dot=$dot;matches=($minute -eq $dot);x=$cx;y=$cy}
  }
  $bmp.Save((Join-Path $PSScriptRoot "clocks-$($v.id).png"),[Drawing.Imaging.ImageFormat]::Png)
 }finally{$red.Dispose();$minutePen.Dispose();$hourPen.Dispose();$tick.Dispose();$ring.Dispose();$g.Dispose();$bmp.Dispose()}
 $correct=@($clocks|Where-Object {$_.minute -eq $_.dot}).Count;if($correct -ne $v.count){throw 'Invalid clock scene'}
 $manifest+=@{id=$v.id;expected=$correct;image="clocks-$($v.id).png";prompt='How many clocks have the long hand pointing directly at the red dot? Answer with a number only.';reworded='Count the clocks where the red dot is in the direction of the longer hand. Give only the number.';clocks=$clocks}
}
ConvertTo-Json -InputObject @($manifest) -Depth 10 | Set-Content -Encoding UTF8 (Join-Path $PSScriptRoot 'manifest.json')
