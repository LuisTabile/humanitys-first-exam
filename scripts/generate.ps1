$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = Split-Path -Parent $PSScriptRoot
$output = Join-Path $root 'tasks'
New-Item -ItemType Directory -Force -Path $output | Out-Null
$colors = @{ blue = '#1872C4'; red = '#C83333'; green = '#168047'; orange = '#E57618'; purple = '#8048A8' }
# Each entry is color, x, y. Card boundaries: x=200,800; y=130,570.
$scenes = @(
    @{ id='a'; target='blue'; answer=3; stickers=@(@('blue',340,130),@('blue',800,300),@('blue',560,570),@('blue',420,280),@('blue',910,430),@('orange',200,400),@('red',650,370)) },
    @{ id='b'; target='red'; answer=2; stickers=@(@('red',200,250),@('red',640,570),@('red',520,340),@('red',90,330),@('red',700,210),@('blue',400,130),@('green',800,450)) },
    @{ id='c'; target='green'; answer=4; stickers=@(@('green',300,130),@('green',680,130),@('green',800,380),@('green',420,570),@('green',500,330),@('green',100,470),@('purple',200,300)) },
    @{ id='d'; target='orange'; answer=1; stickers=@(@('orange',800,260),@('orange',340,300),@('orange',630,400),@('orange',900,490),@('orange',90,200),@('blue',470,130),@('red',200,450),@('green',650,570)) }
)
$radius=32
foreach ($scene in $scenes) {
    $count=0
    foreach ($s in $scene.stickers) {
        $x=[int]$s[1]; $y=[int]$s[2]
        $inside = $x -gt 200 -and $x -lt 800 -and $y -gt 130 -and $y -lt 570
        $crosses = (($x -ge 200 -and $x -le 800 -and ([math]::Abs($y-130) -lt $radius -or [math]::Abs($y-570) -lt $radius)) -or ($y -ge 130 -and $y -le 570 -and ([math]::Abs($x-200) -lt $radius -or [math]::Abs($x-800) -lt $radius)))
        if ($s[0] -eq $scene.target -and $crosses) { $count++ }
        if (-not $crosses -and $inside -and ($x-200 -le $radius -or 800-$x -le $radius -or $y-130 -le $radius -or 570-$y -le $radius)) { throw "Ambiguous sticker in $($scene.id)" }
    }
    if ($count -ne $scene.answer) { throw "Incorrect answer for $($scene.id): $count" }
    $bitmap = [System.Drawing.Bitmap]::new(1000,700)
    $g = [System.Drawing.Graphics]::FromImage($bitmap)
    try {
        $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
        $g.Clear([System.Drawing.Color]::FromArgb(244,244,240))
        $cardBrush = [System.Drawing.SolidBrush]::new([System.Drawing.Color]::White)
        $pen = [System.Drawing.Pen]::new([System.Drawing.Color]::Black, 4)
        try {
            $g.FillRectangle($cardBrush,200,130,600,440)
            foreach ($s in $scene.stickers) {
                $brush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($colors[$s[0]]))
                try { $g.FillEllipse($brush,([int]$s[1]-$radius),([int]$s[2]-$radius),2*$radius,2*$radius) } finally { $brush.Dispose() }
            }
            $g.DrawRectangle($pen,200,130,600,440)
            $bitmap.Save((Join-Path $output "card-$($scene.id).png"),[System.Drawing.Imaging.ImageFormat]::Png)
        } finally { $pen.Dispose(); $cardBrush.Dispose() }
    } finally { $g.Dispose(); $bitmap.Dispose() }
    Write-Output "Generated card-$($scene.id).png; expected count: $count"
}
