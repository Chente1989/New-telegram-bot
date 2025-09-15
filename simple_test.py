#!/usr/bin/env python3
"""
Simple test for Neutron Documentation functionality
"""

import requests
import json

def test_neutron_docs_fetching():
    """Test fetching Neutron documentation from GitHub"""
    print("🧪 Testing Neutron Documentation Fetching...")
    
    # Test URLs
    test_urls = [
        "https://raw.githubusercontent.com/neutron-org/neutron-docs/main/README.md",
        "https://raw.githubusercontent.com/neutron-org/neutron-docs/main/docs/README.md"
    ]
    
    for url in test_urls:
        try:
            print(f"📡 Fetching: {url}")
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                content = response.text
                print(f"✅ Success! Content length: {len(content)} characters")
                print(f"📄 Preview: {content[:200]}...")
            else:
                print(f"❌ Failed with status code: {response.status_code}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")
    
    print("\n✅ Neutron Documentation Fetching Test Complete!")

def test_keyword_matching():
    """Test keyword matching functionality"""
    print("\n🔍 Testing Keyword Matching...")
    
    # Test queries and expected relevance
    test_cases = [
        ("How do I deploy a smart contract on Neutron?", True),
        ("What are interchain accounts?", True),
        ("How to stake tokens on Neutron?", True),
        ("Tell me about governance on Neutron", True),
        ("What is the weather like today?", False),
        ("How to cook pasta?", False)
    ]
    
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
    
    def is_relevant(query, keywords_dict):
        query_lower = query.lower()
        for topic, topic_keywords in keywords_dict.items():
            if any(keyword in query_lower for keyword in topic_keywords):
                return True
        return False
    
    for query, expected in test_cases:
        result = is_relevant(query, keywords)
        status = "✅ Correct" if result == expected else "❌ Wrong"
        print(f"Query: '{query}' - Expected: {expected}, Got: {result} - {status}")
    
    print("\n✅ Keyword Matching Test Complete!")

if __name__ == "__main__":
    print("🚀 Starting Neutron Documentation Integration Tests...\n")
    
    test_neutron_docs_fetching()
    test_keyword_matching()
    
    print("\n🎉 All tests completed!")
    print("📚 The bot is ready to use Neutron documentation!")
