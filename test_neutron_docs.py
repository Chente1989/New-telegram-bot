#!/usr/bin/env python3
"""
Test script for Neutron Documentation Integration
"""

import sys
import os

# Add current directory to path to import the bot modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    # Import the NeutronDocsManager class from the main bot file
    import importlib.util
    spec = importlib.util.spec_from_file_location("simple_bot_direct", "simple-bot-direct.py")
    simple_bot_direct = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(simple_bot_direct)
    NeutronDocsManager = simple_bot_direct.NeutronDocsManager
    
    print("🧪 Testing Neutron Documentation Integration...")
    
    # Create NeutronDocsManager instance
    docs_manager = NeutronDocsManager()
    
    print(f"📚 Documentation sections loaded: {len(docs_manager.docs_cache)}")
    
    # Test getting docs summary
    summary = docs_manager.get_docs_summary()
    print("\n📋 Documentation Summary:")
    print(summary[:500] + "..." if len(summary) > 500 else summary)
    
    # Test query relevance
    test_queries = [
        "How do I deploy a smart contract on Neutron?",
        "What are interchain accounts?",
        "How to stake tokens on Neutron?",
        "Tell me about governance on Neutron",
        "What is the weather like today?"  # Should not be relevant
    ]
    
    print("\n🔍 Testing Query Relevance:")
    for query in test_queries:
        context = docs_manager.get_docs_context(query)
        relevance = "✅ Relevant" if context else "❌ Not relevant"
        print(f"Query: '{query}' - {relevance}")
        if context:
            print(f"  Context preview: {context[:100]}...")
    
    print("\n✅ Neutron Documentation Integration Test Complete!")
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Make sure you're running this from the same directory as simple-bot-direct.py")
except Exception as e:
    print(f"❌ Test Error: {e}")
    import traceback
    traceback.print_exc()
