param(
  [Parameter(Mandatory=$true)][string]$In,
  [Parameter(Mandatory=$true)][string]$Out,
  [int]$X = -1, [int]$Y = -1, [int]$W = -1, [int]$H = -1,
  [int]$RectX = -1, [int]$RectY = -1, [int]$RectW = -1, [int]$RectH = -1,
  [int]$Thickness = 6,
  [string]$Color = 'Red',
  [int]$ArrowToX = -1, [int]$ArrowToY = -1, [int]$ArrowFromX = -1, [int]$ArrowFromY = -1,
  [double]$Scale = 1.0,
  [switch]$Invert,
  [switch]$Gray
)
Add-Type -AssemblyName System.Drawing
$img = [System.Drawing.Image]::FromFile((Resolve-Path $In).Path)
$src = New-Object System.Drawing.Bitmap $img
$img.Dispose()

if ($W -gt 0 -and $H -gt 0) {
  if ($X -lt 0) { $X = 0 }; if ($Y -lt 0) { $Y = 0 }
  if ($X + $W -gt $src.Width)  { $W = $src.Width - $X }
  if ($Y + $H -gt $src.Height) { $H = $src.Height - $Y }
  $crop = New-Object System.Drawing.Bitmap ($W, $H)
  $g = [System.Drawing.Graphics]::FromImage($crop)
  $g.DrawImage($src, (New-Object System.Drawing.Rectangle(0,0,$W,$H)),
                     (New-Object System.Drawing.Rectangle($X,$Y,$W,$H)), [System.Drawing.GraphicsUnit]::Pixel)
  $g.Dispose(); $src.Dispose(); $src = $crop
}

$pen = New-Object System.Drawing.Pen ([System.Drawing.Color]::$Color), $Thickness
$g2 = [System.Drawing.Graphics]::FromImage($src)
$g2.SmoothingMode = 'AntiAlias'
if ($RectW -gt 0 -and $RectH -gt 0) {
  $g2.DrawRectangle($pen, $RectX, $RectY, $RectW, $RectH)
}
if ($ArrowFromX -ge 0 -and $ArrowToX -ge 0) {
  $g2.DrawLine($pen, $ArrowFromX, $ArrowFromY, $ArrowToX, $ArrowToY)
  # arrow head
  $dx = $ArrowToX - $ArrowFromX; $dy = $ArrowToY - $ArrowFromY
  $len = [Math]::Sqrt($dx*$dx + $dy*$dy); if ($len -lt 1) { $len = 1 }
  $ux = $dx/$len; $uy = $dy/$len
  $size = [Math]::Max(12, $Thickness * 4)
  $bx = $ArrowToX - $ux*$size; $by = $ArrowToY - $uy*$size
  $px = -$uy; $py = $ux
  $p1 = New-Object System.Drawing.Point ([int]($bx + $px*$size/2), [int]($by + $py*$size/2))
  $p2 = New-Object System.Drawing.Point ([int]($bx - $px*$size/2), [int]($by - $py*$size/2))
  $pt = New-Object System.Drawing.Point ([int]$ArrowToX, [int]$ArrowToY)
  $g2.DrawPolygon($pen, @($pt, $p1, $p2))
}
$g2.Dispose(); $pen.Dispose()

if (($Scale -ne 1.0 -and $Scale -gt 0) -or $Invert -or $Gray) {
  if ($Scale -le 0) { $Scale = 1.0 }
  $nw = [int]($src.Width * $Scale); $nh = [int]($src.Height * $Scale)
  $big = New-Object System.Drawing.Bitmap ($nw, $nh)
  $g3 = [System.Drawing.Graphics]::FromImage($big)
  $g3.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
  $g3.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::Half
  if ($Invert -or $Gray) {
    $cm = New-Object System.Drawing.Imaging.ColorMatrix
    if ($Invert) { $cm.Matrix00 = -1; $cm.Matrix11 = -1; $cm.Matrix22 = -1 } else { $cm.Matrix00 = 1; $cm.Matrix11 = 1; $cm.Matrix22 = 1 }
    if ($Gray) {
      $cm.Matrix00 = 0.299; $cm.Matrix01 = 0.299; $cm.Matrix02 = 0.299
      $cm.Matrix10 = 0.587; $cm.Matrix11 = 0.587; $cm.Matrix12 = 0.587
      $cm.Matrix20 = 0.114; $cm.Matrix21 = 0.114; $cm.Matrix22 = 0.114
      $cm.Matrix44 = 1
    } else { $cm.Matrix44 = 1 }
    $attr = New-Object System.Drawing.Imaging.ImageAttributes
    [void]$attr.SetColorMatrix($cm)
    $g3.DrawImage($src, (New-Object System.Drawing.Rectangle(0,0,$nw,$nh)), 0, 0, $src.Width, $src.Height, [System.Drawing.GraphicsUnit]::Pixel, $attr)
    $attr.Dispose()
  } else {
    $g3.DrawImage($src, (New-Object System.Drawing.Rectangle(0,0,$nw,$nh)))
  }
  $g3.Dispose(); $src.Dispose(); $src = $big
  $W = $nw; $H = $nh
}

$dir = Split-Path -Parent $Out
if ($dir -and -not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
if (Test-Path $Out) { Remove-Item $Out -Force }
$src.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
$src.Dispose()
Write-Output ("OK " + $Out + " " + $W + "x" + $H)
