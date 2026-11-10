param([string]$Install = 'C:\gama versions\Gama-2026-11', [string]$Xms = '512m', [string]$Xmx = '3G')
$ErrorActionPreference = 'Stop'
$install = $Install
$ini = Get-Content (Join-Path $install 'Gama.ini')
$i = [Array]::IndexOf($ini, '-vmargs')
$vmargs = @($ini[($i + 1)..($ini.Count - 1)]) | ForEach-Object {
  if ($_ -match '^-Xms') { "-Xms$Xms" } elseif ($_ -match '^-Xmx') { "-Xmx$Xmx" } else { $_ }
}
$args = @('-vmargs') + @($vmargs)
$p = Start-Process -FilePath (Join-Path $install 'Gama.exe') -ArgumentList $args -WorkingDirectory $install -PassThru
Write-Output ('BOOTSTRAP_PID=' + $p.Id)
Start-Sleep -Seconds 30
Get-CimInstance Win32_Process | Where-Object { $_.ExecutablePath -like '*Gama-2026-11*' } | ForEach-Object {
  Write-Output ($_.ProcessId.ToString() + ' ' + $_.Name + ' WS_MB=' + [int]($_.WorkingSetSize/1MB))
}
