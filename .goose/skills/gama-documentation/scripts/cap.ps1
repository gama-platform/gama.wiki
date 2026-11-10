param(
  [Parameter(Mandatory = $true)][string]$Title,
  [Parameter(Mandatory = $true)][string]$Out,
  [string]$Match = 'contains',
  [int]$Top = 0,
  [switch]$ClientOnly,
  [switch]$Maximize,
  [switch]$NoFocus,
  [int]$Bx = -1,[int]$By = -1,[int]$Bw = -1,[int]$Bh = -1,
  [switch]$FullScreen
)
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms
$sig = @'
using System;
using System.Runtime.InteropServices;
public static class W {
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr h, ref POINT p);
  [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X, Y; }
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr h, int x, int y, int w, int ht, bool repaint);
  [DllImport("user32.dll")] public static extern bool SetProcessDpiAwarenessContext(IntPtr c);
  [DllImport("user32.dll")] public static extern IntPtr MonitorFromWindow(IntPtr h, int flag);
  [DllImport("shcore.dll")] public static extern int GetDpiForMonitor(IntPtr m, int t, out uint dx, out uint dy);
}
'@
if (-not ('W' -as [type])) { Add-Type -TypeDefinition $sig }
try { [void][W]::SetProcessDpiAwarenessContext([IntPtr]( -4)) } catch { }
try { [void][W]::SetProcessDPIAware() } catch { }

function Enum-Windows([IntPtr]$hwnd, [IntPtr]$lparam) {
  if ([W2]::IsWindowVisible($hwnd)) {
    $len = [W2]::GetWindowTextLength($hwnd)
    if ($len -gt 0) {
      $sb = New-Object System.Text.StringBuilder ($len + 2)
      [void][W2]::GetWindowText($hwnd, $sb, $sb.Capacity)
      $script:wins += [pscustomobject]@{ Hwnd = $hwnd; Title = $sb.ToString() }
    }
  }
  return $true
}
$script:wins = @()
$sig2 = @'
using System;
using System.Runtime.InteropServices;
public static class W2 {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc cb, IntPtr l);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, System.Text.StringBuilder s, int n);
}
'@
if (-not ('W2' -as [type])) { Add-Type -TypeDefinition $sig2 }
[void][W2]::EnumWindows({ param($h, $l) [void](Enum-Windows $h $l); return $true }, [IntPtr]::Zero)

$w = $null
foreach ($c in $script:wins) {
  if ($Match -eq 'contains') { if ($c.Title -like "*$Title*") { $w = $c; break } }
  else { if ($c.Title -eq $Title) { $w = $c; break } }
}
if (-not $w) { Write-Output ('NO_WINDOW matching: ' + $Title); $script:wins | ForEach-Object { Write-Output ('  avail: ' + $_.Title) }; exit 1 }

if ([W]::IsIconic($w.Hwnd)) { [void][W]::ShowWindow($w.Hwnd, 9) }  # SW_RESTORE
if ($Maximize) { [void][W]::ShowWindow($w.Hwnd, 3) }                # SW_MAXIMIZE
if ($Bw -gt 0 -and $Bh -gt 0) { [void][W]::MoveWindow($w.Hwnd, $Bx, $By, $Bw, $Bh, $true) }
if (-not $NoFocus) {
  [void][W]::BringWindowToTop($w.Hwnd)
  [void][W]::SetForegroundWindow($w.Hwnd)
  Start-Sleep -Milliseconds 800
} else {
  Start-Sleep -Milliseconds 60
}

if ($FullScreen) {
  $b = [System.Windows.Forms.SystemInformation]::VirtualScreen
  $x = $b.X; $y = $b.Y; $wd = $b.Width; $ht = $b.Height
}
elseif ($ClientOnly) {
  $cr = New-Object W+RECT
  [void][W]::GetClientRect($w.Hwnd, [ref]$cr)
  $pt = New-Object W+POINT
  [void][W]::ClientToScreen($w.Hwnd, [ref]$pt)
  $x = $pt.X; $y = $pt.Y; $wd = $cr.Right; $ht = $cr.Bottom
} else {
  $r = New-Object W+RECT
  [void][W]::GetWindowRect($w.Hwnd, [ref]$r)
  $x = $r.Left; $y = $r.Top; $wd = $r.Right - $r.Left; $ht = $r.Bottom - $r.Top
}
if ($Top -gt 0) { $y += $Top; $ht -= $Top }
if ($wd -le 0 -or $ht -le 0) { Write-Output 'ZERO_SIZE'; exit 1 }

$bmp = New-Object System.Drawing.Bitmap ($wd, $ht)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($x, $y, 0, 0, (New-Object System.Drawing.Size ($wd, $ht)))
$g.Dispose()
$dir = Split-Path -Parent $Out
if ($dir -and -not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
$bmp.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Output ('SAVED ' + $Out + '  ' + $wd + 'x' + $ht + '  title=' + $w.Title)


