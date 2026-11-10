param([string]$x)
$t = [IO.File]::ReadAllText($x)
$crlf = ([regex]::Matches($t, "`r`n")).Count
$lf = ([regex]::Matches($t, "(?<!`r)`n")).Count
$hasBom = $false
$b = [IO.File]::ReadAllBytes($x)
if ($b.Length -ge 3 -and $b[0] -eq 0xEF -and $b[1] -eq 0xBB -and $b[2] -eq 0xBF) { $hasBom = $true }
Write-Output ($x + "  CRLF=" + $crlf + " bareLF=" + $lf + " BOM=" + $hasBom)
if ($crlf -eq 0 -and $lf -gt 0) {
  $n = $t -replace "(?<!`r)`n", "`r`n"
  $enc = New-Object System.Text.UTF8Encoding($hasBom)
  [IO.File]::WriteAllText($x, $n, $enc)
  Write-Output "  -> converted to CRLF"
} elseif ($lf -gt 0) {
  $n = $t -replace "(?<!`r)`n", "`r`n"
  $enc = New-Object System.Text.UTF8Encoding($hasBom)
  [IO.File]::WriteAllText($x, $n, $enc)
  Write-Output "  -> mixed normalised to CRLF"
}
