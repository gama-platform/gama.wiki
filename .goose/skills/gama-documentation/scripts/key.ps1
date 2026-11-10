param([string]$Text='',[switch]$Enter,[int]$Delay=20,[string[]]$Keys='',[switch]$SK,[switch]$Ctrl,[switch]$Shift,[switch]$Alt)
Add-Type -AssemblyName System.Windows.Forms
$sig = @'
using System;
using System.Runtime.InteropServices;
public static class K {
  [DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
  [DllImport("user32.dll")] public static extern bool SetProcessDpiAwarenessContext(IntPtr c);
}
'@
if (-not ('K' -as [type])) { Add-Type -TypeDefinition $sig }
try { [void][K]::SetProcessDpiAwarenessContext([IntPtr](-4)) } catch {}
if ($SK) {
  function Esc([string]$s) {
    $o = ''
    foreach ($c in $s.ToCharArray()) {
      if ('+^%~(){}[]'.Contains($c)) { $o += '{' + $c + '}' } else { $o += $c }
    }
    return $o
  }
  if ($Text -ne '') { [System.Windows.Forms.SendKeys]::SendWait((Esc $Text)); Start-Sleep -Milliseconds $Delay }
  foreach ($k in $Keys) { if ($k) { [System.Windows.Forms.SendKeys]::SendWait('{' + $k.ToUpper() + '}'); Start-Sleep -Milliseconds $Delay } }
  if ($Enter) { [System.Windows.Forms.SendKeys]::SendWait('{ENTER}') }
  Write-Output 'SENT via SendKeys'
  exit
}
function Uni([char]$c) {
  $code = [int]$c
  [K]::keybd_event([byte]0xE7, [byte]($code -band 0xFF), 4, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 8
  [K]::keybd_event([byte]0xE7, [byte]($code -band 0xFF), 6, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds $Delay
}
function VKey([int]$vk) {
  [K]::keybd_event([byte]$vk, [byte]0, 0, [UIntPtr]::Zero); Start-Sleep -Milliseconds 20
  [K]::keybd_event([byte]$vk, [byte]0, 2, [UIntPtr]::Zero); Start-Sleep -Milliseconds $Delay
}
$mods = @()
if ($Ctrl) { $mods += 17 }
if ($Alt) { $mods += 18 }
if ($Shift) { $mods += 16 }
foreach ($m in $mods) { [K]::keybd_event([byte]$m, [byte]0, 0, [UIntPtr]::Zero); Start-Sleep -Milliseconds 15 }
foreach ($ch in $Text.ToCharArray()) { Uni $ch }
foreach ($k in $Keys) {
  $kk = $k.ToUpper()
  switch ($kk) {
    'ENTER' { VKey 13 } 'RETURN' { VKey 13 } 'TAB' { VKey 9 } 'ESC' { VKey 27 }
    'DOWN' { VKey 40 } 'UP' { VKey 38 } 'F5' { VKey 116 } 'F10' { VKey 121 }
    'DELETE' { VKey 46 } 'BACKSPACE' { VKey 8 } 'HOME' { VKey 36 } 'END' { VKey 35 }
    'SPACE' { VKey 32 } 'LEFT' { VKey 37 } 'RIGHT' { VKey 39 }
    default {
      if ($kk.Length -eq 1) {
        $c = [int][char]$kk
        if ($c -ge 65 -and $c -le 90) { VKey $c }
        elseif ($c -ge 48 -and $c -le 57) { VKey $c }
        else { Write-Output ('UNKNOWN_KEY ' + $k) }
      } elseif ($kk) { Write-Output ('UNKNOWN_KEY ' + $k) }
    }
  }
}
if ($Enter) { VKey 13 }
foreach ($m in @($mods | ForEach-Object { $_ })) { }
for ($i = $mods.Count - 1; $i -ge 0; $i--) { [K]::keybd_event([byte]$mods[$i], [byte]0, 2, [UIntPtr]::Zero); Start-Sleep -Milliseconds 15 }
Write-Output ('SENT kb text_len=' + $Text.Length)
