param([Parameter(Mandatory=$true)][string]$Path,[string]$Pattern='[\u2013\u2014\u2018\u2019\u201c\u201d\u2026\u2212\u00A0\u2192\u25B6]')
$t = [IO.File]::ReadAllText($Path)
$lines = $t -split "`n"
$n = 0
for ($i = 0; $i -lt $lines.Count; $i++) {
  $ms = [regex]::Matches($lines[$i], $Pattern)
  foreach ($m in $ms) {
    $n++
    $code = [int][char]$m.Value
    Write-Output (($i+1).ToString() + ': U+' + $code.ToString('X4') + ' :: ' + $lines[$i].Trim())
  }
}
Write-Output ('TOTAL=' + $n)
