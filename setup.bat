@echo off
echo 🏴‍☠️ Configurando Red Hair Pirates Bot 🏴‍☠️
echo ================================================

echo 📦 Instalando dependencias...
py -m pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Error instalando dependencias
    pause
    exit /b 1
)

echo ✅ Dependencias instaladas
echo.

echo 🔧 Configurando bot...
echo 💡 Necesitas configurar tu token y API key de Akash AI

if not exist ".env" (
    echo 📝 Creando archivo de configuración...
    copy "config_template.env" ".env"
    echo ✅ Archivo .env creado
    echo.
    echo 🔑 Ahora edita el archivo .env y agrega:
    echo    - Tu token del bot de Telegram
    echo    - Tu API key de Akash AI
    echo.
    echo 💡 Para obtener tu token: Habla con @BotFather en Telegram
    echo 💡 Para obtener tu API key: Ve a https://akash.ai
) else (
    echo ✅ Archivo .env ya existe
)

echo.
echo 🎉 ¡Configuración completada!
echo 💡 Ahora puedes ejecutar: telegram bot.bat
pause

