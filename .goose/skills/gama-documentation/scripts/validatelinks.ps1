param([string]$Root = (Get-Location).Path, [string]$Clone = '')
$root = $Root
if ($Clone -eq '') { $clone = Join-Path $root 'tmp\gama' } else { $clone = $Clone }
$seen = @{}
foreach ($f in Get-ChildItem -Path $root -Recurse -Filter *.md) {
  if ($f.FullName -like '*\tmp\*' -or $f.FullName -like '*\.git\*') { continue }
  $rel = $f.FullName.Substring($root.Length + 1)
  $lines = [System.IO.File]::ReadAllLines($f.FullName)
  for ($i = 0; $i -lt $lines.Count; $i++) {
    foreach ($m in [regex]::Matches($lines[$i], 'https://github\.com/gama-platform/gama/(?:blob|tree)/[^/)\s"]+/[^\)\|\s"]+')) {
      $u = $m.Value
      $p = [uri]::UnescapeDataString($u)
      $p = $p -replace '^https://github\.com/gama-platform/gama/(?:blob|tree)/[^/]+/', ''
      $p = $p.TrimEnd('/')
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
