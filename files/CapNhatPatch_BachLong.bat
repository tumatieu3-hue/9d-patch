@echo off
chcp 65001 >nul
cd /d "%~dp0"
title [9DRAGONS BACH LONG] TU DONG CAP NHAT PATCH MOI NHAT
color 0A

echo ==============================================================================
echo       9DRAGONS BẠCH LONG ONLINE - KIEM TRA ^& TU DONG CAP NHAT BAN VA
echo       (Tu dong nhan dien thu muc - Hoat dong doc lap 100%% tren moi may tinh)
echo ==============================================================================
echo.

if exist "%~dp0AutoPatchUpdater.exe" (
    "%~dp0AutoPatchUpdater.exe" "%~dp0."
    goto :done
)

where python >nul 2>&1
if %errorlevel% equ 0 (
    if exist "%~dp0AutoPatchUpdater.py" (
        python "%~dp0AutoPatchUpdater.py" "%~dp0."
        goto :done
    )
)

echo [!] Khong tim thay AutoPatchUpdater.exe hoac Python tren may!
echo [*] Dang tien hanh tu dong bien dich AutoPatchUpdater.exe bang trinh csc cua Windows...
if exist "%SystemRoot%\Microsoft.NET\Framework64\v4.0.30319\csc.exe" (
    "%SystemRoot%\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /target:exe /out:"%~dp0AutoPatchUpdater.exe" /r:System.dll /r:System.Core.dll /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll "%~dp0AutoPatchUpdater.cs" >nul 2>&1
    if exist "%~dp0AutoPatchUpdater.exe" (
        "%~dp0AutoPatchUpdater.exe" "%~dp0."
        goto :done
    )
)

:done
echo.
pause
