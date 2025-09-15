# Configuración del Bot de Telegram
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

# Token del bot (reemplaza con tu token real)
BOT_TOKEN = os.getenv('BOT_TOKEN', '8303123521:AAFS_ZOijSCHpoWRwVXyRy4w1n5MvWt-oH8')

# Configuración de Akash AI (si la usas)
AKASH_API_KEY = os.getenv('AKASH_API_KEY', 'sk-aHpm4U5Tw_EIpsHQyvOFnA')
AKASH_BASE_URL = os.getenv('AKASH_BASE_URL', 'https://api.akash.ai')

# Configuración del bot
BOT_NAME = "Red Hair Pirates Bot"
BOT_VERSION = "1.0.0"

# Configuración de mensajes
WELCOME_MESSAGE = """
🏴‍☠️ ¡Bienvenido al Red Hair Pirates Bot! 🏴‍☠️

Comandos disponibles:
/start - Iniciar el bot
/help - Mostrar ayuda
/ai - Chat con IA
/status - Estado del bot

¡Que la aventura comience! 🌊
"""

HELP_MESSAGE = """
🏴‍☠️ Comandos del Red Hair Pirates Bot 🏴‍☠️

/start - Iniciar el bot
/help - Mostrar esta ayuda
/ai [mensaje] - Chat con IA
/status - Ver estado del bot
/version - Versión del bot

Para usar la IA, escribe: /ai tu mensaje aquí
"""
