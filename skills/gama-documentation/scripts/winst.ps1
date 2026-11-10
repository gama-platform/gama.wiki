param([string]$TitleMatch='gama-wiki-screenshots',[Parameter(Mandatory=$true)][ValidateSet('minimize','restore','refresh','top')][string]$Action)
$sig = @'
using System;
using System.Runtime.InteropServices;
using System.Text;
public static class WS {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc cb, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumChildWindows(IntPtr p, EnumProc cb, IntPtr l);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool RedrawWindow(IntPtr h, IntPtr r, IntPtr u, uint flags);
  [DllImport("user32.dll")] public static extern bool SetProcessDpiAwarenessContext(IntPtr c);
}
'@
if (-not ('WS' -as [type])) { Add-Type -TypeDefinition $sig }
try { [void][WS]::SetProcessDpiAwarenessContext([IntPtr](-4)) } catch {}
$found = @()
$cb = { param($h,$l)
  if ([WS]::IsWindowVisible($h)) {
    $len = [WS]::GetWindowTextLength($h)
    if ($len -gt 0) {
      $sb = New-Object System.Text.StringBuilder ($len+2)
      [void][WS]::GetWindowText($h, $sb, $sb.Capacity)
      if ($sb.ToString() -like "*$TitleMatch*") { $script:found += $h; return $false }
    }
  }
  return $true }
[void][WS]::EnumWindows($cb, [IntPtr]::Zero)
if ($found.Count -eq 0) { Write-Output 'NO_WINDOW'; exit 1 }
$h = $found[0]
switch ($Action) {
  'minimize' { [void][WS]::ShowWindow($h, 6) }
  'restore'  { [void][WS]::ShowWindow($h, 9); [void][WS]::SetForegroundWindow($h) }
  'top'      { [void][WS]::SetForegroundWindow($h) }
  'refresh'  {
    $kids = { param($c,$l) [void][WS]::RedrawWindow($c, [IntPtr]::Zero, [IntPtr]::Zero, 0x1887); return $true }
    [void][WS]::EnumChildWindows($h, $kids, [IntPtr]::Zero)
    [void][WS]::RedrawWindow($h, [IntPtr]::Zero, [IntPtr]::Zero, 0x1887)
  }
}
Write-Output ($Action + ' done hwnd=' + $h)
