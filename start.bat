@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo 正在启动异环日志清理工具...
echo.
python log_cleaner.py
pause