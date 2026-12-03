# Register for the current user only. Does not change protected Windows defaults.
param([string]$Exe)
if (-not $Exe) {
  $Exe = Join-Path $PSScriptRoot "MPlayer.exe"
  if (-not (Test-Path -LiteralPath $Exe)) { $Exe = Join-Path $PSScriptRoot "dist\MPlayer\MPlayer.exe" }
}
$ErrorActionPreference = 'Stop'
$Exe = (Resolve-Path -LiteralPath $Exe).Path
$classes = 'HKCU:\Software\Classes'
$prog = 'MPlayer.Media'
$base = Join-Path $classes $prog
New-Item -Path "$base\shell\open\command" -Force | Out-Null
Set-Item -Path $base -Value 'M Player Media File'
Set-Item -Path "$base\shell\open\command" -Value ('"{0}" "%1"' -f $Exe)
New-Item -Path "$base\DefaultIcon" -Force | Out-Null
Set-Item -Path "$base\DefaultIcon" -Value ('"{0}",0' -f $Exe)
$cap = 'HKCU:\Software\MPlayer\Capabilities'
New-Item -Path "$cap\FileAssociations" -Force | Out-Null
New-ItemProperty -Path $cap -Name ApplicationName -Value 'M Player' -PropertyType String -Force | Out-Null
New-ItemProperty -Path $cap -Name ApplicationDescription -Value 'M Player native media playback' -PropertyType String -Force | Out-Null
foreach ($ext in '.mp4','.mkv','.avi','.webm','.mov','.m4v','.mp3','.flac','.wav','.m4a','.ts','.hevc') {
  New-ItemProperty -Path "$cap\FileAssociations" -Name $ext -Value $prog -PropertyType String -Force | Out-Null
  $openWith = Join-Path $classes "$ext\OpenWithProgids"
  New-Item -Path $openWith -Force | Out-Null
  New-ItemProperty -Path $openWith -Name $prog -Value '' -PropertyType String -Force | Out-Null
}
New-Item -Path 'HKCU:\Software\RegisteredApplications' -Force | Out-Null
New-ItemProperty -Path 'HKCU:\Software\RegisteredApplications' -Name 'M Player' -Value 'Software\MPlayer\Capabilities' -PropertyType String -Force | Out-Null
Start-Process 'ms-settings:defaultapps'
Write-Host 'Registered M Player. Choose it manually in Windows Default apps.'
