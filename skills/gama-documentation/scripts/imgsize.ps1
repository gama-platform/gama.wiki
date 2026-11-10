param([string]$Path='.',[string]$Filter='*.png')
Add-Type -AssemblyName System.Drawing
Get-ChildItem -Path $Path -Filter $Filter | ForEach-Object {
  $i = [System.Drawing.Image]::FromFile($_.FullName)
  Write-Output ($_.Name + ' ' + $i.Width + 'x' + $i.Height)
  $i.Dispose()
}
