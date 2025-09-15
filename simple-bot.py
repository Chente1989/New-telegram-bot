#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bot de Telegram con integración de Akash AI
Red Hair Pirates Bot
"""

import logging
import requests
import json
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from config import (
    BOT_TOKEN, AKASH_API_KEY, AKASH_BASE_URL, 
    BOT_NAME, BOT_VERSION, WELCOME_MESSAGE, HELP_MESSAGE
)

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class AkashAI:
    """Clase para manejar la integración con Akash AI"""
    
    def __init__(self, api_key, base_url):
        self.api_key = api_key
        self.base_url = base_url
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
    
    def is_configured(self):
        """Verifica si Akash AI está configurado"""
        return bool(self.api_key and self.api_key != '')
    
    def chat(self, message, user_id=None):
        """Envía mensaje a Akash AI y obtiene respuesta"""
        if not self.is_configured():
            return "❌ Akash AI no está configurado. Contacta al administrador."
        
        try:
            payload = {
                "messages": [
                    {
                        "role": "user",
                        "content": message
                    }
                ],
                "model": "akash-1",  # Ajusta según el modelo disponible
                "max_tokens": 1000,
                "temperature": 0.7
            }
            
            response = requests.post(
                f"{self.base_url}/v1/chat/completions",
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                return data['choices'][0]['message']['content']
            else:
                logger.error(f"Error Akash AI: {response.status_code} - {response.text}")
                return f"❌ Error en Akash AI: {response.status_code}"
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Error de conexión con Akash AI: {e}")
            return "❌ Error de conexión con Akash AI"
        except Exception as e:
            logger.error(f"Error inesperado con Akash AI: {e}")
            return "❌ Error inesperado con Akash AI"

# Instanciar Akash AI
akash_ai = AkashAI(AKASH_API_KEY, AKASH_BASE_URL)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /start"""
    await update.message.reply_text(WELCOME_MESSAGE)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /help"""
    await update.message.reply_text(HELP_MESSAGE)

async def version(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /version"""
    version_text = f"""
🏴‍☠️ {BOT_NAME} v{BOT_VERSION} 🏴‍☠️

Estado de servicios:
🤖 Bot: ✅ Activo
🧠 Akash AI: {'✅ Configurado' if akash_ai.is_configured() else '❌ No configurado'}

¡Que la aventura continúe! 🌊
"""
    await update.message.reply_text(version_text)

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /status"""
    status_text = f"""
🏴‍☠️ Estado del Bot 🏴‍☠️

✅ Bot funcionando correctamente
🧠 Akash AI: {'✅ Disponible' if akash_ai.is_configured() else '❌ No disponible'}
👤 Usuario: {update.effective_user.first_name}
🆔 ID: {update.effective_user.id}
"""
    await update.message.reply_text(status_text)

async def ai_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando /ai para chat con IA"""
    if not context.args:
        await update.message.reply_text(
            "💬 Para usar la IA, escribe: /ai tu mensaje aquí\n"
            "Ejemplo: /ai ¿Cuál es la capital de Francia?"
        )
        return
    
    message = ' '.join(context.args)
    user = update.effective_user
    
    # Mensaje de "escribiendo..."
    typing_message = await update.message.reply_text("🤔 Pensando...")
    
    try:
        # Obtener respuesta de Akash AI
        response = akash_ai.chat(message, user.id)
        
        # Editar el mensaje con la respuesta
        await context.bot.edit_message_text(
            chat_id=update.effective_chat.id,
            message_id=typing_message.message_id,
            text=f"🧠 **Respuesta de Akash AI:**\n\n{response}"
        )
        
    except Exception as e:
        logger.error(f"Error en chat AI: {e}")
        await context.bot.edit_message_text(
            chat_id=update.effective_chat.id,
            message_id=typing_message.message_id,
            text="❌ Error al procesar tu mensaje. Intenta de nuevo."
        )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja mensajes que no son comandos"""
    message = update.message.text
    
    # Si el mensaje no es un comando, responder con ayuda
    if not message.startswith('/'):
        await update.message.reply_text(
            "💡 Escribe /help para ver los comandos disponibles\n"
            "O usa /ai seguido de tu mensaje para chat con IA"
        )

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja errores del bot"""
    logger.error(f"Error en el bot: {context.error}")
    
    if update and update.effective_message:
        await update.effective_message.reply_text(
            "❌ Ocurrió un error. Intenta de nuevo más tarde."
        )

def main():
    """Función principal del bot"""
    print(f"🏴‍☠️ Iniciando {BOT_NAME} v{BOT_VERSION} 🏴‍☠️")
    
    if BOT_TOKEN == 'TU_TOKEN_AQUI':
        print("❌ Error: Token no configurado en config.py")
        return
    
    # Crear aplicación
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Agregar handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("version", version))
    application.add_handler(CommandHandler("status", status))
    application.add_handler(CommandHandler("ai", ai_chat))
    
    # Handler para mensajes normales
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Handler de errores
    application.add_error_handler(error_handler)
    
    print("✅ Bot iniciado correctamente")
    print("💡 Presiona Ctrl+C para detener")
    
    # Iniciar el bot
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()

