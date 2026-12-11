
@echo off
title Financial Stock Market Analysis

cd /d "%~dp0"

echo Starting Financial Stock Market Analysis...
echo.

start "" cmd /k "python -m uvicorn backend.main:app --reload"

timeout /t 5 /nobreak >nul

start "" http://127.0.0.1:8000/

echo Dashboard launched!
