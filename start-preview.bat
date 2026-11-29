@echo off
cd /d "%~dp0"
"%USERPROFILE%\.workbuddy\binaries\python\envs\default\Scripts\mkdocs.exe" serve --dev-addr 127.0.0.1:8000
pause
