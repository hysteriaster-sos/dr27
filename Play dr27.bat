@echo off
title dr27
cd /d "%~dp0"

set "RENPY=C:\Users\competition\renpy-8.6.2-sdk\renpy.exe"

if not exist "%RENPY%" (
    echo.
    echo Could not find the Ren'Py SDK at:
    echo   %RENPY%
    echo.
    echo Install Ren'Py 8.6.2 there, or edit RENPY in this file.
    pause
    exit /b 1
)

start "" "%RENPY%" "%~dp0."
