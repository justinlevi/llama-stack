#!/usr/bin/env python3
"""
Test script for Llama Stack with Qwen3 model via Ollama
"""

from llama_stack_client import LlamaStackClient

def main():
    # Connect to the Llama Stack server
    client = LlamaStackClient(base_url="http://localhost:8321")
    
    # For Ollama integration, the model is registered with the ollama/ prefix
    model_id = "ollama/qwen3:latest"
    
    print(f"Using model: {model_id}")
    print("-" * 50)
    
    # Test with a simple chat completion
    try:
        print("Sending request to Qwen3...")
        print("User: Write a haiku about Python programming")
        print("-" * 50)
        print("Qwen3: ", end="", flush=True)
        
        # Use streaming for better UX
        response_stream = client.inference.chat_completion(
            model_id=model_id,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Write a haiku about Python programming"},
            ],
            stream=True,  # Changed to streaming
        )
        
        # Process the stream
        full_response = ""
        for chunk in response_stream:
            if hasattr(chunk, 'event'):
                if chunk.event.event_type == "progress":
                    delta = chunk.event.delta
                    if delta and hasattr(delta, 'text'):
                        text = delta.text
                        full_response += text
                        # Only print non-thinking text for cleaner output
                        if not text.startswith('<think>') and not text.endswith('</think>'):
                            print(text, end="", flush=True)
        
        print("\n" + "-" * 50)
        print("Complete response received!")
        
    except Exception as e:
        print(f"Error: {e}")
        print("\nTrying alternative approach...")
        
        # Alternative: Try to list models first
        try:
            models_response = client.models.list()
            print("Available models:")
            for model in models_response:
                print(f"  - {model.identifier} (provider: {model.provider_id})")
        except Exception as e2:
            print(f"Could not list models: {e2}")

if __name__ == "__main__":
    main()