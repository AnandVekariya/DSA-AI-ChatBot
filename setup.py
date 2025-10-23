#!/usr/bin/env python3
"""
Setup script for AI Chatbot with RAG
This script helps set up the environment and install dependencies
"""

import os
import sys
import subprocess
import platform


def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True


def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
        )
        print("✅ All packages installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False


# def create_env_file():
#     """Create .env file if it doesn't exist"""
#     env_file = ".env"
#     if not os.path.exists(env_file):
#         print("📝 Creating .env file...")
#         with open(env_file, "w") as f:
#             f.write("# AI Chatbot Configuration\n")
#             f.write("OPENAI_API_KEY=your_openai_api_key_here\n")
#             f.write("SECRET_KEY=your_secret_key_change_this\n")
#             f.write("FLASK_DEBUG=True\n")
#             f.write("FLASK_HOST=0.0.0.0\n")
#             f.write("FLASK_PORT=5000\n")
#         print("✅ .env file created")
#         print("⚠️  Please update the OPENAI_API_KEY in .env file")
#     else:
#         print("✅ .env file already exists")


# def download_nltk_data():
#     """Download required NLTK data"""
#     print("📚 Downloading NLTK data...")
#     try:
#         import nltk

#         nltk.download("punkt", quiet=True)
#         nltk.download("stopwords", quiet=True)
#         nltk.download("wordnet", quiet=True)
#         print("✅ NLTK data downloaded")
#         return True
#     except Exception as e:
#         print(f"❌ Error downloading NLTK data: {e}")
#         return False


def main():
    """Main setup function"""
    print("🚀 Setting up AI Chatbot with RAG")
    print("=" * 40)

    # Check Python version
    if not check_python_version():
        sys.exit(1)

    # Install requirements
    if not install_requirements():
        sys.exit(1)

    # # Create .env file
    # create_env_file()

    # # Download NLTK data
    # if not download_nltk_data():
    #     print("⚠️  NLTK data download failed, but you can continue")

    print("\n" + "=" * 40)
    print("✅ Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Update OPENAI_API_KEY in .env file")
    print("2. Run: python app.py")
    print("3. Open: http://localhost:5000")
    print("\n🔧 Configuration:")
    print("- Edit config.py for advanced settings")
    print("- Check README.md for detailed documentation")


if __name__ == "__main__":
    main()
