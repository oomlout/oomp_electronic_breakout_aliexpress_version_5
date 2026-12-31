@echo off
setlocal
pushd "%~dp0" || exit /b 1
call make_ready_studies.bat --run
set "result=%errorlevel%"
echo.
if "%result%"=="0" (echo Batch finished. Review the board outputs and logs.) else (echo Batch stopped or some boards failed. See build\ready_studies for logs.)
echo.
pause
popd
exit /b %result%
