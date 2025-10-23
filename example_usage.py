#!/usr/bin/env python3
"""
Example usage of the AI Chatbot with RAG
This script demonstrates how to use the chatbot components programmatically
"""

import os
import sys
from app import WebScraper, DataProcessor, RAGSystem, LLMConnector


def main():
    """Example usage of the chatbot components"""

    print("🤖 AI Chatbot with RAG - Example Usage")
    print("=" * 50)

    # Initialize components
    print("📦 Initializing components...")
    scraper = WebScraper()
    data_processor = DataProcessor()
    rag_system = RAGSystem(data_processor)
    llm_connector = LLMConnector()

    # Example URLs to scrape
    example_urls = [
        "https://en.wikipedia.org/wiki/Artificial_intelligence",
        "https://en.wikipedia.org/wiki/Machine_learning",
    ]

    print(f"\n🌐 Phase 1: Web Scraping")
    print("-" * 30)

    scraped_data = []
    for url in example_urls:
        print(f"Scraping: {url}")
        result = scraper.scrape_website(url)
        if result:
            scraped_data.append(result)
            print(f"✅ Successfully scraped {len(result['content'])} characters")
        else:
            print(f"❌ Failed to scrape {url}")

    if not scraped_data:
        print("❌ No data was scraped. Please check your internet connection.")
        return

    print(f"\n🧹 Phase 2: Data Processing")
    print("-" * 30)

    # Process scraped data
    data_processor.process_scraped_data(scraped_data)
    print(f"✅ Processed {len(data_processor.processed_data)} documents")

    # Show sample processed data
    if data_processor.processed_data:
        sample = data_processor.processed_data[0]
        print(f"Sample title: {sample['title']}")
        print(f"Sample content (first 200 chars): {sample['content'][:200]}...")

    print(f"\n🔍 Phase 3: RAG Implementation")
    print("-" * 30)

    # Test queries
    test_queries = [
        "What is artificial intelligence?",
        "How does machine learning work?",
        "What are the applications of AI?",
    ]

    for query in test_queries:
        print(f"\nQuery: {query}")
        relevant_docs = rag_system.retrieve_relevant_documents(query, top_k=2)

        if relevant_docs:
            print(f"Found {len(relevant_docs)} relevant documents:")
            for i, doc in enumerate(relevant_docs, 1):
                print(f"  {i}. {doc['title']} (similarity: {doc['similarity']:.3f})")
                print(f"     Content preview: {doc['content'][:100]}...")
        else:
            print("No relevant documents found")

    print(f"\n🤖 Phase 4: LLM Integration")
    print("-" * 30)

    # Check if LLM is configured
    if not llm_connector.api_key:
        print("⚠️  OpenAI API key not configured")
        print("   Set OPENAI_API_KEY environment variable to enable LLM responses")
        print("   Example: export OPENAI_API_KEY='your-api-key-here'")
        return

    # Test LLM integration
    test_query = "What is artificial intelligence?"
    print(f"Query: {test_query}")

    # Get relevant documents
    relevant_docs = rag_system.retrieve_relevant_documents(test_query)

    if relevant_docs:
        print("Generating response using LLM...")
        response = llm_connector.generate_response(test_query, relevant_docs)
        print(f"Response: {response}")
    else:
        print("No relevant documents found for LLM response")

    print(f"\n✅ Example completed successfully!")
    print("\n💡 Tips:")
    print("- Run 'python app.py' to start the web interface")
    print("- Use the web interface for interactive chatting")
    print("- Configure your OpenAI API key for full functionality")


if __name__ == "__main__":
    main()
