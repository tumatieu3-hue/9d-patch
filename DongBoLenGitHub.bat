@echo off
chcp 65001 >nul
python "%~dp0publish_patch.py"
pause
