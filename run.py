#!/usr/bin/env python3
"""
Run script for AI Chatbot with RAG
This script starts the Flask application with proper configuration
"""

import os
import sys
from app import app


def main():
    """Main function to run the Flask application"""

    print("🚀 Starting AI Chatbot with RAG")
    print("=" * 40)

    # Check for required environment variables
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY not set")
        print("   The chatbot will work for scraping and data processing,")
        print("   but LLM responses will be disabled.")
        print("   Set OPENAI_API_KEY to enable full functionality.")
        print()

    # Get configuration from environment
    host = os.getenv("FLASK_HOST", "0.0.0.0")
    port = int(os.getenv("FLASK_PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "False").lower() == "true"

    print(f"🌐 Server will start at: http://{host}:{port}")
    print(f"🔧 Debug mode: {debug}")
    print()
    print("📋 Available features:")
    print("  ✅ Web scraping")
    print("  ✅ Data processing and cleaning")
    print("  ✅ RAG implementation")
    print("  ✅ Modern web interface")
    if os.getenv("OPENAI_API_KEY"):
        print("  ✅ LLM integration")
    else:
        print("  ⚠️  LLM integration (requires OPENAI_API_KEY)")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 40)

    try:
        # Run the Flask application
        app.run(host=host, port=port, debug=debug, threaded=True)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
