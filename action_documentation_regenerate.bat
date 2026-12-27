@echo off
setlocal
cd /d "%~dp0" || exit /b 1
py -3.12 -u action_documentation.py %*
exit /b %errorlevel%
