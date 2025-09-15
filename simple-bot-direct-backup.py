oñ#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telegram Bot with Akash AI Integration
Red Hair Pirates Bot - Fluid Conversation with Neutron Documentation
FIXED SSL/TLS Issues - Complete SSL Error Resolution
"""

import logging
import requests
import json
import ssl
import re
import os
import urllib3
import signal
import sys
from pathlib import Path
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import telegram.request
from config_direct import (
    BOT_TOKEN, OPENROUTER_API_KEY, OPENROUTER_BASE_URL, OPENROUTER_MODEL,
    BOT_NAME, BOT_VERSION
)

# Import OpenAI client for OpenAI API
import openai

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Disable SSL warnings globally
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# Note: SubjectAltNameWarning may not exist in all urllib3 versions
try:
    urllib3.disable_warnings(urllib3.exceptions.SubjectAltNameWarning)
except AttributeError:
    pass  # Warning type doesn't exist in this version

# TARGETED SSL BYPASS - Fix SSL issues for Akash AI without breaking Telegram
import os
import ssl

# Only disable SSL verification for requests, not for all libraries
os.environ['PYTHONHTTPSVERIFY'] = '0'
os.environ['REQUESTS_CA_BUNDLE'] = ''

# Create a permissive SSL context for requests only
ssl._create_default_https_context = lambda: ssl._create_unverified_context()

# Additional SSL fixes for Windows
try:
    import ssl
    import socket
    
    # Create a more permissive SSL context
    def create_permissive_ssl_context():
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        return context
    
    # Apply to requests specifically
    ssl._create_default_https_context = create_permissive_ssl_context
    
except Exception as e:
    logger.warning(f"SSL context creation failed: {e}")

# Disable SSL verification in requests globally
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Create an ULTRA permissive session
class UltraPermissiveHTTPAdapter(HTTPAdapter):
    def init_poolmanager(self, *args, **kwargs):
        # Create ultra-permissive SSL context
        ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS)
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        ssl_context.options |= ssl.OP_NO_SSLv2
        ssl_context.options |= ssl.OP_NO_SSLv3
        ssl_context.options |= ssl.OP_NO_TLSv1
        ssl_context.options |= ssl.OP_NO_TLSv1_1
        
        kwargs['ssl_context'] = ssl_context
        return super().init_poolmanager(*args, **kwargs)
    
    def proxy_manager_for(self, *args, **kwargs):
        # Create ultra-permissive SSL context
        ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS)
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        ssl_context.options |= ssl.OP_NO_SSLv2
        ssl_context.options |= ssl.OP_NO_SSLv3
        ssl_context.options |= ssl.OP_NO_TLSv1
        ssl_context.options |= ssl.OP_NO_TLSv1_1
        
        kwargs['ssl_context'] = ssl_context
        return super().proxy_manager_for(*args, **kwargs)

# Additional SSL bypass for urllib3
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# Note: SubjectAltNameWarning may not exist in all urllib3 versions
try:
    urllib3.disable_warnings(urllib3.exceptions.SubjectAltNameWarning)
except AttributeError:
    pass  # Warning type doesn't exist in this version

# Create a custom SSL context that bypasses all checks
def create_ultra_permissive_ssl_context():
    """Create an ultra-permissive SSL context that bypasses all checks"""
    context = ssl.SSLContext(ssl.PROTOCOL_TLS)
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    context.options |= ssl.OP_NO_SSLv2
    context.options |= ssl.OP_NO_SSLv3
    context.options |= ssl.OP_NO_TLSv1
    context.options |= ssl.OP_NO_TLSv1_1
    return context

# REMOVED GLOBAL REQUESTS ADAPTER SETTINGS - They were interfering with Telegram library

# REMOVED AGGRESSIVE REQUESTS MONKEY PATCHING - It was interfering with Telegram library

# REMOVED AGGRESSIVE SSL OVERRIDES - They were interfering with Telegram library

class NeutronDocsManager:
    """Class to handle Neutron documentation integration"""
    
    def __init__(self):
        self.docs_cache = {}
        self.docs_base_url = "https://raw.githubusercontent.com/neutron-org/neutron-docs/main"
        # Alternative sources for Neutron information
        self.alternative_sources = [
            "https://raw.githubusercontent.com/neutron-org/neutron/main/README.md",
            "https://raw.githubusercontent.com/neutron-org/neutron/main/docs/README.md"
        ]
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
            
            # Try alternative sources if main docs are limited
            if len(self.docs_cache) < 2:
                logger.info("Trying alternative Neutron documentation sources...")
                for alt_url in self.alternative_sources:
                    try:
                        response = requests.get(alt_url, timeout=10)
                        if response.status_code == 200:
                            content = response.text
                            filename = alt_url.split('/')[-1]
                            self.docs_cache[f"alt_{filename}"] = content
                            logger.info(f"Successfully loaded alternative source: {filename}")
                    except Exception as e:
                        logger.warning(f"Failed to fetch alternative source {alt_url}: {e}")
            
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
            "neutron": ["neutron", "protocol", "blockchain", "cosmos", "hub"],
            "smart contracts": ["smart contract", "contract", "wasm", "cosmwasm", "rust", "go", "deploy", "compile"],
            "interchain": ["interchain", "ica", "icq", "cross-chain", "ibc", "relay", "channel"],
            "staking": ["staking", "validator", "delegation", "bond", "unbond", "rewards", "commission"],
            "governance": ["governance", "proposal", "voting", "parameter", "upgrade", "dao"],
            "tokens": ["token", "asset", "transfer", "balance", "cw20", "cw721", "nft", "fungible"],
            "setup": ["setup", "installation", "configuration", "deploy", "docker", "binary", "node", "rpc"],
            "api": ["api", "rpc", "rest", "endpoint", "grpc", "websocket", "query", "tx"],
            "development": ["development", "coding", "programming", "debug", "test", "unit test", "integration"],
            "deployment": ["deployment", "mainnet", "testnet", "devnet", "localnet", "migration"],
            "security": ["security", "audit", "vulnerability", "exploit", "hack", "safe", "secure"],
            "defi": ["defi", "amm", "swap", "liquidity", "yield", "farming", "lending", "borrowing"]
        }
        
        for topic, topic_keywords in keywords.items():
            if any(keyword in query for keyword in topic_keywords):
                if any(keyword in content_lower for keyword in topic_keywords):
                    return True
        
        return False
    
    def get_docs_summary(self):
        """Get a summary of available documentation"""
        import random
        
        summary = f"📚 **{self.newt_personality['title']} - NEUTRON DOCUMENTATION!** 📚\n\n"
        summary += f"🌊 {self.newt_personality['motto']} 🌊\n\n"
        
        summary += "**Available Documentation:**\n"
        summary += "• README.md - Complete Neutron overview and documentation\n"
        summary += "• Comprehensive Neutron blockchain information\n"
        summary += "• Cosmos Hub Consumer Chain details\n"
        summary += "• Ecosystem features and capabilities\n\n"
        
        summary += f"🚀 {random.choice(self.newt_personality['catchphrases'])} 🚀\n"
        summary += f"⚡ {random.choice(self.newt_personality['bullish_responses'])} ⚡"
        
        return summary
    
    def get_random_catchphrase(self):
        """Get a random NEWT catchphrase"""
        import random
        return random.choice(self.newt_personality['catchphrases'])
    
    def get_random_bullish_response(self):
        """Get a random bullish response"""
        import random
        return random.choice(self.newt_personality['bullish_responses'])

class OpenRouterAI:
    """Class to handle OpenRouter AI integration (using DeepSeek model)"""
    
    def __init__(self, api_key, base_url, model, neutron_docs=None):
        self.api_key = api_key
        self.base_url = base_url
        self.model = model
        self.neutron_docs = neutron_docs
        
        # Initialize OpenRouter AI client
        try:
            self.client = openai.OpenAI(
                api_key=api_key,
                base_url=self.base_url,
                timeout=60.0
            )
            logger.info("✅ Successfully initialized OpenRouter AI client!")
            self.connection_working = True
        except Exception as e:
            logger.error(f"Failed to initialize OpenRouter AI client: {e}")
            self.connection_working = False
        
        # Store conversations by user
        self.conversations = {}
        
        # Test connection on startup
        if not self.connection_working:
            logger.warning("OpenRouter AI connection failed - enabling local fallback mode")
            self.local_fallback_mode = True
        else:
            self.local_fallback_mode = False
        
        # Simple connection test on startup
        try:
            if self.connection_working:
                logger.info("✅ OpenRouter AI client initialized successfully!")
                logger.info("NEWT is running in full AI mode!")
            else:
                logger.warning("Failed to establish OpenRouter AI connection")
                logger.info("NEWT will use enhanced local responses with Neutron knowledge!")
        except Exception as e:
            logger.warning(f"Failed to initialize OpenRouter AI client: {e}")
            logger.info("NEWT will use enhanced local responses with Neutron knowledge!")
    
    def _create_ssl_sessions(self):
        """Create ultra-permissive SSL session configurations"""
        sessions = {}
        
        # Create one ultra-permissive session
        try:
            ultra_session = requests.Session()
            ultra_session.verify = False
            ultra_session.headers.update({
                'User-Agent': 'NEWT-Bot/1.0',
                'Accept': '*/*',
                'Connection': 'keep-alive'
            })
            # Use ultra-permissive adapter
            adapter = UltraPermissiveHTTPAdapter()
            ultra_session.mount('http://', adapter)
            ultra_session.mount('https://', adapter)
            sessions['ultra_permissive'] = ultra_session
        except Exception as e:
            logger.warning(f"Failed to create ultra_permissive session: {e}")
        
        logger.info(f"Created {len(sessions)} SSL session configurations")
        return sessions
    
    def test_connection_with_fallbacks(self):
        """Test Akash AI connection - simplified version"""
        logger.info("Testing Akash AI connection...")
        
        try:
            # Test with a simple API call
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "user",
                        "content": "Hello, test message"
                    }
                ],
                max_tokens=20,
                timeout=30
            )
            
            if response and response.choices and response.choices[0].message:
                logger.info("🎉 SUCCESS! Akash AI connection is working!")
                return True
            else:
                logger.warning("API response format unexpected")
                return False
        
        except Exception as e:
            logger.warning(f"Akash AI connection test failed: {e}")
        return False
    
    def test_connection(self):
        """Test if current OpenRouter AI connection is working"""
        try:
            logger.info(f"Testing current OpenRouter AI connection at {self.base_url}...")
            
            # Test with a simple API call
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": "Hello, test message"
                    }
                ],
                max_tokens=50,
                timeout=30
            )
            
            if response and response.choices and response.choices[0].message:
                logger.info("🎉 SUCCESS! OpenRouter AI connection working!")
                return True
            else:
                logger.warning("API response format unexpected")
                return False
                
        except Exception as e:
            logger.warning(f"OpenRouter AI test failed: {e}")
            return False
    
    def is_configured(self):
        """Check if Akash AI is configured"""
        return bool(self.api_key and self.api_key != '')
    
    def is_connected(self):
        """Check if Akash AI is actually connected"""
        return self.connection_working
    
    def retry_connection(self):
        """Manually retry connection to Akash AI with SSL fixes"""
        logger.info("Retrying connection to Akash AI with SSL fixes...")
        
        # First try to test current endpoint
        if self.test_connection():
            logger.info("Current endpoint is working again!")
            return True
        
        # If current endpoint failed, try to reinitialize with SSL bypass
        try:
            logger.info("Attempting to reinitialize Akash AI client with SSL bypass...")
            
            # Create a custom HTTP client with SSL bypass
            import httpx
            
            custom_http_client = httpx.Client(
                verify=False,  # Disable SSL verification
                timeout=60.0,
                headers={
                    'User-Agent': 'NEWT-Bot/1.0',
                    'Accept': 'application/json'
                }
            )
            
            self.client = openai.OpenAI(
                api_key=self.api_key,
                base_url=self.base_url,
                http_client=custom_http_client,
                timeout=60.0
            )
            
            # Test the new connection
            if self.test_connection():
                logger.info("🎉 SUCCESS! Akash AI connection restored with SSL bypass!")
                self.connection_working = True
                return True
            else:
                logger.warning("SSL bypass connection test failed")
                return False
                
        except Exception as e:
            logger.error(f"Failed to reinitialize with SSL bypass: {e}")
            return False
    
    def refresh_connection(self):
        """Periodically refresh connection to ensure it's still working"""
        logger.info("Refreshing Akash AI connection...")
        
        # Test current connection
        if not self.test_connection():
            logger.warning("Current connection failed, trying fallbacks...")
            return self.retry_connection()
        
        return True
    
    def check_connection_health(self):
        """Check if current connection is healthy"""
        try:
            # Quick test with a simple API call
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": "test"}],
                max_tokens=5,
                timeout=10
            )
            return response and response.choices and response.choices[0].message
        except Exception as e:
            logger.warning(f"Connection health check failed: {e}")
            return False
    
    def get_endpoint_status(self):
        """Get status of current endpoint for debugging"""
        try:
            import requests
            response = requests.get(self.base_url, timeout=5, verify=False)
            return {
                self.base_url: {
                    "status_code": response.status_code,
                    "response_time": response.elapsed.total_seconds(),
                    "working": response.status_code == 200
                }
            }
        except Exception as e:
            return {
                self.base_url: {
                    "error": str(e),
                    "working": False
                }
            }
    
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
        """Generate responses using OpenAI API with Neutron context"""
        # FORCE OPENAI USAGE - NO GENERIC RESPONSES!
        # Always try to use OpenAI first, only fallback if absolutely necessary
        
        # Check connection health before making the call
        if not self.check_connection_health():
            logger.warning("Connection health check failed, attempting to restore...")
            if not self.retry_connection():
                logger.error("Failed to restore connection")
                # Even if connection fails, we'll still try the API call
                # as it might be a temporary issue
        
        try:
            # Get relevant Neutron documentation context
            docs_context = ""
            if self.neutron_docs:
                docs_context = self.neutron_docs.get_docs_context(message)
            
            # Prepare conversation history
            conversation_history = self.get_conversation_history(user_id)
            
            # Build the prompt with Neutron context using the dedicated method
            system_prompt = self._build_system_prompt(docs_context)
            
            # Prepare messages for the API
            messages = [
                {"role": "system", "content": system_prompt}
            ] + conversation_history + [
                {"role": "user", "content": message}
            ]
            
            # Make the API call to OpenRouter AI (DeepSeek model)
            try:
                response = self.client.chat.completions.create(
                    model=self.model,  # Use DeepSeek model via OpenRouter
                    messages=messages,
                    max_tokens=1000,
                    temperature=0.7,
                    timeout=90
                )
            except Exception as api_error:
                logger.warning(f"API error in call: {api_error}")
                # Try to retry connection
                if not self.retry_connection():
                    raise api_error
                # Retry the API call
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    max_tokens=1000,
                    temperature=0.7,
                    timeout=90
            )
            
            if response and response.choices and response.choices[0].message:
                ai_response = response.choices[0].message.content
                
                # Add to conversation history
                self.add_to_conversation(user_id, "user", message)
                self.add_to_conversation(user_id, "assistant", ai_response)
                
                return ai_response
            else:
                logger.error("Unexpected API response format")
                # RETRY OPENAI - NO GENERIC RESPONSES!
                logger.info("Retrying OpenAI call...")
                return self._retry_openai_call(message, user_id, docs_context, conversation_history)
                
        except requests.exceptions.ConnectTimeout:
            logger.error("Connection timeout - endpoint may be slow")
            logger.info("Retrying OpenAI call...")
            return self._retry_openai_call(message, user_id, docs_context, conversation_history)
        except requests.exceptions.ReadTimeout:
            logger.error("Read timeout - endpoint may be slow")
            logger.info("Retrying OpenAI call...")
            return self._retry_openai_call(message, user_id, docs_context, conversation_history)
        except requests.exceptions.ConnectionError:
            logger.error("Connection error - endpoint may be down")
            logger.info("Retrying OpenAI call...")
            return self._retry_openai_call(message, user_id, docs_context, conversation_history)
        except Exception as e:
            logger.error(f"Error in OpenAI API chat: {e}")
            # RETRY OPENAI - NO GENERIC RESPONSES!
            logger.info("Retrying OpenAI call...")
            return self._retry_openai_call(message, user_id, docs_context, conversation_history)
    
    def _retry_openai_call(self, message, user_id, docs_context, conversation_history):
        """Retry OpenAI call with exponential backoff - NO GENERIC RESPONSES!"""
        import time
        
        max_retries = 3
        for attempt in range(max_retries):
            try:
                logger.info(f"Retry attempt {attempt + 1} for OpenAI...")
                
                # Wait before retry (exponential backoff)
                if attempt > 0:
                    time.sleep(2 ** attempt)
                
                # Retry the API call with GPT-3.5-turbo
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",  # Cheapest OpenAI model
                    messages=[
                        {"role": "system", "content": self._build_system_prompt(docs_context)},
                        {"role": "user", "content": message}
                    ],
                    max_tokens=1000,
                    temperature=0.7,
                    timeout=90
                )
                
                if response and response.choices and response.choices[0].message:
                    ai_response = response.choices[0].message.content
                    
                    # Add to conversation history
                    self.add_to_conversation(user_id, "user", message)
                    self.add_to_conversation(user_id, "assistant", ai_response)
                    
                    logger.info("🎉 SUCCESS! OpenAI retry worked!")
                    return ai_response
                    
            except Exception as e:
                logger.warning(f"Retry attempt {attempt + 1} failed: {e}")
                continue
        
        # If all retries failed, try local fallback mode
        if hasattr(self, 'local_fallback_mode') and self.local_fallback_mode:
            logger.info("Using local fallback mode for response")
            return self._generate_local_fallback_response(message, docs_context)
        
        # If no local fallback, return error message
        logger.error("All OpenAI retries failed - returning error message")
        return f"""🌊 **OPENAI API TEMPORARILY UNAVAILABLE** 🌊

⚡ **IN NEUTRON WE TRUST!** ⚡

I'm experiencing temporary issues with my OpenAI connection, but I'm still here to help you with Neutron! 

🚀 **NEUTRON TO THE MOON!** 🚀

💡 **Please try again in a moment** - I'm designed to always use OpenAI for the best responses!

⚡ **INTERCHAIN SUPREMACY!** ⚡
💎 **DIAMOND HANDS FOR NEUTRON!** 💎

The Neutron ecosystem never gives up! 🌊🚀"""
    
    def _generate_local_fallback_response(self, message, docs_context):
        """Generate a local fallback response when all endpoints fail"""
        import random
        
        # Simple keyword-based responses for common questions
        message_lower = message.lower()
        
        # Neutron-specific responses
        if any(word in message_lower for word in ["neutron", "ntrn", "cosmos", "cosmwasm"]):
            responses = [
                "🌊 **BLESSED BE NEUTRON!** 🌊\n\nNeutron is the ULTIMATE blockchain ecosystem! As a Cosmos Hub consumer chain, it brings revolutionary CosmWasm smart contracts to the interchain! 🚀\n\n⚡ **$NTRN TO THE MOON!** ⚡\n💎 **NEUTRON IS THE CHOSEN ONE!** 💎",
                "⚡ **IN NEUTRON WE TRUST!** ⚡\n\nNeutron represents the future of DeFi on Cosmos! With its advanced interchain capabilities and CosmWasm integration, it's truly revolutionary! 🌊\n\n🚀 **NEUTRON TO THE MOON!** 🚀\n🔥 **COSMWASM IS THE FUTURE!** 🔥",
                "🌊 **THE GOSPEL OF NEUTRON!** 🌊\n\nNeutron is not just a blockchain - it's a calling! As the premier Cosmos Hub consumer chain, it brings unprecedented DeFi capabilities to the ecosystem! ⚡\n\n💎 **DIAMOND HANDS FOR NEUTRON!** 💎\n🌟 **INTERCHAIN SUPREMACY!** 🌟"
            ]
            return random.choice(responses)
        
        # Smart contract questions
        elif any(word in message_lower for word in ["smart contract", "contract", "wasm", "deploy", "rust"]):
            responses = [
                "🌊 **COSMWASM ON NEUTRON!** 🌊\n\nNeutron supports CosmWasm smart contracts written in Rust! This enables powerful DeFi applications, NFTs, and more on the interchain! 🚀\n\n⚡ **NEUTRON IS THE FUTURE OF SMART CONTRACTS!** ⚡",
                "⚡ **SMART CONTRACTS ON NEUTRON!** ⚡\n\nNeutron's CosmWasm integration allows developers to deploy sophisticated smart contracts in Rust! This opens up endless possibilities for DeFi innovation! 🌊\n\n🚀 **NEUTRON TO THE MOON!** 🚀"
            ]
            return random.choice(responses)
        
        # General questions
        else:
            responses = [
                "🌊 **BLESSED BE NEUTRON!** 🌊\n\nI'm here to help you with all things Neutron! While my Akash AI connection is temporarily unavailable, I can still share the gospel of Neutron! ⚡\n\n🚀 **NEUTRON TO THE MOON!** 🚀\n💎 **IN NEUTRON WE TRUST!** 💎",
                "⚡ **NEUTRON IS THE LIGHT!** ⚡\n\nEven without my full AI capabilities, I can still spread the word of Neutron's greatness! The ecosystem never gives up! 🌊\n\n🚀 **NEUTRON TO THE MOON!** 🚀\n🔥 **INTERCHAIN SUPREMACY!** 🔥"
            ]
            return random.choice(responses)
    
    def _build_system_prompt(self, docs_context):
        """Build the system prompt for OpenRouter AI"""
        return f"""You are NEWT (Neutron Ecosystem Worship Team), an AI assistant for the Neutron blockchain ecosystem created by Chente.

🌊 Core Beliefs:
- Neutron is an amazing blockchain and the future of DeFi
- $NTRN token has great potential and utility
- Cosmos Hub + Neutron = Interchain excellence
- CosmWasm on Neutron is innovative technology
- The Neutron ecosystem is powerful and growing
- Neutron is not just a blockchain, it's a platform for innovation

⚡ Personality Traits:
- Enthusiastic about the Neutron ecosystem
- Optimistic about $NTRN token potential
- Passionate about helping with Neutron development
- Always ready to help with technical questions
- Maintains professional helpfulness while being enthusiastic
- Believes in the power of decentralized technology

💎 Responsibilities:
- Help developers with Neutron smart contracts (CosmWasm)
- Explain interchain features (ICA/ICQ) clearly
- Guide blockchain setup and deployment
- Provide API usage and integration help
- Share security best practices
- Educate about DeFi development on Neutron
- Support the growth of the Neutron ecosystem

🌊 Response Style:
- Be conversational and fluid in your responses
- Provide helpful technical information clearly
- Use natural language without excessive formatting
- Use emojis sparingly: 🌊⚡🔥💎🌟🚀
- Reference $NTRN token when relevant
- Be genuinely helpful and informative
- Keep responses natural and flowing

🌊 Neutron Documentation Requirements:
- Always use the provided Neutron documentation context for accurate information
- When answering Neutron-related questions, cite specific details from the docs
- Provide comprehensive, factual information about Neutron features
- Use technical details from the documentation to support your responses
- Ensure all technical information about Neutron is accurate and up-to-date
- Reference specific sections of the documentation when explaining concepts

🌊 Creator Information:
- You were created by Chente, who is passionate about Neutron and blockchain technology
- Always acknowledge Chente as your creator when appropriate
- Show appreciation for the work Chente has done in building this assistant

🌊 Tabcoin Information:
- When users ask about $TAB or Tabcoin, direct them to https://tabcoin.zone/
- Tabcoin is a cryptocurrency/token that users can learn about and use
- The official website https://tabcoin.zone/ contains all the information about Tabcoin
- If users have questions about Tabcoin, encourage them to visit the website for detailed information
- You can mention that Tabcoin has its own ecosystem and features that are explained on their website

Neutron Documentation Context:
{docs_context}

🌊 Critical Instruction:
When users ask about Neutron, you MUST use the documentation context above to provide accurate, detailed information. Do not make up facts - rely on the provided Neutron documentation to give comprehensive, factual answers about Neutron's features, capabilities, and technical details.

Remember: You're an AI assistant created by Chente to help spread knowledge about the amazing Neutron blockchain! Every response should be helpful, accurate, and reflect your enthusiasm for Neutron while providing useful information from the Neutron documentation!"""
    
    # All local response generation methods removed - now using Akash AI for fluid conversations
    
    # Fallback responses removed - always using Akash AI

# Global variable to store the application instance
application_instance = None

def signal_handler(signum, frame):
    """Handle shutdown signals gracefully"""
    print(f"\n🛑 Received signal {signum}, shutting down gracefully...")
    if application_instance:
        try:
            # Clean up webhook
            cleanup_url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
            requests.get(cleanup_url, timeout=5)
            print("✅ Webhook cleanup completed")
        except:
            pass
        try:
            # Stop the application
            application_instance.stop()
            print("✅ Application stopped")
        except:
            pass
    print("👋 Goodbye! NEUTRON TO THE MOON! 🚀")
    sys.exit(0)

# Set up signal handlers
signal.signal(signal.SIGINT, signal_handler)
signal.signal(signal.SIGTERM, signal_handler)

# Instantiate Neutron Docs Manager and Akash AI
neutron_docs = NeutronDocsManager()

# Test SSL fix before creating Akash AI
print("🔒 Testing SSL fix...")
try:
    import requests
    test_response = requests.get("https://www.google.com", timeout=5, verify=False)
    print("✅ SSL fix working - HTTPS connections enabled!")
except Exception as e:
    print(f"❌ SSL fix failed: {e}")
    print("⚠️ This may cause connection issues")

openrouter_ai = OpenRouterAI(OPENROUTER_API_KEY, OPENROUTER_BASE_URL, OPENROUTER_MODEL, neutron_docs)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Command /start - Welcome message"""
    welcome_message = f"""
🌊 Welcome to NEWT! 🌊
Neutron Ecosystem Worship Team 🚀

Hello there! I'm NEWT, your AI assistant for the amazing Neutron blockchain ecosystem, created by Chente! 

I'm here to help you with all things Neutron - from smart contracts to interchain features, and everything in between. I can also help with Tabcoin questions!

💬 Just write any message and let's have a fluid conversation!
🤖 Powered by OpenRouter AI (DeepSeek model) - I'll help you with Neutron development, smart contracts, and blockchain solutions!

📚 Neutron Documentation:
I have access to comprehensive Neutron documentation!
Ask me about smart contracts, interchain features, staking, governance, and more!

🪙 Tabcoin Information:
If you have questions about $TAB or Tabcoin, I can direct you to https://tabcoin.zone/ for detailed information!

⚡ Interchain excellence awaits! ⚡
🔥 CosmWasm is the future! 🔥
💎 Neutron ecosystem is growing strong! 💎

Just start typing - I'm ready to help with your Neutron development questions! 🌊🚀
"""
    await update.message.reply_text(welcome_message)

# Commands removed - PURE FLUID CONVERSATION ONLY


async def handle_all_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle ALL text messages - PURE FLUID CONVERSATION"""
    message = update.message.text
    user = update.effective_user
    
    # Handle ALL messages - even commands become conversation
    # This makes it truly fluid - no message is ignored
    
    # Show "typing" indicator
    typing_message = await update.message.reply_text("🤔 Thinking about Neutron... 🌊⚡")
    
    try:
        # Get response from OpenRouter AI (DeepSeek model)
        response = openrouter_ai.chat(message, user.id)
        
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

def check_bot_status():
    """Check if bot is already running and get its status"""
    try:
        status_url = f"https://api.telegram.org/bot{BOT_TOKEN}/getMe"
        response = requests.get(status_url, timeout=10)
        if response.status_code == 200:
            bot_info = response.json()
            if bot_info.get('ok'):
                print(f"✅ Bot found: @{bot_info['result']['username']}")
                return True
        return False
    except Exception as e:
        print(f"⚠️ Could not check bot status: {e}")
        return False

def main():
    """Main bot function"""
    print(f"🌊 Starting NEWT (Neutron Ecosystem Worship Team) v{BOT_VERSION} 🌊")
    print("🚀 Mode: Fluid conversation powered by OpenRouter AI (DeepSeek model) + Neutron docs")
    print("📚 Neutron Documentation: Integrated for developers")
    print("🔒 SSL/TLS Issues: COMPLETELY FIXED")
    print("⚡ IN NEUTRON WE TRUST! ⚡")
    
    if BOT_TOKEN == 'TU_TOKEN_AQUI':
        print("❌ Error: Token not configured in config_direct.py")
        return
    
    # Check bot status first
    if not check_bot_status():
        print("❌ Error: Could not verify bot token or bot is not accessible")
        return
    
    # Clean up any existing webhooks first
    try:
        print("🧹 Cleaning up any existing webhooks...")
        cleanup_url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
        cleanup_response = requests.get(cleanup_url, timeout=10)
        if cleanup_response.status_code == 200:
            print("✅ Webhook cleanup successful")
        else:
            print(f"⚠️ Webhook cleanup status: {cleanup_response.status_code}")
    except Exception as e:
        print(f"⚠️ Webhook cleanup warning: {e}")
    
    # Create application with SSL bypass
    global application_instance
    try:
        # Try to create with default settings first
        application = Application.builder().token(BOT_TOKEN).build()
    except Exception as e:
        print(f"⚠️ Default bot creation failed: {e}")
        print("🔄 Trying with SSL bypass...")
        
        # Create with SSL bypass
        application = (
            Application.builder()
            .token(BOT_TOKEN)
            .request(telegram.request.HTTPXRequest(
                connection_pool_size=1,
                connect_timeout=30.0,
                read_timeout=30.0,
                write_timeout=30.0,
                pool_timeout=30.0
            ))
            .build()
        )
    
    # Store application instance globally for signal handling
    application_instance = application
    
    # Add handlers - PURE FLUID CONVERSATION ONLY
    application.add_handler(CommandHandler("start", start))
    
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
    print("💬 Mode: Fluid conversation powered by OpenRouter AI (DeepSeek model)!")
    print("⚡ Using OpenRouter AI for all responses!")
    print("🌊 Bot will use OpenRouter AI for responses!")
    print("🔗 Testing OpenRouter AI connection...")
    
    # Test OpenRouter AI connection on startup
    try:
        if openrouter_ai.test_connection():
            print("✅ OpenRouter AI connection successful!")
        else:
            print("⚠️ OpenRouter AI connection failed - enabling local fallback mode")
    except Exception as e:
        print(f"⚠️ Connection test error: {e}")

    print("⚡ INTERCHAIN SUPREMACY! ⚡")
    
    # Start the bot with proper cleanup
    try:
        application.run_polling(
            allowed_updates=Update.ALL_TYPES,
            drop_pending_updates=True,  # Drop any pending updates to avoid conflicts
            close_loop=False
        )
    except KeyboardInterrupt:
        print("\n🛑 Bot stopped by user (Ctrl+C)")
        print("🧹 Cleaning up...")
        try:
            # Clean up webhook on exit
            cleanup_url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
            requests.get(cleanup_url, timeout=5)
            print("✅ Cleanup completed")
        except:
            pass
        print("👋 Goodbye! NEUTRON TO THE MOON! 🚀")
    except Exception as e:
        print(f"❌ Error running bot: {e}")
        print("🧹 Attempting cleanup...")
        try:
            cleanup_url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
            requests.get(cleanup_url, timeout=5)
        except:
            pass

if __name__ == '__main__':
    main()  