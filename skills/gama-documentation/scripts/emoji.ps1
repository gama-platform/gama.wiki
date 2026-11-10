$root = (Get-Location).Path
$files = Get-ChildItem -Recurse -Filter *.md | Where-Object { $_.FullName -notmatch '\\tmp\\' -and $_.FullName -notmatch '\\\.git\\' }
# characters of interest, expressed as code points
$cps = @(0x1F680,0x2705,0x274C,0x1F4A1,0x26A0,0x25AA,0x2B50,0x1F525,0x1F3AF,0x1F447,0x1F642,0x2728,0x1F9E0,0x1F4DA,0x2757,0x2753,0x1F44D,0x1F449,0x1F680,0x2705,0x274C,0x26A0,0x1F4CC,0x1F389,0x1F4DD,0x1F50D,0x2699,0x1F9ED,0x1F4C8,0x1F6E0)
$cps = $cps | Select-Object -Unique
foreach ($f in $files) {
  $lines = [IO.File]::ReadAllLines($f.FullName)
  for ($i = 0; $i -lt $lines.Count; $i++) {
    $l = $lines[$i]
    $found = @()
    for ($j = 0; $j -lt $l.Length; $j++) {
      $c = [int]$l[$j]
      if ($c -ge 0xD800 -and $c -le 0xDBFF -and $j -lt $l.Length - 1) {
        $lo = [int]$l[$j + 1]
        if ($lo -ge 0xDC00 -and $lo -le 0xDFFF) {
          $c = 0x10000 + (($c - 0xD800) * 0x400) + ($lo - 0xDC00)
          $j++
        }
      }
      if ($cps -contains $c) { $found += ('U+' + $c.ToString('X4')) }
      elseif ($c -gt 0xFFFF) { $found += ('ASTRAL U+' + $c.ToString('X4')) }
      elseif ($c -ge 0xD800 -and $c -le 0xDBFF) {
        $hi = $c; $lo = 0xDC00
        if ($j + 1 -lt $l.Length) { $lo = [int]$l[$j + 1] }
        if ($lo -ge 0xDC00 -and $lo -le 0xDFFF) {
          $cp = 0x10000 + (($hi - 0xD800) * 0x400) + ($lo - 0xDC00)
          if ($cps -contains $cp) { $found += ('U+' + $cp.ToString('X5')) } else { $found += ('EMOJI-PAIR U+' + $cp.ToString('X5')) }
          $j++
        }
      }
    }
    if ($found.Count -gt 0) {
      Write-Output ($f.FullName.Replace($root + '\', '') + ':' + ($i + 1) + '  [' + (($found | Select-Object -Unique) -join ' ') + ']')
      Write-Output ('      ' + $l.Trim().Substring(0, [Math]::Min(120, $l.Trim().Length)))
    }
  }
}
Write-Output '--- done'
