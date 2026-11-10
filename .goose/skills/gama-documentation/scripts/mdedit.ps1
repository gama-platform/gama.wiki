<#
  Safe multi-line edit for the wiki files (they are CRLF, UTF-8 without BOM).

  An editing tool that matches text literally usually fails on these files because of the line
  endings, and a blind replacement can silently hit several places. This script refuses to write
  unless the number of matches is exactly what was expected, normalises the replacement to the
  file's own line separator, and preserves the encoding.

  The replacement text should come from a file (-NewFile) whenever it contains quotes, backticks
  or dollar signs: passing such text on the command line through cmd is where mistakes happen.

  powershell -File scripts/mdedit.ps1 -Path Changelog.md -Pattern '## Breaking changes.*?(?=\r?\n## )' -NewFile tmp/newsection.md
#>
param(
  [Parameter(Mandatory = $true)][string]$Path,
  [Parameter(Mandatory = $true)][string]$Pattern,
  [string]$New = '',
  [string]$NewFile = '',
  [int]$Expected = 1,
  [switch]$DryRun
)
if (-not (Test-Path -LiteralPath $Path)) { Write-Output ('NO_FILE ' + $Path); exit 1 }
$t = [IO.File]::ReadAllText($Path)
$eol = "`n"
if ($t -match "`r`n") { $eol = "`r`n" }
if ($NewFile -ne '') {
  if (-not (Test-Path -LiteralPath $NewFile)) { Write-Output ('NO_NEWFILE ' + $NewFile); exit 1 }
  $new = [IO.File]::ReadAllText($NewFile)
} else {
  $new = $New
}
$new = ($new -replace "`r`n", "`n") -replace "`n", $eol
$rx = '(?s)' + $Pattern
$ms = [regex]::Matches($t, $rx)
if ($ms.Count -ne $Expected) {
  Write-Output ('ABORT matches=' + $ms.Count + ' expected=' + $Expected)
  Write-Output ('pattern: ' + $Pattern)
  exit 1
}
$evaluator = [System.Text.RegularExpressions.MatchEvaluator] { param($m) $new }
$t2 = [regex]::Replace($t, $rx, $evaluator)
if ($DryRun) {
  Write-Output ('DRYRUN ok, would write ' + $t.Length + ' -> ' + $t2.Length + ' chars')
  exit 0
}
$enc = New-Object System.Text.UTF8Encoding ($false)
[IO.File]::WriteAllText($Path, $t2, $enc)
Write-Output ('OK replaced ' + $ms.Count + ' occurrence(s); ' + $t.Length + ' -> ' + $t2.Length + ' chars; eol=' + ($eol -replace "`r", 'R' -replace "`n", 'N'))
