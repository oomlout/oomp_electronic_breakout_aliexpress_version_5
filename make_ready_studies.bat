@echo off
setlocal
pushd "%~dp0" || exit /b 1
py -3.12 -u -m kicad_agents.build_ready %*
set "result=%errorlevel%"
popd
exit /b %result%
