#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test de conectividad del bot de Telegram
Verifica que el token sea válido y la conexión funcione
"""

import requests
import sys
from config_direct import BOT_TOKEN

def test_bot_connection():
    """Testea la conexión del bot con Telegram"""
    print("🔍 Probando conexión del bot...")
    
    if BOT_TOKEN == 'TU_TOKEN_AQUI':
        print("❌ Error: Token no configurado")
        print("💡 Edita config_direct.py y agrega tu token real")
        return False
    
    # URL de la API de Telegram
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getMe"
    
    try:
        print("📡 Conectando a Telegram...")
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get('ok'):
                bot_info = data['result']
                print("✅ Conexión exitosa!")
                print(f"🤖 Nombre del bot: {bot_info.get('first_name', 'N/A')}")
                print(f"👤 Username: @{bot_info.get('username', 'N/A')}")
                print(f"🆔 ID del bot: {bot_info.get('id', 'N/A')}")
                return True
            else:
                print(f"❌ Error en la respuesta: {data.get('description', 'Error desconocido')}")
                return False
        else:
            print(f"❌ Error HTTP: {response.status_code}")
            print(f"Respuesta: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def test_webhook_info():
    """Testea información del webhook (si está configurado)"""
    print("\n🔗 Verificando webhook...")
    
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getWebhookInfo"
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('ok'):
                webhook_info = data['result']
                if webhook_info.get('url'):
                    print(f"✅ Webhook configurado: {webhook_info['url']}")
                else:
                    print("ℹ️ No hay webhook configurado (usando polling)")
                return True
    except Exception as e:
        print(f"⚠️ No se pudo verificar webhook: {e}")
    
    return True

if __name__ == "__main__":
    print("🏴‍☠️ Test de Conectividad - Red Hair Pirates Bot 🏴‍☠️")
    print("=" * 50)
    
    # Test de conexión básica
    if test_bot_connection():
        # Test de webhook
        test_webhook_info()
        print("\n🎉 ¡Todo listo! El bot está funcionando correctamente.")
        sys.exit(0)
    else:
        print("\n💥 El bot no pudo conectarse. Verifica el token y la conexión.")
        sys.exit(1)

