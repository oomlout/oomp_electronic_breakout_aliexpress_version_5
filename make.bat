@echo off
setlocal
if "%~1"=="" goto usage
if not "%~3"=="" goto usage
if not "%~2"=="" if not "%~2"=="--plan" if not "%~2"=="--check" if not "%~2"=="--presentation" goto usage
pushd "%~dp0" || exit /b 1
py -3.12 -u action_generate_breakout.py "%~1" %~2
set "result=%errorlevel%"
popd
exit /b %result%
:usage
echo Usage: make electronic_breakout_..._aliexpress [--plan or --check or --presentation]
exit /b 2
