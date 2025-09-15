@echo off
echo 🏴‍☠️ Red Hair Pirates Bot - Iniciador 🏴‍☠️
echo ================================================

REM Verificar si Python está instalado
py --version >nul 2>&1
if errorlevel 1 (
    python --version >nul 2>&1
    if errorlevel 1 (
        echo ❌ Error: Python no está instalado o no está en el PATH
        echo 💡 Instala Python desde https://python.org
        pause
        exit /b 1
    )
)

echo ✅ Python detectado
echo.

REM Verificar conectividad a internet
echo 🔍 Verificando conectividad a internet...
ping -n 1 api.telegram.org >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: No hay conexión a internet
    echo 💡 Verifica tu conexión de red
    pause
    exit /b 1
)

echo ✅ Conexión a internet OK
echo.

REM Ejecutar test de conectividad
echo 🧪 Ejecutando test de conectividad...
py test-bot-direct.py
if errorlevel 1 (
    echo.
    echo ❌ Error en el test de conectividad
    echo 💡 Verifica el token del bot y la conexión
    pause
    exit /b 1
)

echo.
echo 🚀 Iniciando el bot...
echo 💡 Presiona Ctrl+C para detener el bot
echo.

REM Ejecutar el bot simple (más estable)
py simple-bot-direct.py

echo.
echo 🏴‍☠️ Bot detenido 🏴‍☠️
pause
