$ErrorActionPreference = 'Stop'
$roles = @('Arrow','Help','AppStarting','Wait','Crosshair','IBeam','NWPen','No','SizeNS','SizeWE','SizeNWSE','SizeNESW','SizeAll','UpArrow','Hand','Pin','Person')
$systemSchemesPath = 'SOFTWARE\Microsoft\Windows\CurrentVersion\Control Panel\Cursors\Schemes'
$systemSchemes = [Microsoft.Win32.Registry]::LocalMachine.OpenSubKey($systemSchemesPath, $false)
if ($null -eq $systemSchemes) { throw 'Windows default cursor scheme was not found.' }
try { $scheme = [string]$systemSchemes.GetValue('Windows Aero') } finally { $systemSchemes.Close() }
if ([string]::IsNullOrWhiteSpace($scheme)) { throw 'Windows Aero cursor scheme is unavailable.' }
$paths = $scheme.Split([char]',')
if ($paths.Length -lt $roles.Length) { throw 'Windows default cursor scheme is incomplete.' }

$cursorKey = [Microsoft.Win32.Registry]::CurrentUser.CreateSubKey('Control Panel\Cursors')
if ($null -eq $cursorKey) { throw 'Could not open the current user cursor settings.' }
try {
    $cursorKey.SetValue('', 'Windows Aero', [Microsoft.Win32.RegistryValueKind]::String)
    for ($i = 0; $i -lt $roles.Length; $i++) {
        $cursorKey.SetValue($roles[$i], $paths[$i], [Microsoft.Win32.RegistryValueKind]::String)
    }
    $cursorKey.SetValue('Scheme Source', 2, [Microsoft.Win32.RegistryValueKind]::DWord)
} finally { $cursorKey.Close() }

$userSchemes = [Microsoft.Win32.Registry]::CurrentUser.OpenSubKey('Control Panel\Cursors\Schemes', $true)
if ($null -ne $userSchemes) {
    try { $userSchemes.DeleteValue('SnowKingCursors', $false) } finally { $userSchemes.Close() }
}

if (-not ('CursorReload' -as [type])) {
    Add-Type -TypeDefinition @"
using System; using System.Runtime.InteropServices;
public static class CursorReload {
    [DllImport("user32.dll", EntryPoint="SystemParametersInfoW", SetLastError=true)]
    public static extern bool Apply(uint action, uint parameter, IntPtr data, uint flags);
}
"@
}
if (-not [CursorReload]::Apply(0x57, 0, [IntPtr]::Zero, 2)) { throw 'Cursor refresh failed.' }
Write-Host 'Windows default cursor scheme restored.'
