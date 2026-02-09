@echo off
echo ========================================
echo AI News Dashboard - Scraper
echo ========================================
echo.

cd /d %~dp0
python tools\orchestrator.py

echo.
echo ========================================
echo Scraping complete!
echo ========================================
pause
