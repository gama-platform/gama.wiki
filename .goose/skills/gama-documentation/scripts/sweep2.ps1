$root = (Get-Location).Path
$gen = '^(Operators|Statements|BuiltIn|DataTypes|FileTypes|UnitsAndConstants|Exhaustive-list)'
# agent tooling files quote the forbidden phrasings as examples: they are not documentation pages
$files = Get-ChildItem -Recurse -Filter *.md | Where-Object { $_.FullName -notmatch '\\tmp\\' -and $_.FullName -notmatch '\\\.git\\' -and $_.FullName -notmatch '\\\.goose\\' -and $_.FullName -notmatch '\\\.claude\\' -and $_.Name -notmatch '^(AGENTS|CLAUDE)\.md$' }
$labels = @('What it does','What this does','Why it matters','Why use','Why you','Key features','Key takeaways','Key points','In short','In summary','Bottom line','How it works','When to use','At a glance','Quick start','Getting started with','In this section','In this chapter','In this tutorial','In this guide','Note that','Please note','Important:','Warning:','Tip:','Best practices','Common pitfalls','Real-world','Deep dive','Dive into')
$words  = @('seamless','delve','leverage','robust','cutting-edge','state-of-the-art','empower','unlock','game-changer','hassle','effortless','supercharge','streamline','synergy','holistic','under the hood','out of the box','at its core','not only','say goodbye','unlock the power','powerful','amazing','incredible','exciting','blazing fast','world-class')
$emoji  = @([char]0x1F680,[char]0x2705,[char]0x274C,[char]0x1F4A1,[char]0x26A0,[char]0x25AA,[char]0x2B50,[char]0x1F525,[char]0x1F3AF,[char]0x1F447,[char]0x1F642,[char]0x2728,[char]0x1F9E0,[char]0x1F4DA,[char]0x2757,[char]0x2753)
$hits = 0
foreach ($f in $files) {
  if ($f.Name -match $gen) { continue }
  $lines = [IO.File]::ReadAllLines($f.FullName)
  $inFence = $false
  for ($i = 0; $i -lt $lines.Count; $i++) {
    $l = $lines[$i]
    $t = $l.Trim()
    if ($t.StartsWith('```') -or $t.StartsWith('~~~')) { $inFence = -not $inFence; continue }
    if ($inFence) { continue }
    if ($t.StartsWith('[//]:') -or $t.StartsWith('<!--')) { continue }
    $found = @()
    foreach ($e in $emoji) { if ($l.Contains([string]$e)) { $found += ('EMOJI U+' + ([int]$e).ToString('X4')) } }
    foreach ($lab in $labels) {
      if ($l -match ('\*\*\s*' + [regex]::Escape($lab)) ) { $found += ('BOLDLABEL "' + $lab + '"') }
      elseif ($l -match ('(^|\s|>)\*\*' + [regex]::Escape($lab) + '.*\*\*\s*[:.]?(\s|$)')) { $found += ('BOLDLABEL "' + $lab + '"') }
    }
    foreach ($w in $words) {
      if ($l -match ('(?i)\b' + [regex]::Escape($w))) { $found += ('WORD "' + $w + '"') }
    }
    if ($found.Count -gt 0) {
      $hits++
      Write-Output ($f.FullName.Replace($root + '\', '') + ':' + ($i + 1) + '  [' + (($found | Select-Object -Unique) -join '; ') + ']')
      Write-Output ('      ' + $t.Substring(0, [Math]::Min(150, $t.Length)))
    }
  }
}
Write-Output ('--- total flagged lines: ' + $hits)
