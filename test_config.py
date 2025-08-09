#!/usr/bin/env python3
"""
Test script to verify configuration loading from environment variables
"""

import os
import sys

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✅ Environment variables loaded from .env file")
except ImportError:
    print("⚠️  python-dotenv not installed, using system environment variables only")

# Add project root to path
root_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, root_dir)

def test_config_loading():
    """Test configuration loading from environment variables"""
    print("\n🔧 Testing Configuration Loading...")
    
    # Test basic environment variables
    test_vars = [
        ("GOOGLE_CLIENT_ID", "Google OAuth Client ID"),
        ("GOOGLE_CLIENT_SECRET", "Google OAuth Client Secret"),
        ("GEMINI_API_KEY", "Gemini API Key"),
        ("PEXELS_API_KEYS", "Pexels API Keys"),
        ("LLM_PROVIDER", "LLM Provider"),
        ("TTS_PROVIDER", "TTS Provider"),
        ("VIDEO_SOURCE", "Video Source"),
        ("IMAGEMAGICK_PATH", "ImageMagick Path"),
        ("FFMPEG_PATH", "FFMPEG Path"),
    ]
    
    print("\n📋 Environment Variables Status:")
    for var_name, description in test_vars:
        value = os.getenv(var_name)
        if value:
            # Mask sensitive values
            if "key" in var_name.lower() or "secret" in var_name.lower():
                display_value = f"{value[:10]}..." if len(value) > 10 else "***"
            else:
                display_value = value
            print(f"  ✅ {description}: {display_value}")
        else:
            print(f"  ❌ {description}: Not set")

def test_service_imports():
    """Test importing services to check for configuration errors"""
    print("\n🔌 Testing Service Imports...")
    
    try:
        from app.config import config
        print("  ✅ Config module imported successfully")
        
        # Test config values
        print(f"  📊 Project: {config.project_name} v{config.project_version}")
        print(f"  🌐 Listen: {config.listen_host}:{config.listen_port}")
        
    except Exception as e:
        print(f"  ❌ Config import failed: {e}")
        return False
    
    try:
        from app.services import llm
        print("  ✅ LLM service imported successfully")
    except Exception as e:
        print(f"  ❌ LLM service import failed: {e}")
        return False
    
    try:
        from app.services import voice
        print("  ✅ Voice service imported successfully")
    except Exception as e:
        print(f"  ❌ Voice service import failed: {e}")
        return False
    
    try:
        from app.services import material
        print("  ✅ Material service imported successfully")
    except Exception as e:
        print(f"  ❌ Material service import failed: {e}")
        return False
    
    try:
        from app.services import video
        print("  ✅ Video service imported successfully")
    except Exception as e:
        print(f"  ❌ Video service import failed: {e}")
        return False
    
    return True

def test_api_key_access():
    """Test API key access through services"""
    print("\n🔑 Testing API Key Access...")
    
    try:
        from app.services.material import get_api_key
        
        # Test Pexels API key
        try:
            pexels_key = get_api_key("pexels_api_keys")
            print(f"  ✅ Pexels API key accessible: {pexels_key[:10]}...")
        except Exception as e:
            print(f"  ❌ Pexels API key error: {e}")
        
        # Test Pixabay API key (optional)
        try:
            pixabay_key = get_api_key("pixabay_api_keys")
            print(f"  ✅ Pixabay API key accessible: {pixabay_key[:10]}...")
        except Exception as e:
            print(f"  ⚠️  Pixabay API key not set (optional): {e}")
            
    except Exception as e:
        print(f"  ❌ API key access test failed: {e}")

def test_llm_configuration():
    """Test LLM configuration"""
    print("\n🤖 Testing LLM Configuration...")
    
    try:
        from app.services import llm
        
        # Test LLM provider detection
        provider = os.getenv("LLM_PROVIDER", "openai")
        print(f"  📡 LLM Provider: {provider}")
        
        # Test API key for current provider
        if provider == "gemini":
            api_key = os.getenv("GEMINI_API_KEY")
            if api_key:
                print(f"  ✅ Gemini API key set: {api_key[:10]}...")
            else:
                print("  ❌ Gemini API key not set")
        elif provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if api_key:
                print(f"  ✅ OpenAI API key set: {api_key[:10]}...")
            else:
                print("  ❌ OpenAI API key not set")
        
    except Exception as e:
        print(f"  ❌ LLM configuration test failed: {e}")

def test_paths():
    """Test system paths"""
    print("\n📁 Testing System Paths...")
    
    # Test ImageMagick path
    imagemagick_path = os.getenv("IMAGEMAGICK_PATH")
    if imagemagick_path:
        if os.path.exists(imagemagick_path):
            print(f"  ✅ ImageMagick path exists: {imagemagick_path}")
        else:
            print(f"  ❌ ImageMagick path not found: {imagemagick_path}")
    else:
        print("  ⚠️  ImageMagick path not set")
    
    # Test FFMPEG path
    ffmpeg_path = os.getenv("FFMPEG_PATH")
    if ffmpeg_path:
        if os.path.exists(ffmpeg_path):
            print(f"  ✅ FFMPEG path exists: {ffmpeg_path}")
        else:
            print(f"  ❌ FFMPEG path not found: {ffmpeg_path}")
    else:
        print("  ⚠️  FFMPEG path not set (will use auto-detection)")

def main():
    """Main test function"""
    print("🧪 MoneyPrinterTurbo Configuration Test")
    print("=" * 50)
    
    test_config_loading()
    
    if test_service_imports():
        test_api_key_access()
        test_llm_configuration()
        test_paths()
    
    print("\n" + "=" * 50)
    print("✅ Configuration test completed!")
    print("\n💡 Tips:")
    print("  - If any tests failed, check your .env file")
    print("  - Make sure all required API keys are set")
    print("  - Verify system paths are correct for your OS")

if __name__ == "__main__":
    main()
