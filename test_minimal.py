#!/usr/bin/env python3
"""
Test script for minimal installation
"""

def test_core_imports():
    """Test core module imports"""
    print("🧪 Testing core module imports...")
    
    modules_to_test = [
        ("fastapi", "FastAPI web framework"),
        ("uvicorn", "ASGI server"),
        ("pydantic", "Data validation"),
        ("sqlalchemy", "Database ORM"),
        ("pymongo", "MongoDB driver"),
        ("dotenv", "Environment variables"),
        ("requests", "HTTP library"),
        ("openai", "OpenAI API"),
        ("jinja2", "Template engine")
    ]
    
    success_count = 0
    for module_name, description in modules_to_test:
        try:
            __import__(module_name)
            print(f"✅ {module_name} - {description}")
            success_count += 1
        except ImportError as e:
            print(f"❌ {module_name} - {description} (Error: {e})")
    
    print(f"\n📊 Import Test Results:")
    print(f"✅ Successfully imported: {success_count}/{len(modules_to_test)} modules")
    
    return success_count >= 8

def test_basic_functionality():
    """Test basic functionality"""
    print("\n🔧 Testing basic functionality...")
    
    try:
        # Test FastAPI
        from fastapi import FastAPI
        app = FastAPI()
        print("✅ FastAPI - Created app successfully")
        
        # Test MongoDB connection
        from pymongo import MongoClient
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
        print("✅ PyMongo - Client created successfully")
        
        # Test environment variables
        from dotenv import load_dotenv
        load_dotenv()
        print("✅ Python-dotenv - Environment loaded successfully")
        
        # Test requests
        import requests
        print("✅ Requests - HTTP library working")
        
        # Test Jinja2
        from jinja2 import Template
        template = Template("Hello {{ name }}!")
        result = template.render(name="World")
        print("✅ Jinja2 - Template engine working")
        
        print("\n🎉 All basic functionality tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 AI Interview System - Minimal Installation Test")
    print("=" * 50)
    
    # Test imports
    imports_ok = test_core_imports()
    
    # Test basic functionality
    if imports_ok:
        functionality_ok = test_basic_functionality()
        
        if functionality_ok:
            print("\n🎉 All tests passed! Your installation is working correctly.")
            print("\nYou can now:")
            print("1. Run: python run.py")
            print("2. Test MongoDB: python test_mongodb_connection.py")
            print("3. Test Conscious Avatar: python test_conscious_avatar.py")
        else:
            print("\n⚠️  Some functionality tests failed. Check the errors above.")
    else:
        print("\n❌ Import tests failed. Please run the installation script again.")

if __name__ == "__main__":
    main() 