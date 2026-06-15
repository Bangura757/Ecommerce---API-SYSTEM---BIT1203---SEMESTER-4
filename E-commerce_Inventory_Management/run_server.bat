@echo off
REM Start the E-commerce Inventory Management API Server
cd /d "%~dp0"
python -m uvicorn inventory_api.main:app --reload
pause
