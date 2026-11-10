param([string]$Root = (Get-Location).Path, [string]$Clone = '')
$root = $Root
if ($Clone -eq '') {
  $clone = $env:GAMA_CLONE
  if (-not $clone) { $clone = Join-Path (Split-Path $root -Parent) 'gama' }
}
if (-not (Test-Path (Join-Path $clone 'gama.library'))) {
  Write-Output ('NO_CLONE ' + $clone + '  -  pass -Clone <path to a gama-platform/gama checkout>, or set GAMA_CLONE')
  exit 2
}
$seen = @{}
foreach ($f in Get-ChildItem -Path $root -Recurse -Filter *.md) {
  if ($f.FullName -match '\\(tmp|\.git|\.goose|\.claude|skills\\gama-documentation)\\') { continue }
  $rel = $f.FullName.Substring($root.Length + 1)
  $lines = [System.IO.File]::ReadAllLines($f.FullName)
  for ($i = 0; $i -lt $lines.Count; $i++) {
    foreach ($m in [regex]::Matches($lines[$i], 'https://github\.com/gama-platform/gama/(?:blob|tree)/[^/\s"]+/[^\s"|]+')) {
      $u = $m.Value
      $p = [uri]::UnescapeDataString($u)
      $p = $p -replace '^https://github\.com/gama-platform/gama/(?:blob|tree)/[^/]+/', ''
      $p = $p -replace '#.*$', ''
      # the sentence punctuation and the markdown closing parenthesis are not part of the path
      $again = $true
      while ($again) {
        $again = $false
        foreach ($tail in @('.', ',', ';', ':', '!', '?', ')', '/')) {
          if ($p.EndsWith($tail)) {
            if ($tail -eq ')' -and ([regex]::Matches($p, '\(').Count -ge [regex]::Matches($p, '\)').Count)) { continue }
            $p = $p.Substring(0, $p.Length - 1); $again = $true
          }
        }
      }
      $local = Join-Path $clone ($p -replace '/', '\')
      $key = "$rel|$p"
      if ($seen.ContainsKey($key)) { continue }
      $seen[$key] = $true
      if (-not (Test-Path -LiteralPath $local)) {
        Write-Output ("MISSING  {0}:{1}  {2}" -f $rel, ($i+1), $p)
      }
    }
  }
}
Write-Output ("checked {0} unique links" -f $seen.Count)
