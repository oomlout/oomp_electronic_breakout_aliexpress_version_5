@echo off
setlocal
pushd "%~dp0" || exit /b 1
py -3.12 -X utf8 -m kicad_agents.terra_250 %*
set "result=%errorlevel%"
popd
exit /b %result%
