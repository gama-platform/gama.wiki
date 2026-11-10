$root = (Get-Location).Path
$gen = '^(Operators|Statements|BuiltIn|DataTypes|FileTypes|UnitsAndConstants|Exhaustive-list)'
# agent tooling files quote the forbidden phrasings as examples: they are not documentation pages
$files = Get-ChildItem -Recurse -Filter *.md | Where-Object { $_.FullName -notmatch '\\tmp\\' -and $_.FullName -notmatch '\\\.git\\' -and $_.FullName -notmatch '\\\.goose\\' -and $_.FullName -notmatch '\\\.claude\\' -and $_.FullName -notmatch '\\skills\\gama-documentation\\' -and $_.Name -notmatch '^(AGENTS|CLAUDE)\.md$' }
$labels = @('What it does','What this does','Why it matters','Why use','Why you','Key features','Key takeaways','Key points','In short','In summary','Bottom line','How it works','When to use','At a glance','Quick start','Getting started with','In this section','In this chapter','In this tutorial','In this guide','Note that','Please note','Important:','Warning:','Tip:','Best practices','Common pitfalls','Real-world','Deep dive','Dive into')
$words  = @('seamless','delve','leverage','robust','cutting-edge','state-of-the-art','empower','unlock','game-changer','hassle','effortless','supercharge','streamline','synergy','holistic','under the hood','out of the box','at its core','not only','say goodbye','unlock the power','powerful','amazing','incredible','exciting','blazing fast','world-class')
$emojiCodes = @(0x1F680,0x2705,0x274C,0x1F4A1,0x26A0,0x25AA,0x2B50,0x1F525,0x1F3AF,0x1F447,0x1F642,0x2728,0x1F9E0,0x1F4DA,0x2757,0x2753)
$emoji = @($emojiCodes | ForEach-Object { ,@($_, [System.Char]::ConvertFromUtf32($_)) })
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
    foreach ($e in $emoji) { if ($l.Contains($e[1])) { $found += ('EMOJI U+' + $e[0].ToString('X4')) } }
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
