@echo off
chcp 65001 >nul
cd /d "%~dp0"

:: 1. Tự động đồng bộ đường dẫn Client vào ndreg.xrg (Đảm bảo chạy 100% trên mọi máy tính, ổ đĩa)
if exist "%~dp0AutoPatchUpdater.exe" (
    "%~dp0AutoPatchUpdater.exe" --sync-only >nul 2>&1
)

:: 2. Khởi chạy Game Launcher Cửu Long Bạch Long
if exist "%~dp09DBachLong.exe" (
    start "" "%~dp09DBachLong.exe"
) else if exist "%~dp0NDLauncher2.exe" (
    start "" "%~dp0NDLauncher2.exe"
) else if exist "%~dp0NINEDRAGONS.EXE" (
    start "" "%~dp0NINEDRAGONS.EXE"
)
exit
