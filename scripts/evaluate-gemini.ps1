param([int]$Runs = 6)
$ErrorActionPreference = 'Stop'
if ($Runs -lt 1 -or $Runs -gt 6) { throw 'Runs must be between 1 and 6.' }
$key = $env:GEMINI_API_KEY
if (-not $key) { $key = [Environment]::GetEnvironmentVariable('GEMINI_API_KEY', 'User') }
if (-not $key) { throw 'GEMINI_API_KEY is not configured.' }
$root = Split-Path -Parent $PSScriptRoot
$model = 'gemini-3.5-flash-lite'
$scenes = @(
    @{ id = 'a'; color = 'blue'; answer = '3' },
    @{ id = 'b'; color = 'red'; answer = '2' },
    @{ id = 'c'; color = 'green'; answer = '4' },
    @{ id = 'd'; color = 'orange'; answer = '1' }
)
$records = [System.Collections.Generic.List[object]]::new()
$output = Join-Path $root 'docs/gemini-results.json'
if (Test-Path -LiteralPath $output) { throw 'Results already exist. Move or archive them before running again.' }
foreach ($scene in $scenes) {
    $image = [Convert]::ToBase64String([IO.File]::ReadAllBytes((Join-Path $root "tasks/card-$($scene.id).png")))
    $prompt = "How many $($scene.color) stickers cross the black edge of the card? Answer with a number only."
    for ($run = 1; $run -le $Runs; $run++) {
        $body = @{ contents = @(@{ role = 'user'; parts = @(@{ text = $prompt }, @{ inlineData = @{ mimeType = 'image/png'; data = $image } }) }); generationConfig = @{ temperature = 1.0 } } | ConvertTo-Json -Depth 10 -Compress
        try {
            $response = Invoke-RestMethod -Uri "https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent" -Method Post -Headers @{ 'x-goog-api-key' = $key } -ContentType 'application/json' -Body ([Text.Encoding]::UTF8.GetBytes($body)) -TimeoutSec 120
            $answer = (($response.candidates[0].content.parts | Where-Object { -not $_.thought -and $_.text } | ForEach-Object { $_.text }) -join '').Trim()
            $finish = $response.candidates[0].finishReason
            $record = [ordered]@{ candidate = $scene.id; run = $run; timestamp_utc = [DateTime]::UtcNow.ToString('o'); requested_model = $model; returned_model = $response.modelVersion; temperature = 1.0; expected = $scene.answer; response = $answer; finish_reason = $finish; exact_match = ($answer -eq $scene.answer); usage = $response.usageMetadata }
            $records.Add($record)
            $records | ConvertTo-Json -Depth 12 | Set-Content -Encoding UTF8 $output
            Write-Output "Candidate $($scene.id), run ${run}: response=$answer, expected=$($scene.answer), finish=$finish"
        } catch {
            $status = if ($_.Exception.Response) { [int]$_.Exception.Response.StatusCode } else { 0 }
            Write-Output "Stopped after $($records.Count) completed runs; HTTP status: $status."
            exit 1
        }
    }
}


