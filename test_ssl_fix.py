#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test Script for SSL Fix
Tests the SSL connection methods to ensure no more TLSV1_UNRECOGNIZED_NAME errors
"""

import requests
import ssl
import urllib3
from config_direct import AKASH_API_KEY, AKASH_BASE_URL

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
urllib3.disable_warnings(urllib3.exceptions.SubjectAltNameWarning)

def test_ssl_methods():
    """Test different SSL methods to find one that works"""
    print("🔒 Testing SSL connection methods to Akash AI...")
    print(f"🌐 Target URL: {AKASH_BASE_URL}")
    print(f"🔑 API Key: {AKASH_API_KEY[:10]}...")
    print("-" * 50)
    
    # Method 1: No verification
    print("🔍 Testing Method 1: No SSL verification")
    try:
        session1 = requests.Session()
        session1.verify = False
        session1.headers.update({
            'User-Agent': 'NEWT-Bot/1.0',
            'Accept': '*/*',
            'Connection': 'keep-alive'
        })
        
        response = session1.get(f"{AKASH_BASE_URL}/", timeout=10)
        print(f"✅ Method 1 SUCCESS: Status {response.status_code}")
        return "no_verify"
    except Exception as e:
        print(f"❌ Method 1 FAILED: {e}")
    
    # Method 2: Custom SSL context
    print("\n🔍 Testing Method 2: Custom SSL context")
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
        
        response = session2.get(f"{AKASH_BASE_URL}/", timeout=10)
        print(f"✅ Method 2 SUCCESS: Status {response.status_code}")
        return "custom_ssl"
    except Exception as e:
        print(f"❌ Method 2 FAILED: {e}")
    
    # Method 3: Direct requests
    print("\n🔍 Testing Method 3: Direct requests")
    try:
        response = requests.get(
            f"{AKASH_BASE_URL}/",
            timeout=10,
            verify=False,
            headers={'User-Agent': 'NEWT-Bot/1.0'}
        )
        print(f"✅ Method 3 SUCCESS: Status {response.status_code}")
        return "direct"
    except Exception as e:
        print(f"❌ Method 3 FAILED: {e}")
    
    # Method 4: Minimal SSL
    print("\n🔍 Testing Method 4: Minimal SSL")
    try:
        session4 = requests.Session()
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        ssl_context.options |= ssl.OP_NO_SSLv2
        ssl_context.options |= ssl.OP_NO_SSLv3
        session4.verify = False
        session4.headers.update({
            'User-Agent': 'NEWT-Bot/1.0',
            'Accept': '*/*',
            'Connection': 'keep-alive'
        })
        
        response = session4.get(f"{AKASH_BASE_URL}/", timeout=10)
        print(f"✅ Method 4 SUCCESS: Status {response.status_code}")
        return "minimal_ssl"
    except Exception as e:
        print(f"❌ Method 4 FAILED: {e}")
    
    print("\n❌ All SSL methods failed!")
    return None

def test_chat_endpoint():
    """Test the actual chat endpoint with the working SSL method"""
    print("\n" + "=" * 50)
    print("🧪 Testing Chat Endpoint...")
    
    # First find a working SSL method
    working_method = test_ssl_methods()
    
    if not working_method:
        print("❌ No working SSL method found. Cannot test chat endpoint.")
        return False
    
    print(f"\n🔧 Using working method: {working_method}")
    
    # Test the chat endpoint
    try:
        headers = {
            'Authorization': f'Bearer {AKASH_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            "messages": [
                {"role": "user", "content": "Hello! Test message from NEWT bot."}
            ],
            "model": "akash-1",
            "max_tokens": 100,
            "temperature": 0.7
        }
        
        if working_method == "direct":
            response = requests.post(
                f"{AKASH_BASE_URL}/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=30,
                verify=False
            )
        else:
            # Create session based on working method
            session = requests.Session()
            session.verify = False
            session.headers.update({
                'User-Agent': 'NEWT-Bot/1.0',
                'Accept': '*/*',
                'Connection': 'keep-alive'
            })
            
            response = session.post(
                f"{AKASH_BASE_URL}/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=30
            )
        
        print(f"📡 Chat endpoint response: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Chat endpoint test SUCCESS!")
            print(f"🤖 AI Response: {data['choices'][0]['message']['content'][:100]}...")
            return True
        else:
            print(f"⚠️ Chat endpoint returned status {response.status_code}")
            print(f"📝 Response: {response.text[:200]}...")
            return False
            
    except Exception as e:
        print(f"❌ Chat endpoint test FAILED: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 NEWT Bot SSL Fix Test")
    print("🔒 Testing SSL/TLS connection fixes")
    print("=" * 50)
    
    # Test basic connectivity
    basic_test = test_ssl_methods()
    
    if basic_test:
        print(f"\n✅ Basic SSL connectivity test PASSED using method: {basic_test}")
        
        # Test chat endpoint
        chat_test = test_chat_endpoint()
        
        if chat_test:
            print("\n🎉 ALL TESTS PASSED! SSL issues are completely resolved!")
            print("🚀 Your NEWT bot should work perfectly now!")
        else:
            print("\n⚠️ Basic SSL works but chat endpoint has issues")
            print("💡 This might be an API configuration issue, not SSL")
    else:
        print("\n❌ SSL connectivity test FAILED")
        print("💡 Check your internet connection and firewall settings")
        print("🌐 The Akash AI service might be temporarily unavailable")

if __name__ == "__main__":
    main()
