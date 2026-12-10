$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$manifest=Get-Content (Join-Path $PSScriptRoot 'manifest.json') -Raw | ConvertFrom-Json
foreach($scene in $manifest){
 $bitmap=[Drawing.Bitmap]::new((Join-Path $PSScriptRoot $scene.image))
 try{
  $count=0
  foreach($clock in $scene.clocks){
   $redIndex=@();$handIndex=@()
   for($t=0;$t -lt 12;$t++){
    $rad=($t*30-90)*[Math]::PI/180
    $dot=$bitmap.GetPixel([int][Math]::Round($clock.x+112*[Math]::Cos($rad)),[int][Math]::Round($clock.y+112*[Math]::Sin($rad)))
    $hand=$bitmap.GetPixel([int][Math]::Round($clock.x+85*[Math]::Cos($rad)),[int][Math]::Round($clock.y+85*[Math]::Sin($rad)))
    if($dot.R -gt 150 -and $dot.G -lt 80 -and $dot.B -lt 80){$redIndex+= $t}
    if($hand.R -lt 100 -and $hand.G -lt 100 -and $hand.B -lt 100){$handIndex+= $t}
   }
   if($redIndex.Count -ne 1 -or $handIndex.Count -ne 1){throw "Ambiguous image $($scene.id)"}
   if($redIndex[0] -eq $handIndex[0]){$count++}
  }
  if($count -ne $scene.expected){throw "Pixel count mismatch $($scene.id)"}
  Write-Output "PASS $($scene.id): $count matches in rendered pixels"
 }finally{$bitmap.Dispose()}
}
