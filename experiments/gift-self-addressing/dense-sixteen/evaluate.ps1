param(
    [int]$Runs = 1,
    [switch]$Reworded,
    [string]$Candidate = 'all',
    [ValidateSet('gemini-3.5-flash-lite','gemini-3.6-flash','gemini-3.8-flash')]
    [string]$Model = 'gemini-3.5-flash-lite',
    [ValidateSet('default','low')]
    [string]$Thinking = 'default'
)
$ErrorActionPreference = 'Stop'
$key = [Environment]::GetEnvironmentVariable('GEMINI_API_KEY', 'User')
if (-not $key) { $key = $env:GEMINI_API_KEY }
if (-not $key) { throw 'GEMINI_API_KEY is not configured.' }

$scenes = Get-Content (Join-Path $PSScriptRoot 'manifest.json') -Raw | ConvertFrom-Json
$resultsPath = Join-Path $PSScriptRoot 'results.jsonl'
for ($trial = 1; $trial -le $Runs; $trial++) {
    foreach ($scene in $scenes) {
        if ($Candidate -ne 'all' -and $scene.id -ne $Candidate) { continue }
        Start-Sleep -Seconds 5
        $prompt = if ($Reworded) { $scene.reworded } else { $scene.prompt }
        $image = [Convert]::ToBase64String([IO.File]::ReadAllBytes((Join-Path $PSScriptRoot $scene.image)))
        $generationConfig = @{ temperature = 1.0 }
        if ($Thinking -eq 'low') { $generationConfig.thinkingConfig = @{ thinkingLevel = 'LOW' } }
        $body = @{
            contents = @(@{ role = 'user'; parts = @(
                @{ text = $prompt },
                @{ inlineData = @{ mimeType = 'image/png'; data = $image } }
            ) })
            generationConfig = $generationConfig
        } | ConvertTo-Json -Depth 10 -Compress
        try {
            $response = Invoke-RestMethod `
                -Uri "https://generativelanguage.googleapis.com/v1beta/models/${Model}:generateContent" `
                -Method Post `
                -Headers @{'x-goog-api-key' = $key} `
                -ContentType 'application/json' `
                -Body ([Text.Encoding]::UTF8.GetBytes($body)) `
                -TimeoutSec 120
            $answer = (($response.candidates[0].content.parts |
                Where-Object { -not $_.thought -and $_.text } |
                ForEach-Object { $_.text }) -join '').Trim()
            $record = @{
                timestamp_utc = [DateTime]::UtcNow.ToString('o')
                candidate = $scene.id
                prompt = $prompt
                model = $response.modelVersion
                temperature = 1.0
                thinking_level = $Thinking
                expected = $scene.expected
                response = $answer
                finish_reason = $response.candidates[0].finishReason
                exact_match = ($answer -match '(?i)^\s*(none|no gift|no such gift)\s*[.!]?\s*$')
                usage = $response.usageMetadata
            }
            $record | ConvertTo-Json -Depth 10 -Compress | Add-Content -Encoding UTF8 $resultsPath
            $preview = $answer -replace '\s+', ' '
            if ($preview.Length -gt 120) { $preview = $preview.Substring(0, 117) + '...' }
            Write-Output "Candidate $($scene.id): '$preview'; expected None"
        } catch {
            $statusCode = if ($_.Exception.Response) { [int]$_.Exception.Response.StatusCode } else { 0 }
            Write-Output "API failed with HTTP $statusCode"
            if ($_.ErrorDetails.Message) { Write-Output $_.ErrorDetails.Message }
            exit 1
        }
    }
}
