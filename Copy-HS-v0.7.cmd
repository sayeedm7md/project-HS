@echo off
setlocal
cd /d "%~dp0"
powershell.exe -NoProfile -Command "$ErrorActionPreference='Stop'; $s=[IO.File]::ReadAllText((Resolve-Path 'docs/HS-3DB-v0.7.txt').Path).Replace([string][char]13,''); $hash=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($s))).Replace('-',''); if($hash -ne 'a272751fa55215aadc851e980fb3ec79e2412b99d0dfac5168111cb8ba8e38e2'){throw 'Prompt mismatch. Nothing copied.'}; Set-Clipboard -Value $s; Write-Host 'Copied v0.7. Check for duplicates before pasting into a new Claude 3D Builds request. No submission made.'"
pause
