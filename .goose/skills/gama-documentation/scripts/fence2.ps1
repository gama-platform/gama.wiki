$root = (Get-Location).Path
$files = Get-ChildItem -Recurse -Filter *.md | Where-Object { $_.FullName -notmatch '\\tmp\\' -and $_.FullName -notmatch '\\\.git\\' }
$bad = 0
foreach ($f in $files) {
  $lines = [IO.File]::ReadAllLines($f.FullName)
  $inFence = $false
  $openLine = 0
  $count = 0
  for ($i = 0; $i -lt $lines.Count; $i++) {
    $t = $lines[$i].Trim()
    if (-not $t.StartsWith('```')) {
      # remove inline code spans so that ``` inside `...` is ignored
      $stripped = [regex]::Replace($lines[$i], '`[^`]*`', '')
      if (-not $stripped.Trim().StartsWith('```')) { continue }
    }
    if (-not $inFence) { $inFence = $true; $openLine = $i + 1 } else { $inFence = $false }
    $count++
  }
  if ($inFence) {
    $bad++
    Write-Output ('UNCLOSED  ' + $f.FullName.Replace($root + '\', '') + '  opened at line ' + $openLine + '  (fence lines=' + $count + ')')
  }
  elseif ($count % 2 -ne 0) {
    $bad++
    Write-Output ('ODD       ' + $f.FullName.Replace($root + '\', '') + '  fence lines=' + $count)
  }
}
Write-Output ('--- files checked: ' + $files.Count + '  problems: ' + $bad)
