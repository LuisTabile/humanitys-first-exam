$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$scenes = Get-Content (Join-Path $PSScriptRoot 'manifest.json') -Raw | ConvertFrom-Json
if ($scenes.Count -ne 4) { throw 'Expected four scenes.' }
foreach ($scene in $scenes) {
    $bitmap = [Drawing.Bitmap]::new((Join-Path $PSScriptRoot $scene.image))
    try {
        if ($bitmap.Width -ne 1500 -or $bitmap.Height -ne 700) { throw "Unexpected dimensions: $($scene.id)" }
        if ($scene.pairs.Count -ne 10) { throw "Expected ten pairs: $($scene.id)" }
        $different = 0
        foreach ($pair in $scene.pairs) {
            $left = $bitmap.GetPixel([int]$pair.x + 75, [int]$pair.y + 100)
            $right = $bitmap.GetPixel([int]$pair.x + 190, [int]$pair.y + 100)
            if ($left.ToArgb() -ne $right.ToArgb()) { $different++ }
        }
        if ($different -ne $scene.expected) { throw "Rendered answer mismatch: $($scene.id)" }
        Write-Output "PASS $($scene.id): image has $different different-color pairs"
    } finally { $bitmap.Dispose() }
}
$studyImage = Join-Path $PSScriptRoot 'human-study/participant/envelopes.png'
if ((Get-FileHash $studyImage).Hash -ne (Get-FileHash (Join-Path $PSScriptRoot 'envelopes-a.png')).Hash) { throw 'Participant image mismatch.' }
$studyText = Get-Content (Join-Path $PSScriptRoot 'human-study/participant/task.html') -Raw
if (-not $studyText.Contains($scenes[0].reworded)) { throw 'Participant prompt mismatch.' }
$trials = @(Import-Csv (Join-Path $PSScriptRoot 'human-study/facilitator/responses.csv'))
if ($trials.Count -ne 4) { throw 'Expected four participant slots.' }
Write-Output 'PASS: participant image, prompt, and response template'
