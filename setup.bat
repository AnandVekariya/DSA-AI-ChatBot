@REM @echo off
@REM echo 🚀 Setting up AI Chatbot with RAG
@REM echo ====================================

@REM echo 📦 Installing Python dependencies...
@REM python -m pip install -r requirements.txt
@REM if %errorlevel% neq 0 (
@REM     echo ❌ Error installing dependencies
@REM     pause
@REM     exit /b 1
@REM )

@REM echo 📚 Downloading NLTK data...
@REM python -c "import nltk; nltk.download('punkt', quiet=True); nltk.download('stopwords', quiet=True); nltk.download('wordnet', quiet=True)"
@REM if %errorlevel% neq 0 (
@REM     echo ⚠️  Warning: NLTK data download failed, but you can continue
@REM )

@REM echo 📝 Creating .env file...
@REM if not exist .env (
@REM     echo # AI Chatbot Configuration > .env
@REM     echo OPENAI_API_KEY=your_openai_api_key_here >> .env
@REM     echo SECRET_KEY=your_secret_key_change_this >> .env
@REM     echo FLASK_DEBUG=True >> .env
@REM     echo FLASK_HOST=0.0.0.0 >> .env
@REM     echo FLASK_PORT=5000 >> .env
@REM     echo ✅ .env file created
@REM ) else (
@REM     echo ✅ .env file already exists
@REM )

@REM echo.
@REM echo ✅ Setup completed successfully!
@REM echo.
@REM echo 📋 Next steps:
@REM echo 1. Update OPENAI_API_KEY in .env file
@REM echo 2. Run: python run.py
@REM echo 3. Open: http://localhost:5000
@REM echo.
@REM echo Press any key to continue...
@REM pause > nul
