param(
  [Parameter(Mandatory=$true)][string]$Out,
  [int]$Index = 0,
  [switch]$List
)
Add-Type -AssemblyName System.Drawing
$sig = @'
using System;
using System.Runtime.InteropServices;
using System.Text;
public static class M {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc cb, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumChildWindows(IntPtr p, EnumProc cb, IntPtr l);
  [DllImport("user32.dll")] public static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool SetProcessDpiAwarenessContext(IntPtr c);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
}
'@
if (-not ('M' -as [type])) { Add-Type -TypeDefinition $sig }
try { [void][M]::SetProcessDpiAwarenessContext([IntPtr](-4)) } catch { }

function ClassName([IntPtr]$h) {
  $sb = New-Object System.Text.StringBuilder 256
  [void][M]::GetClassName($h, $sb, $sb.Capacity)
  return $sb.ToString()
}

$found = New-Object System.Collections.Generic.List[object]
$cb = [M+EnumProc] {
  param($h, $l)
  if ([M]::IsWindowVisible($h) -and (ClassName $h) -eq '#32768') {
    $r = New-Object M+RECT
    [void][M]::GetWindowRect($h, [ref]$r)
    if (($r.Right - $r.Left) -gt 5 -and ($r.Bottom - $r.Top) -gt 5) {
      $found.Add([pscustomobject]@{ Hwnd = $h; Left = $r.Left; Top = $r.Top; Right = $r.Right; Bottom = $r.Bottom })
    }
  }
  return $true
}
[void][M]::EnumWindows($cb, [IntPtr]::Zero)
if ($found.Count -eq 0) { [void][M]::EnumChildWindows([IntPtr]::Zero, $cb, [IntPtr]::Zero) }

if ($List) {
  foreach ($f in $found) { Write-Output ($f.Left.ToString() + ',' + $f.Top.ToString() + ' - ' + $f.Right.ToString() + 'x' + $f.Bottom.ToString()) }
  Write-Output ('MENUS=' + $found.Count)
  exit 0
}
if ($found.Count -eq 0) { Write-Output 'NO_MENU_WINDOW'; exit 1 }
if ($Index -ge $found.Count) { $Index = $found.Count - 1 }
$m = $found[$Index]
$w = $m.Right - $m.Left; $h = $m.Bottom - $m.Top
$bmp = New-Object System.Drawing.Bitmap ($w, $h)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($m.Left, $m.Top, 0, 0, (New-Object System.Drawing.Size($w, $h)))
$g.Dispose()
$dir = Split-Path -Parent $Out
if ($dir -and -not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
if (Test-Path $Out) { Remove-Item $Out -Force }
$bmp.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
Write-Output ('SAVED ' + $Out + ' ' + $w + 'x' + $h + ' at ' + $m.Left + ',' + $m.Top + ' (of ' + $found.Count + ' menu windows)')
