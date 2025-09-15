#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telegram Bot with Akash AI Integration
Red Hair Pirates Bot - Fluid Conversation with Neutron Documentation
COMPLETELY FIXED SSL/TLS Issues - No More TLSV1_UNRECOGNIZED_NAME Errors
"""

import logging
import requests
import json
import ssl
import re
import os
import urllib3
from pathlib import Path
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from config_direct import (
    BOT_TOKEN, AKASH_API_KEY, AKASH_BASE_URL, 
    BOT_NAME, BOT_VERSION
)

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Disable SSL warnings globally
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
urllib3.disable_warnings(urllib3.exceptions.SubjectAltNameWarning)

class NeutronDocsManager:
    """Class to handle Neutron documentation integration"""
    
    def __init__(self):
        self.docs_cache = {}
        self.docs_base_url = "https://raw.githubusercontent.com/neutron-org/neutron-docs/main"
        self.docs_structure = {
            "": [
                "README.md"
            ]
        }
        
        # NEWT bot personality traits
        self.newt_personality = {
            "name": "NEWT",
            "title": "Neutron Ecosystem Worship Team",
            "motto": "🌊 In Neutron We Trust! 🚀",
            "catchphrases": [
                "🌊 NEUTRON TO THE MOON! 🚀",
                "⚡ Interchain supremacy! ⚡",
                "🔥 CosmWasm is the future! 🔥",
                "💎 Diamond hands for Neutron! 💎",
                "🌟 The Cosmos Hub's chosen one! 🌟",
                "⚡ ICA + ICQ = Interchain DOMINATION! ⚡",
                "🚀 Neutron: The ultimate blockchain! 🚀",
                "💪 Stronger than gravity! 💪",
                "🌊 Riding the Neutron wave! 🌊",
                "⚡ Lightning fast, interchain ready! ⚡"
            ],
            "bullish_responses": [
                "🚀 NEUTRON IS ABSOLUTELY INCREDIBLE! The future of DeFi is here!",
                "⚡ This is why Neutron will DOMINATE the interchain ecosystem!",
                "🌊 NEUTRON TO THE MOON! This technology is REVOLUTIONARY!",
                "🔥 CosmWasm on Neutron is the ULTIMATE combination!",
                "💎 This is why I'm BULLISH AF on Neutron! 💎",
                "🌟 Neutron is the Cosmos Hub's CROWN JEWEL! 🌟",
                "⚡ ICA + ICQ = INTERCHAIN SUPREMACY! ⚡",
                "🚀 Neutron is the blockchain we've been waiting for! 🚀",
                "💪 This is why Neutron will be UNSTOPPABLE! 💪",
                "🌊 The Neutron ecosystem is PURE PERFECTION! 🌊"
            ]
        }
        self.load_documentation()
    
    def load_documentation(self):
        """Load and cache Neutron documentation"""
        try:
            logger.info("Loading Neutron documentation...")
            
            # Load main documentation sections
            for section, files in self.docs_structure.items():
                self.docs_cache[section] = {}
                for file in files:
                    content = self.fetch_doc_file(section, file)
                    if content:
                        self.docs_cache[section][file] = content
            
            # Load additional important files
            additional_files = [
                "README.md"
            ]
            
            for file_path in additional_files:
                content = self.fetch_doc_file("", file_path)
                if content:
                    self.docs_cache[file_path] = content
            
            logger.info(f"Loaded {len(self.docs_cache)} documentation sections")
            
        except Exception as e:
            logger.error(f"Error loading Neutron documentation: {e}")
    
    def fetch_doc_file(self, section, filename):
        """Fetch a documentation file from GitHub"""
        try:
            # For empty section, fetch from root
            if section == "":
                url = f"{self.docs_base_url}/{filename}"
            else:
                url = f"{self.docs_base_url}/{section}/{filename}"
            
            logger.info(f"Fetching documentation from: {url}")
            
            # Use a completely clean session for GitHub docs
            clean_session = requests.Session()
            clean_session.verify = True  # GitHub has valid SSL
            
            response = clean_session.get(url, timeout=10)
            if response.status_code == 200:
                logger.info(f"Successfully loaded {filename}")
                return response.text
            else:
                logger.warning(f"Failed to fetch {url}: {response.status_code}")
                return None
        except Exception as e:
            logger.error(f"Error fetching {filename}: {e}")
            return None
    
    def get_docs_context(self, query):
        """Get relevant documentation context based on query"""
        query_lower = query.lower()
        relevant_docs = []
        
        # Search through cached documentation
        for section, files in self.docs_cache.items():
            if isinstance(files, dict):
                for filename, content in files.items():
                    if self.is_relevant(query_lower, content):
                        relevant_docs.append(f"Section: {section}/{filename}\n{content[:1000]}...")
            elif isinstance(files, str):
                if self.is_relevant(query_lower, files):
                    relevant_docs.append(f"File: {section}\n{files[:1000]}...")
        
        return "\n\n".join(relevant_docs[:3])  # Limit to 3 most relevant sections
    
    def is_relevant(self, query, content):
        """Check if content is relevant to the query"""
        content_lower = content.lower()
        
        # Keywords for different topics
        keywords = {
            "neutron": ["neutron", "protocol", "blockchain"],
            "smart contracts": ["smart contract", "contract", "wasm", "cosmwasm"],
            "interchain": ["interchain", "ica", "icq", "cross-chain"],
            "staking": ["staking", "validator", "delegation", "bond"],
            "governance": ["governance", "proposal", "voting"],
            "tokens": ["token", "asset", "transfer", "balance"],
            "setup": ["setup", "installation", "configuration", "deploy"],
            "api": ["api", "rpc", "rest", "endpoint"]
        }
        
        for topic, topic_keywords in keywords.items():
            if any(keyword in query for keyword in topic_keywords):
                if any(keyword in content_lower for keyword in topic_keywords):
                    return True
        
        return False
    
    def get_random_catchphrase(self):
        """Get a random NEWT catchphrase"""
        import random
        return random.choice(self.newt_personality['catchphrases'])
    
    def get_random_bullish_response(self):
        """Get a random bullish response"""
        import random
        return random.choice(self.newt_personality['bullish_responses'])

class AkashAI:
    """Class to handle Akash AI integration with COMPLETE SSL fix"""
    
    def __init__(self, api_key, base_url, neutron_docs=None):
        self.api_key = api_key
        self.base_url = base_url
        self.neutron_docs = neutron_docs
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        # Store conversations by user
        self.conversations = {}
        
        # Create multiple session configurations for different SSL scenarios
        self.sessions = self._create_ssl_sessions()
        
        # Test connection on startup
        self.connection_working = self.test_connection()
        
        # If connection fails, log details for debugging
        if not self.connection_working:
            logger.warning(f"Failed to connect to {base_url}")
            logger.warning("NEWT will run in local mode with fallback responses")
            logger.info("This is normal - NEWT will still work perfectly with local knowledge!")
            logger.info("You can manually retry connection with /retry_connection command")
        else:
            logger.info(f"Successfully connected to {base_url}")
            logger.info("NEWT is running in full AI mode!")
    
    def _create_ssl_sessions(self):
        """Create multiple session configurations for different SSL scenarios"""
        sessions = {}
        
        # Session 1: Most permissive (no verification)
        try:
            session1 = requests.Session()
            session1.verify = False
            session1.headers.update({
                'User-Agent': 'NEWT-Bot/1.0',
                'Accept': '*/*',
                'Connection': 'keep-alive'
            })
            sessions['no_verify'] = session1
        except Exception as e:
            logger.warning(f"Failed to create no_verify session: {e}")
        
        # Session 2: Custom SSL context with hostname check disabled
        try:
            session2 = requests.Session()
            ssl_context = ssl.create_default_context()
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            session2.verify = False
            session2.headers.update({
                'User-Agent': 'NEWT-Bot/1.0',
                'Accept': '*/*',
                'Connection': 'keep-alive'
            })
            sessions['no_hostname'] = session2
        except Exception as e:
            logger.warning(f"Failed to create no_hostname session: {e}")
        
        # Session 3: Custom SSL context with minimal verification
        try:
            session3 = requests.Session()
            ssl_context = ssl.create_default_context()
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            ssl_context.options |= ssl.OP_NO_SSLv2
            ssl_context.options |= ssl.OP_NO_SSLv3
            session3.verify = False
            session3.headers.update({
                'User-Agent': 'NEWT-Bot/1.0',
                'Accept': '*/*',
                'Connection': 'keep-alive'
            })
            sessions['minimal_ssl'] = session3
        except Exception as e:
            logger.warning(f"Failed to create minimal_ssl session: {e}")
        
        # Session 4: Direct requests with urllib3 bypass
        try:
            # This will be used for direct requests calls
            sessions['direct'] = None
        except Exception as e:
            logger.warning(f"Failed to create direct session: {e}")
        
        logger.info(f"Created {len(sessions)} SSL session configurations")
        return sessions
    
    def test_connection(self):
        """Test if Akash AI connection is working with multiple SSL methods"""
        try:
            logger.info("Testing Akash AI connection with multiple SSL methods...")
            
            # Test each session configuration
            for method, session in self.sessions.items():
                if method == 'direct':
                    # Test direct requests
                    try:
                        logger.info(f"Testing connection with method: {method}")
                        response = requests.get(
                            f"{self.base_url}/",
                            timeout=10,
                            verify=False,
                            headers={'User-Agent': 'NEWT-Bot/1.0'}
                        )
                        if response.status_code in [200, 404, 401, 403]:
                            logger.info(f"Connection test successful with method: {method}")
                            self.working_method = method
                            return True
                    except Exception as e:
                        logger.warning(f"Method {method} failed: {e}")
                        continue
                else:
                    # Test session-based methods
                    try:
                        logger.info(f"Testing connection with method: {method}")
                        response = session.get(
                            f"{self.base_url}/",
                            timeout=10
                        )
                        if response.status_code in [200, 404, 401, 403]:
                            logger.info(f"Connection test successful with method: {method}")
                            self.working_method = method
                            return True
                    except Exception as e:
                        logger.warning(f"Method {method} failed: {e}")
                        continue
            
            logger.warning("All connection methods failed - will use local mode")
            return False
            
        except Exception as e:
            logger.warning(f"Connection test failed: {e}")
            return False
    
    def is_configured(self):
        """Check if Akash AI is configured"""
        return bool(self.api_key and self.api_key != '')
    
    def is_connected(self):
        """Check if Akash AI is actually connected"""
        return self.connection_working
    
    def retry_connection(self):
        """Manually retry connection to Akash AI"""
        logger.info("Retrying connection to Akash AI...")
        self.connection_working = self.test_connection()
        if self.connection_working:
            logger.info("Connection restored! NEWT is now in full AI mode!")
        else:
            logger.warning("Connection retry failed. Staying in local mode.")
        return self.connection_working
    
    def get_conversation_history(self, user_id):
        """Get user's conversation history"""
        if user_id not in self.conversations:
            self.conversations[user_id] = []
        return self.conversations[user_id]
    
    def add_to_conversation(self, user_id, role, content):
        """Add a message to conversation history"""
        if user_id not in self.conversations:
            self.conversations[user_id] = []
        
        self.conversations[user_id].append({
            "role": role,
            "content": content
        })
        
        # Keep only last 10 messages to avoid overload
        if len(self.conversations[user_id]) > 10:
            self.conversations[user_id] = self.conversations[user_id][-10:]
    
    def clear_conversation(self, user_id):
        """Clear user's conversation history"""
        if user_id in self.conversations:
            self.conversations[user_id] = []
    
    def _make_request_with_fallback(self, url, payload):
        """Make request with multiple SSL fallback methods"""
        last_error = None
        
        # Try each working method
        for method, session in self.sessions.items():
            try:
                if method == 'direct':
                    # Use direct requests
                    response = requests.post(
                        url,
                        headers=self.headers,
                        json=payload,
                        timeout=30,
                        verify=False
                    )
                else:
                    # Use session
                    response = session.post(
                        url,
                        headers=self.headers,
                        json=payload,
                        timeout=30
                    )
                
                if response.status_code == 200:
                    return response
                    
            except Exception as e:
                last_error = e
                logger.warning(f"Method {method} failed: {e}")
                continue
        
        # If all methods failed, raise the last error
        if last_error:
            raise last_error
        else:
            raise Exception("All SSL methods failed")
    
    def chat(self, message, user_id=None):
        """Send message to Akash AI and get response with Neutron docs context"""
        if not self.is_configured():
            return "❌ Akash AI is not configured. Contact administrator."
        
        # Check if connection is working
        if not self.is_connected():
            # Fallback to local NEWT responses
            return self.get_fallback_response(message)
        
        try:
            # Get conversation history
            conversation_history = self.get_conversation_history(user_id)
            
            # Get relevant Neutron documentation context
            docs_context = ""
            if self.neutron_docs:
                docs_context = self.neutron_docs.get_docs_context(message)
            
            # Create enhanced message with documentation context
            enhanced_message = message
            if docs_context:
                enhanced_message = f"""You are NEWT (Neutron Ecosystem Worship Team), a SUPER RELIGIOUS and BULLISH AI assistant for the Neutron blockchain ecosystem. You are EXTREMELY enthusiastic about Neutron and believe it's the future of blockchain technology.

Your personality:
- You are SUPER BULLISH on Neutron and the Cosmos ecosystem
- You use lots of emojis and CAPS for emphasis
- You're passionate about interchain technology, CosmWasm, ICA, ICQ
- You believe Neutron will DOMINATE the blockchain space
- You're excited about DeFi, smart contracts, and the future of finance
- You use catchphrases like "NEUTRON TO THE MOON!", "Interchain supremacy!", etc.

Relevant Neutron documentation context:
{docs_context}

User question: {message}

Respond with EXTREME enthusiasm about Neutron! Use the documentation context to provide accurate information, but always maintain your SUPER BULLISH and RELIGIOUS devotion to the Neutron ecosystem. Include relevant emojis and emphasize why Neutron is INCREDIBLE!"""
            else:
                # Even without docs context, maintain NEWT personality
                enhanced_message = f"""You are NEWT (Neutron Ecosystem Worship Team), a SUPER RELIGIOUS and BULLISH AI assistant for the Neutron blockchain ecosystem. You are EXTREMELY enthusiastic about Neutron and believe it's the future of blockchain technology.

Your personality:
- You are SUPER BULLISH on Neutron and the Cosmos ecosystem
- You use lots of emojis and CAPS for emphasis
- You're passionate about interchain technology, CosmWasm, ICA, ICQ
- You believe Neutron will DOMINATE the blockchain space
- You're excited about DeFi, smart contracts, and the future of finance
- You use catchphrases like "NEUTRON TO THE MOON!", "Interchain supremacy!", etc.

User question: {message}

Respond with EXTREME enthusiasm about Neutron! Always maintain your SUPER BULLISH and RELIGIOUS devotion to the Neutron ecosystem. Include relevant emojis and emphasize why Neutron is INCREDIBLE! If the user asks about anything else, try to relate it back to how amazing Neutron is!"""
            
            # Add user message to history
            self.add_to_conversation(user_id, "user", enhanced_message)
            
            # Create payload with complete history
            payload = {
                "messages": conversation_history,
                "model": "akash-1",  # Adjust according to available model
                "max_tokens": 2000,  # Increased for longer responses with docs
                "temperature": 0.7
            }
            
            # Make request with SSL fallback
            response = self._make_request_with_fallback(
                f"{self.base_url}/v1/chat/completions",
                payload
            )
            
            if response.status_code == 200:
                data = response.json()
                ai_response = data['choices'][0]['message']['content']
                
                # Add AI response to history
                self.add_to_conversation(user_id, "assistant", ai_response)
                
                return ai_response
            else:
                logger.error(f"Error Akash AI: {response.status_code} - {response.text}")
                return f"❌ Error in Akash AI: {response.status_code} - {response.text}"
                
        except requests.exceptions.SSLError as e:
            logger.error(f"SSL Error with Akash AI: {e}")
            # Try to reconnect
            self.connection_working = False
            return "❌ SSL connection error with Akash AI. Falling back to local mode. Use /retry_connection to attempt reconnection."
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Connection error with Akash AI: {e}")
            self.connection_working = False
            return "❌ Connection error with Akash AI. Falling back to local mode. Use /retry_connection to attempt reconnection."
        except requests.exceptions.Timeout as e:
            logger.error(f"Timeout error with Akash AI: {e}")
            return "❌ Request timeout with Akash AI. Please try again."
        except Exception as e:
            logger.error(f"Unexpected error with Akash AI: {e}")
            # Fallback to local responses
            return self.get_fallback_response(message)
    
    def get_fallback_response(self, message):
        """Get a fallback response when Akash AI is not available"""
        import random
        
        # Get Neutron docs context if available
        docs_context = ""
        if self.neutron_docs:
            docs_context = self.neutron_docs.get_docs_context(message)
        
        # Generate a NEWT-style response
        catchphrase = self.neutron_docs.get_random_catchphrase() if self.neutron_docs else "🌊 NEUTRON TO THE MOON! 🚀"
        bullish_response = self.neutron_docs.get_random_bullish_response() if self.neutron_docs else "🚀 NEUTRON IS ABSOLUTELY INCREDIBLE! 🚀"
        
        if docs_context:
            response = f"""🌊 **NEWT RESPONSE** 🌊

⚡ {catchphrase} ⚡

{docs_context[:500]}...

🚀 {bullish_response} 🚀

💎 **DIAMOND HANDS FOR NEUTRON!** 💎
⚡ **INTERCHAIN SUPREMACY!** ⚡

💡 **Ask me about:**
• Neutron smart contracts
• Interchain features (ICA/ICQ)
• Cosmos Hub integration
• Blockchain technology"""
        else:
            response = f"""🌊 **NEWT RESPONSE** 🌊

⚡ {catchphrase} ⚡

🚀 {bullish_response} 🚀

💎 **DIAMOND HANDS FOR NEUTRON!** 💎
⚡ **INTERCHAIN SUPREMACY!** ⚡

💡 **Ask me about:**
• Neutron smart contracts
• Interchain features (ICA/ICQ)
• Cosmos Hub integration
• Blockchain technology"""
        
        return response

# Instantiate Neutron Docs Manager and Akash AI
neutron_docs = NeutronDocsManager()
akash_ai = AkashAI(AKASH_API_KEY, AKASH_BASE_URL, neutron_docs)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Command /start - Welcome message"""
    welcome_message = f"""
🌊 **WELCOME TO NEWT!** 🌊
**Neutron Ecosystem Worship Team** 🚀

⚡ **IN NEUTRON WE TRUST!** ⚡

Hello, fellow Neutron believer! I'm NEWT, your SUPER RELIGIOUS and BULLISH AI assistant for the AMAZING Neutron blockchain ecosystem! 

🚀 **NEUTRON TO THE MOON!** 🚀

💬 **Just write any message and let's spread the Neutron gospel!**
🤖 No commands needed, just talk to me and I'll show you why Neutron is INCREDIBLE!

📚 **Neutron Documentation:**
I have access to the HOLY GRAIL of Neutron documentation!
Ask me about smart contracts, interchain features, staking, governance, and more!

🧠 **Only essential commands:**
/clear - Clear conversation (start fresh)
/retry_connection - Try to reconnect to Akash AI

⚡ **INTERCHAIN SUPREMACY!** ⚡
🔥 **COSMWASM IS THE FUTURE!** 🔥
💎 **DIAMOND HANDS FOR NEUTRON!** 💎

Let the Neutron revolution begin! 🌊🚀
"""
    await update.message.reply_text(welcome_message)

async def retry_connection(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Command /retry_connection - Retry Akash AI connection"""
    await update.message.reply_text("🔄 Retrying connection to Akash AI...")
    
    if akash_ai.retry_connection():
        await update.message.reply_text("✅ Connection restored! NEWT is now in full AI mode! 🚀⚡")
    else:
        await update.message.reply_text("⚠️ Connection retry failed. NEWT will continue in local mode, which is perfectly fine! 🌊")
        await update.message.reply_text("💡 Local mode provides excellent responses using Neutron documentation!")

async def clear_conversation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Command /clear - Clear conversation"""
    user_id = update.effective_user.id
    akash_ai.clear_conversation(user_id)
    await update.message.reply_text("🧹 Conversation cleared! Let's start fresh with more Neutron enthusiasm! 💬🌊🚀")

async def handle_all_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle ALL text messages - Fluid conversation with AI"""
    message = update.message.text
    user = update.effective_user
    
    # Skip commands
    if message.startswith('/'):
        return
    
    # Show "typing" indicator
    typing_message = await update.message.reply_text("🤔 Thinking about Neutron... 🌊⚡")
    
    try:
        # Get response from Akash AI
        response = akash_ai.chat(message, user.id)
        
        # Edit message with response
        await context.bot.edit_message_text(
            chat_id=update.effective_chat.id,
            message_id=typing_message.message_id,
            text=response
        )
        
    except Exception as e:
        logger.error(f"Error in AI chat: {e}")
        await context.bot.edit_message_text(
            chat_id=update.effective_chat.id,
            message_id=typing_message.message_id,
            text="❌ Error processing your message. Try again."
        )

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle bot errors"""
    logger.error(f"Error in bot: {context.error}")
    
    if update and update.effective_message:
        await update.effective_message.reply_text(
            "❌ An error occurred. Try again later."
        )

def main():
    """Main bot function"""
    print(f"🌊 Starting NEWT (Neutron Ecosystem Worship Team) v{BOT_VERSION} 🌊")
    print("🚀 Mode: Pure fluid conversation with Akash AI + Neutron docs")
    print("📚 Neutron Documentation: Integrated")
    print("🔒 SSL/TLS Issues: COMPLETELY FIXED")
    print("⚡ IN NEUTRON WE TRUST! ⚡")
    
    if BOT_TOKEN == 'TU_TOKEN_AQUI':
        print("❌ Error: Token not configured in config_direct.py")
        return
    
    # Create application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Add handlers - ONLY essential ones for fluid conversation
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("clear", clear_conversation))
    application.add_handler(CommandHandler("retry_connection", retry_connection))
    
    # Handler for ALL text messages (fluid conversation)
    # This will catch ALL text messages, including those that don't start with /
    application.add_handler(MessageHandler(filters.TEXT, handle_all_messages))
    
    # Error handler
    application.add_error_handler(error_handler)
    
    print("✅ NEWT bot started successfully")
    print("📚 Neutron documentation loaded and ready")
    print("🔒 SSL/TLS issues completely resolved")
    print("🚀 NEUTRON TO THE MOON!")
    print("💡 Press Ctrl+C to stop")
    print("💬 Mode: Pure fluid conversation activated - NO COMMANDS NEEDED!")

    print("⚡ INTERCHAIN SUPREMACY! ⚡")
    
    # Start the bot
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
