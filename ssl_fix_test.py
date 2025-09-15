#!/usr/bin/env python3
"""
SSL Fix Test for Akash AI Connection
This script tests different SSL configurations to fix the TLS issue
"""

import ssl
import requests
import urllib3
import os
from urllib3.util.ssl_ import create_urllib3_context

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def test_ssl_configs():
    """Test different SSL configurations"""
    
    print("🔧 Testing SSL configurations for Akash AI...")
    
    # Test 1: Default configuration
    print("\n1️⃣ Testing default configuration...")
    try:
        response = requests.get('https://api.akash.ai/v1', timeout=10, verify=False)
        print(f"✅ SUCCESS! Status: {response.status_code}")
        return True
    except Exception as e:
        print(f"❌ FAILED: {e}")
    
    # Test 2: Custom SSL context with TLS 1.2
    print("\n2️⃣ Testing custom SSL context with TLS 1.2...")
    try:
        # Create custom SSL context
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        ssl_context.minimum_version = ssl.TLSVersion.TLSv1_2
        ssl_context.maximum_version = ssl.TLSVersion.TLSv1_3
        
        # Create session with custom SSL context
        session = requests.Session()
        session.verify = False
        
        # Monkey patch the SSL context
        original_create_urllib3_context = create_urllib3_context
        def custom_create_urllib3_context(*args, **kwargs):
            context = original_create_urllib3_context(*args, **kwargs)
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
            context.minimum_version = ssl.TLSVersion.TLSv1_2
            context.maximum_version = ssl.TLSVersion.TLSv1_3
            return context
        
        # Apply the custom context
        import urllib3.util.ssl_
        urllib3.util.ssl_.create_urllib3_context = custom_create_urllib3_context
        
        response = session.get('https://api.akash.ai/v1', timeout=10)
        print(f"✅ SUCCESS! Status: {response.status_code}")
        return True
    except Exception as e:
        print(f"❌ FAILED: {e}")
    
    # Test 3: Force TLS 1.2 only
    print("\n3️⃣ Testing TLS 1.2 only...")
    try:
        # Set environment variables
        os.environ['PYTHONHTTPSVERIFY'] = '0'
        os.environ['REQUESTS_CA_BUNDLE'] = ''
        
        # Create SSL context that forces TLS 1.2
        ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLSv1_2)
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Override the default SSL context
        ssl._create_default_https_context = lambda: ssl_context
        
        response = requests.get('https://api.akash.ai/v1', timeout=10, verify=False)
        print(f"✅ SUCCESS! Status: {response.status_code}")
        return True
    except Exception as e:
        print(f"❌ FAILED: {e}")
    
    # Test 4: Use httpx with custom SSL
    print("\n4️⃣ Testing httpx with custom SSL...")
    try:
        import httpx
        
        # Create custom SSL context
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        ssl_context.minimum_version = ssl.TLSVersion.TLSv1_2
        
        # Create httpx client
        client = httpx.Client(
            verify=False,
            timeout=10.0,
            headers={'User-Agent': 'Akash-Bot/1.0'}
        )
        
        response = client.get('https://api.akash.ai/v1')
        print(f"✅ SUCCESS! Status: {response.status_code}")
        return True
    except Exception as e:
        print(f"❌ FAILED: {e}")
    
    # Test 5: Try different Akash endpoints
    print("\n5️⃣ Testing alternative Akash endpoints...")
    alternative_endpoints = [
        'https://chatapi.akash.network/api/v1',
        'https://api.akash.network/v1',
        'https://akash-api.akash.network/v1'
    ]
    
    for endpoint in alternative_endpoints:
        try:
            print(f"   Testing: {endpoint}")
            response = requests.get(endpoint, timeout=10, verify=False)
            print(f"   ✅ SUCCESS! Status: {response.status_code}")
            return True
        except Exception as e:
            print(f"   ❌ FAILED: {e}")
    
    print("\n❌ All SSL configurations failed!")
    return False

if __name__ == "__main__":
    success = test_ssl_configs()
    if success:
        print("\n🎉 SSL fix successful! Akash AI should work now!")
    else:
        print("\n💡 SSL fix failed. The issue is deeper than expected.")
        print("   This might require system-level fixes or alternative endpoints.")


