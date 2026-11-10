param([int]$X=-99999,[int]$Y=-99999,[int]$ToX=-99999,[int]$ToY=-99999,[ValidateSet('left','right','none')][string]$Button='left',[switch]$Click,[switch]$Dbl,[switch]$Down,[switch]$Up,[int]$Pause=120,[switch]$MoveOnly)
Add-Type -AssemblyName System.Windows.Forms
$sig = @'
using System;
using System.Runtime.InteropServices;
public static class M {
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint dx, uint dy, uint d, int e);
  [DllImport("user32.dll")] public static extern bool SetProcessDpiAwarenessContext(IntPtr c);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
}
'@
if (-not ('M' -as [type])) { Add-Type -TypeDefinition $sig }
try { [void][M]::SetProcessDpiAwarenessContext([IntPtr](-4)) } catch {}
try { [void][M]::SetProcessDPIAware() } catch {}
$LEFTDOWN=2; $LEFTUP=4; $RIGHTDOWN=8; $RIGHTUP=16
function Pos($x,$y) {
  for ($t = 0; $t -lt 4; $t++) {
    [void][M]::SetCursorPos($x,$y)
    Start-Sleep -Milliseconds 60
    $cp = [System.Windows.Forms.Cursor]::Position
    if ($cp.X -eq $x -and $cp.Y -eq $y) { return $true }
    Start-Sleep -Milliseconds 60
  }
  Write-Output ('POS_MISMATCH wanted ' + $x + ',' + $y + ' got ' + $cp.X + ',' + $cp.Y)
  return $false
}
if ($X -ne -99999 -and $Y -ne -99999) { if (-not (Pos $X $Y)) { Write-Output 'ABORT_POS'; exit 2 } }
if ($Down) {
  if ($Button -eq 'left') { [M]::mouse_event($LEFTDOWN,0,0,0,0) } else { [M]::mouse_event($RIGHTDOWN,0,0,0,0) }
  Start-Sleep -Milliseconds $Pause
  if ($Up) { if ($Button -eq 'left') { [M]::mouse_event($LEFTUP,0,0,0,0) } else { [M]::mouse_event($RIGHTUP,0,0,0,0) } }
  Write-Output 'DRAG_STEP_DONE'; exit
}
if ($Click -and $X -ne -99999) {
  if ($Button -eq 'left') {
    [M]::mouse_event($LEFTDOWN,0,0,0,0); Start-Sleep -Milliseconds 40; [M]::mouse_event($LEFTUP,0,0,0,0)
    if ($Dbl) { Start-Sleep -Milliseconds 80; [M]::mouse_event($LEFTDOWN,0,0,0,0); Start-Sleep -Milliseconds 40; [M]::mouse_event($LEFTUP,0,0,0,0) }
  } else {
    [M]::mouse_event($RIGHTDOWN,0,0,0,0); Start-Sleep -Milliseconds 40; [M]::mouse_event($RIGHTUP,0,0,0,0)
  }
  Start-Sleep -Milliseconds $Pause
}
if ($ToX -ne -99999 -and $ToY -ne -99999 -and -not $MoveOnly) {
  if ($Button -eq 'left') { [M]::mouse_event($LEFTDOWN,0,0,0,0) } else { [M]::mouse_event($RIGHTDOWN,0,0,0,0) }
  Start-Sleep -Milliseconds 80
  $steps = 12
  $sx = $X; $sy = $Y
  for ($i=1; $i -le $steps; $i++) {
    $cx = [int]($sx + ($ToX-$sx)*$i/$steps); $cy = [int]($sy + ($ToY-$sy)*$i/$steps)
    [void][M]::SetCursorPos($cx,$cy); Start-Sleep -Milliseconds 25
  }
  Start-Sleep -Milliseconds 80
  if ($Button -eq 'left') { [M]::mouse_event($LEFTUP,0,0,0,0) } else { [M]::mouse_event($RIGHTUP,0,0,0,0) }
  Start-Sleep -Milliseconds $Pause
}
Write-Output ('POINTER at ' + [System.Windows.Forms.Cursor]::Position.X + ',' + [System.Windows.Forms.Cursor]::Position.Y)
