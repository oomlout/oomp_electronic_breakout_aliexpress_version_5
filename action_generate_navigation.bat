@echo off
setlocal
cd /d "%~dp0" || exit /b 1
py -3.12 -u action_generate_navigation.py %*
exit /b %errorlevel%
