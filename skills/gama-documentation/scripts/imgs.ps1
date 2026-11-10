$root = (Get-Location).Path
$miss = 0
Get-ChildItem -Recurse -Filter *.md | Where-Object { $_.FullName -notmatch '\\tmp\\' } | ForEach-Object {
  $f = $_
  $t = [IO.File]::ReadAllText($f.FullName)
  $t = [regex]::Replace($t, '(?s)<!--.*?-->', '')
  $pat = '!\[[^\]]*\]\(([^)\s]+)\)'
  foreach ($m in [regex]::Matches($t, $pat)) {
    $u = $m.Groups[1].Value
    if ($u -match '^https?:' -or $u -match '^data:') { continue }
    $p = $u -replace '%20', ' '
    if (-not (Test-Path (Join-Path $root $p))) {
      $miss++
      Write-Output ('MISSIMG ' + $f.FullName.Replace($root + '\', '') + ' :: ' + $u)
    }
  }
}
Write-Output ('MISSING_IMAGE_REFS ' + $miss)
