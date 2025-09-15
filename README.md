# 🏴‍☠️ Red Hair Pirates Bot 🏴‍☠️

Bot de Telegram con integración de Akash AI

## 🚀 Configuración Rápida

### 1. Instalar dependencias
```bash
# Ejecutar el script de configuración
setup.bat
```

### 2. Configurar credenciales
Edita el archivo `.env` y agrega:
- `BOT_TOKEN`: Tu token del bot de Telegram
- `AKASH_API_KEY`: Tu API key de Akash AI

### 3. Ejecutar el bot
```bash
telegram bot.bat
```

## 🔑 Obtener Credenciales

### Token del Bot de Telegram
1. Ve a Telegram y busca @BotFather
2. Envía `/newbot` (si no tienes bot) o `/mybots` (si ya tienes uno)
3. Copia el token que te da

### API Key de Akash AI
1. Ve a [https://akash.ai](https://akash.ai)
2. Crea una cuenta o inicia sesión
3. Ve a la sección de API Keys
4. Genera una nueva API key

## 📋 Comandos del Bot

- `/start` - Iniciar el bot
- `/help` - Mostrar ayuda
- `/ai [mensaje]` - Chat con Akash AI
- `/status` - Estado del bot
- `/version` - Versión del bot

## 🛠️ Archivos del Proyecto

- `simple-bot.py` - Bot principal con Akash AI
- `test-bot.py` - Test de conectividad
- `config.py` - Configuración del bot
- `requirements.txt` - Dependencias de Python
- `telegram bot.bat` - Script de inicio
- `setup.bat` - Script de configuración

## 🔧 Solución de Problemas

### Error: "Token no configurado"
- Verifica que el archivo `.env` existe
- Asegúrate de que `BOT_TOKEN` tenga tu token real

### Error: "Akash AI no configurado"
- Verifica que `AKASH_API_KEY` esté configurado en `.env`
- Asegúrate de que tu API key sea válida

### Error de conexión
- Verifica tu conexión a internet
- Asegúrate de que el token del bot sea válido

## 🌊 ¡Que la aventura comience!

