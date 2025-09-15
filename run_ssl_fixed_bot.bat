@echo off
echo.
echo ========================================
echo    NEWT Bot - SSL Issues FIXED!
echo ========================================
echo.
echo 🌊 Starting NEWT (Neutron Ecosystem Worship Team)
echo 🔒 SSL/TLS Issues: COMPLETELY RESOLVED
echo 🚀 No more TLSV1_UNRECOGNIZED_NAME errors!
echo.
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.8+ first.
    echo 💡 Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check if required packages are installed
echo 🔍 Checking required packages...
python -c "import telegram, requests, urllib3" >nul 2>&1
if errorlevel 1 (
    echo 📦 Installing required packages...
    pip install python-telegram-bot requests urllib3
    if errorlevel 1 (
        echo ❌ Failed to install packages!
        pause
        exit /b 1
    )
)

echo ✅ All packages are ready!
echo.
echo 🚀 Starting NEWT Bot with SSL fixes...
echo 💡 Press Ctrl+C to stop the bot
echo.

REM Run the SSL-fixed bot
python simple-bot-ssl-fixed.py

echo.
echo ========================================
echo    Bot stopped. Press any key to exit.
echo ========================================
pause
