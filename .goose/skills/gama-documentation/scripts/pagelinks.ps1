param([string]$Root = (Get-Location).Path)
$enc = New-Object System.Text.UTF8Encoding($false)
$root = $Root
$names = @{}
$paths = @{}
foreach ($f in Get-ChildItem -Path $root -Recurse -Filter *.md) {
  if ($f.FullName -like '*\tmp\*' -or $f.FullName -like '*\.git\*' -or $f.FullName -like '*\.goose\*') { continue }
  $rel = ($f.FullName.Substring($root.Length + 1) -replace '\\', '/')
  $names[$f.BaseName] = $true
  $paths[$rel] = $true
  $paths[($rel -replace '\.md$', '')] = $true
}
$bad = @{}
foreach ($f in Get-ChildItem -Path $root -Recurse -Filter *.md) {
  if ($f.FullName -like '*\tmp\*' -or $f.FullName -like '*\.git\*' -or $f.FullName -like '*\.goose\*') { continue }
  $rel = $f.FullName.Substring($root.Length + 1)
  if ($f.Name -like 'Operators*' -or $f.Name -eq 'Statements.md') { continue }
  [string[]]$lines = [System.IO.File]::ReadAllLines($f.FullName, $enc)
  $inFence = $false
  for ($i = 0; $i -lt $lines.Count; $i++) {
    $l = $lines[$i]
    if ($l.TrimStart().StartsWith('```')) { $inFence = -not $inFence; continue }
    if ($inFence) { continue }
    # inline code is not markup: `[Title](Page)` inside backticks is an example, not a link
    $l = [regex]::Replace($l, '`[^`]*`', ' ')
    foreach ($m in [regex]::Matches($l, '\]\(([^)\s]+)\)')) {
      $u = $m.Groups[1].Value
      if ($u -match '^(https?:|mailto:|#)') { continue }
      $t = ($u -replace '#.*$', '') -replace '\\', '/'
      if ($t -eq '') { continue }
      if ($t -match '^resources/') { continue }
      if ($t -match '\.(png|jpg|jpeg|gif|svg|pdf|zip|xml|gaml|asc|key|pages|JPG)$') { continue }
      $base = ($t -split '/')[-1]
      if (-not $names.ContainsKey($base) -and -not $paths.ContainsKey($t) -and -not $paths.ContainsKey($t + '.md')) {
        $k = "$rel|$t"
        if (-not $bad.ContainsKey($k)) { $bad[$k] = "$rel : $t" }
      }
    }
  }
}
Write-Output "=== BROKEN PAGE LINKS: $($bad.Count) ==="
foreach ($v in ($bad.Values | Sort-Object)) { Write-Output $v }
