param([Parameter(Mandatory=$true)][string]$In,[int]$Tile=120,[int]$Scale=4,[int]$X0=0,[int]$Y0=0,[int]$X1=999999,[int]$Y1=999999,[string]$Contains='')
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTaskGeneric = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function AwaitTask($winRtTask, $resultType) {
  $asTask = $asTaskGeneric.MakeGenericMethod($resultType)
  $netTask = $asTask.Invoke($null, @($winRtTask))
  [void]$netTask.Wait(-1)
  $netTask.Result
}
[Windows.Media.Ocr.OcrEngine,Windows.Foundation.UniversalApiContract,ContentType=WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics,ContentType=WindowsRuntime] | Out-Null
[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime] | Out-Null
$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
function OcrBitmap([System.Drawing.Bitmap]$bmp) {
  $ms = New-Object System.IO.MemoryStream
  $bmp.Save($ms, [System.Drawing.Imaging.ImageFormat]::Png)
  $ms.Position = 0
  $ras = New-Object Windows.Storage.Streams.InMemoryRandomAccessStream
  $dw = [Windows.Storage.Streams.DataWriter]::new($ras)
  $bytes = $ms.ToArray()
  $dw.WriteBytes($bytes)
  [void](AwaitTask ($dw.StoreAsync()) ([uint32]))
  $ras.Seek(0)
  $dec = AwaitTask ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($ras)) ([Windows.Graphics.Imaging.BitmapDecoder])
  $sb = AwaitTask ($dec.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
  $res = AwaitTask ($engine.RecognizeAsync($sb)) ([Windows.Media.Ocr.OcrResult])
  $out = @()
  foreach ($ln in $res.Lines) { $out += $ln.Text }
  $bmp.Dispose(); $ms.Dispose(); $ras.Dispose()
  return $out
}
$img = [System.Drawing.Image]::FromFile((Resolve-Path $In).Path)
$src = New-Object System.Drawing.Bitmap $img
$img.Dispose()
$w = $src.Width; $h = $src.Height
if ($X1 -gt $w) { $X1 = $w }
if ($Y1 -gt $h) { $Y1 = $h }
$cm = New-Object System.Drawing.Imaging.ColorMatrix
$cm.Matrix00 = 0.299; $cm.Matrix01 = 0.299; $cm.Matrix02 = 0.299
$cm.Matrix10 = 0.587; $cm.Matrix11 = 0.587; $cm.Matrix12 = 0.587
$cm.Matrix20 = 0.114; $cm.Matrix21 = 0.114; $cm.Matrix22 = 0.114
for ($y = $Y0; $y -lt $Y1; $y += $Tile) {
  for ($x = $X0; $x -lt $X1; $x += $Tile) {
    $tw = [Math]::Min($Tile, $X1 - $x); $th = [Math]::Min($Tile, $Y1 - $y)
    if ($tw -lt 20 -or $th -lt 20) { continue }
    $sw = $tw * $Scale; $sh = $th * $Scale
    $crop = New-Object System.Drawing.Bitmap ($sw, $sh)
    $g = [System.Drawing.Graphics]::FromImage($crop)
    $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
    $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::Half
    $attr = New-Object System.Drawing.Imaging.ImageAttributes
    [void]$attr.SetColorMatrix($cm)
    $dest = New-Object System.Drawing.Rectangle (0, 0, $sw, $sh)
    $g.DrawImage($src, $dest, $x, $y, $tw, $th, [System.Drawing.GraphicsUnit]::Pixel, $attr)
    $g.Dispose(); $attr.Dispose()
    $lines = @(OcrBitmap $crop)
    if ($Contains -ne '') { $lines = @($lines | Where-Object { $_ -like "*$Contains*" }) }
    if ($lines.Count -gt 0) { Write-Output ($x.ToString() + ',' + $y.ToString() + ' [' + $tw + 'x' + $th + '] :: ' + ($lines -join ' ;; ')) }
  }
}
$src.Dispose()
