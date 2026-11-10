param([string]$TitleMatch='gama-wiki-screenshots',[string]$NameLike='',[int]$MinW=200,[int]$MinH=120,[switch]$DumpAll)
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
$sig = @'
using System;
using System.Runtime.InteropServices;
using System.Text;
public static class WE {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc cb, IntPtr l);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
}
'@
if (-not ('WE' -as [type])) { Add-Type -TypeDefinition $sig }
$hwnds = @()
$cb = { param($h,$l)
  if ([WE]::IsWindowVisible($h)) {
    $len = [WE]::GetWindowTextLength($h)
    if ($len -gt 0) {
      $sb = New-Object System.Text.StringBuilder ($len+2)
      [void][WE]::GetWindowText($h, $sb, $sb.Capacity)
      if ($sb.ToString() -like "*$TitleMatch*") { $script:hwnds += ,@($h, $sb.ToString()); return $false }
    }
  }
  return $true }
[void][WE]::EnumWindows($cb, [IntPtr]::Zero)
if ($hwnds.Count -eq 0) { Write-Output 'NO_WINDOW'; exit 1 }
$hw = $hwnds[0][0]
$wr = New-Object WE+RECT
[void][WE]::GetWindowRect($hw, [ref]$wr)
$wl = $wr.Left; $wt = $wr.Top
Write-Output ('hwnd=' + $hw + ' winrect=' + $wl + ',' + $wt + ' ' + ($wr.Right-$wl) + 'x' + ($wr.Bottom-$wt))
$root = [System.Windows.Automation.AutomationElement]::FromHandle($hw)
$col = $root.FindAll([System.Windows.Automation.TreeScope]::Descendants, [System.Windows.Automation.Condition]::TrueCondition)
Write-Output ('TOTAL=' + $col.Count)
foreach ($e in $col) {
  $r = $e.Current.BoundingRectangle
  $nm = $e.Current.Name
  $ct = $e.Current.ControlType.ProgrammaticName -replace 'ControlType\.',''
  if ($NameLike -ne '' -and $nm -notlike "*$NameLike*") { continue }
  if (-not $DumpAll) { if ($r.Width -lt $MinW -or $r.Height -lt $MinH) { continue } }
  Write-Output ($ct + ' | [' + $nm + '] | img ' + ([int]$r.X - $wl) + ',' + ([int]$r.Y - $wt) + ' ' + [int]$r.Width + 'x' + [int]$r.Height)
}
