param([Parameter(Mandatory=$true)][string]$Path,[string]$Contains='',[int]$MinY=-1,[int]$MaxY=999999,[switch]$Boxes)
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTaskGeneric = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Await($winRtTask, $resultType) {
  $asTask = $asTaskGeneric.MakeGenericMethod($resultType)
  $netTask = $asTask.Invoke($null, @($winRtTask))
  [void]$netTask.Wait(-1)
  $netTask.Result
}
[Windows.Media.Ocr.OcrEngine,Windows.Foundation.UniversalApiContract,ContentType=WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics,ContentType=WindowsRuntime] | Out-Null
[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime] | Out-Null
$full = (Resolve-Path $Path).Path
$file = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($full)) ([Windows.Storage.StorageFile])
$stream = Await ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
$decoder = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
$bitmap = Await ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
Write-Output ('IMAGE ' + $bitmap.PixelWidth + 'x' + $bitmap.PixelHeight)
$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
if ($engine -eq $null) { Write-Output 'NO_OCR_ENGINE'; exit }
$res = Await ($engine.RecognizeAsync($bitmap)) ([Windows.Media.Ocr.OcrResult])
foreach ($line in $res.Lines) {
  $b = $line.BoundingRect
  $y = [int]$b.Y
  if ($y -lt $MinY -or $y -gt $MaxY) { continue }
  $txt = $line.Text
  if ($Contains -ne '' -and $txt -notlike "*$Contains*") { continue }
  if ($Boxes) { Write-Output ('{0},{1} {2}x{3} :: {4}' -f [int]$b.X, $y, [int]$b.Width, [int]$b.Height, $txt) }
  else { Write-Output ('{0},{1} :: {2}' -f [int]$b.X, $y, $txt) }
}
