<#
  Which published screenshots come from another operating system, or from an old GAMA?

  Reads the title bar band of every PNG under a folder and OCRs it. A macOS capture shows
  "/Applications/GAMA<version>.app/..." and a Windows one shows the same window without that path.
  Prints one line per suspicious image plus a summary.

  powershell -File tmp/oscheck.ps1 -Root resources\images
#>
param([string]$Root = 'resources\images',[int]$Band = 72,[int]$Scale = 3,[string]$Pattern = '/Applications/|\.app/|Contents/Eclipse|/Users/',
     [string]$Stale = 'Toy Models|msi\.gama\.models|Library models|Visualization and User Interaction|wsGamaRel_1\.8|GamaRel_1\.8|1\.8_3|msi\.gama\.models')
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTaskGeneric = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function AwaitTask($t, $rt) {
  $asTask = $asTaskGeneric.MakeGenericMethod($rt)
  $n = $asTask.Invoke($null, @($t))
  [void]$n.Wait(-1)
  $n.Result
}
[Windows.Media.Ocr.OcrEngine,Windows.Foundation.UniversalApiContract,ContentType=WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics,ContentType=WindowsRuntime] | Out-Null
$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
if ($null -eq $engine) { Write-Output 'NO_OCR_ENGINE'; exit 1 }

function Ocr([System.Drawing.Bitmap]$bmp) {
  $ms = New-Object System.IO.MemoryStream
  $bmp.Save($ms, [System.Drawing.Imaging.ImageFormat]::Png)
  $ras = New-Object Windows.Storage.Streams.InMemoryRandomAccessStream
  $dw = [Windows.Storage.Streams.DataWriter]::new($ras)
  $dw.WriteBytes($ms.ToArray())
  [void](AwaitTask ($dw.StoreAsync()) ([uint32]))
  $ras.Seek(0)
  $dec = AwaitTask ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($ras)) ([Windows.Graphics.Imaging.BitmapDecoder])
  $sb = AwaitTask ($dec.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
  $res = AwaitTask ($engine.RecognizeAsync($sb)) ([Windows.Media.Ocr.OcrResult])
  $out = @(); foreach ($l in $res.Lines) { $out += $l.Text }
  $ms.Dispose(); $ras.Dispose(); $bmp.Dispose()
  return ($out -join ' ')
}

$warm = New-Object System.Drawing.Bitmap (64, 24)
[void](Ocr $warm)
$total = 0; $flag = 0; $notitle = 0; $staleHits = 0
foreach ($f in Get-ChildItem -Path $Root -Recurse -Include *.png,*.jpg,*.jpeg) {
  $total++
  try {
    $img = [System.Drawing.Image]::FromFile($f.FullName)
    $src = New-Object System.Drawing.Bitmap $img
    $img.Dispose()
  } catch { Write-Output ('UNREADABLE ' + $f.FullName); continue }
  $h = [Math]::Min($Band, $src.Height)
  $sw = $src.Width * $Scale; $sh = $h * $Scale
  if ($sw -gt 9000) { $sw = 9000 }
  $crop = New-Object System.Drawing.Bitmap ($sw, $sh)
  $g = [System.Drawing.Graphics]::FromImage($crop)
  $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
  $dest = New-Object System.Drawing.Rectangle (0, 0, $sw, $sh)
  $g.DrawImage($src, $dest, 0, 0, $src.Width, $h, [System.Drawing.GraphicsUnit]::Pixel)
  $g.Dispose()
  $txt = Ocr $crop
  $size = [int](($f.Length - 1) / 1KB + 1)
  if ($txt -match $Stale) {
    $staleHits++
    Write-Output ('STALE    ' + $f.FullName.Replace((Get-Location).Path + '\', '') + '  :: ' + ($txt -replace '\s+', ' ').Substring(0, [Math]::Min(120, $txt.Length)))
  }
  if ($txt -match $Pattern) {
    $flag++
    Write-Output ('FOREIGN  ' + $f.FullName.Replace((Get-Location).Path + '\', '') + '  ' + $src.Width + 'x' + $src.Height + ' ' + $size + 'KB  :: ' + ($txt -replace '\s+', ' ').Substring(0, [Math]::Min(120, $txt.Length)))
  } elseif ($txt -notmatch 'Gama|GAMA') {
    $notitle++
    Write-Output ('NOTITLE  ' + $f.FullName.Replace((Get-Location).Path + '\', '') + '  ' + $src.Width + 'x' + $src.Height + '  :: ' + ($txt -replace '\s+', ' ').Substring(0, [Math]::Min(90, $txt.Length)))
  }
  $src.Dispose()
}
Write-Output ('--- images: ' + $total + '  foreign-os: ' + $flag + '  stale-library-name: ' + $staleHits + '  no-gama-title: ' + $notitle)
