$root = (Get-Location).Path
$gen = '^(Operators|Statements|BuiltIn|DataTypes|FileTypes|UnitsAndConstants|Exhaustive-list)'
# agent tooling files quote the forbidden phrasings as examples: they are not documentation pages
$files = Get-ChildItem -Recurse -Filter *.md | Where-Object { $_.FullName -notmatch '\\tmp\\' -and $_.FullName -notmatch '\\\.git\\' -and $_.FullName -notmatch '\\\.goose\\' -and $_.FullName -notmatch '\\\.claude\\' -and $_.FullName -notmatch '\\skills\\gama-documentation\\' -and $_.Name -notmatch '^(AGENTS|CLAUDE)\.md$' }
$pats = @(
  '(?i)\bupcoming\b', '(?i)\bcoming soon\b', '(?i)in a (future|next|future) version', '(?i)will be (available|released|added)',
  '(?i)not (yet )?released', '(?i)under development', '(?i)\bsoon\b', '(?i)next release', '(?i)future release',
  '(?i)2026-06', '(?i)2026 development', '(?i)\bunreleased\b', '(?i)\bWIP\b', '(?i)TODO', '(?i)\bTBD\b',
  '(?i)stay tuned', '(?i)we are going to', "(?i)let's see", '(?i)\bIn this (chapter|section|part|tutorial|guide)\b',
  '(?i)you will learn', '(?i)we will (see|look|discover|explore)', '(?i)as we (have )?seen', '(?i)as mentioned above',
  '(?i)\bvery important\b', '(?i)\bplease note\b', '(?i)<details', '</summary>', '(?i)^## Index', '(?i)\bTable of contents\b'
)
foreach ($f in $files) {
  if ($f.Name -match $gen) { continue }
  $lines = [IO.File]::ReadAllLines($f.FullName)
  $inFence = $false
  for ($i = 0; $i -lt $lines.Count; $i++) {
    $t = $lines[$i].Trim()
    if ($t.StartsWith('```') -or $t.StartsWith('~~~')) { $inFence = -not $inFence; continue }
    if ($inFence) { continue }
    if ($t.StartsWith('[//]:')) { continue }
    foreach ($p in $pats) {
      if ($t -match $p) {
        $skip = $false
        if ($p -eq '(?i)TODO' -and $t.StartsWith('<!--')) { $skip = $true }
        if ($p -eq '(?i)2026-06' -and $t -match '(?i)eclipse|based component') { }
        if (-not $skip) {
          Write-Output ($f.FullName.Replace($root + '\', '') + ':' + ($i + 1) + '  {' + $p + '}')
          Write-Output ('      ' + $t.Substring(0, [Math]::Min(130, $t.Length)))
        }
        break
      }
    }
  }
}
Write-Output '--- done'
