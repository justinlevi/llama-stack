#!/usr/bin/env python3
"""
Example chat application using Llama Stack with Qwen3 model via Ollama
"""

from llama_stack_client import LlamaStackClient

def chat_with_qwen():
    # Initialize the client
    client = LlamaStackClient(base_url="http://localhost:8321")
    
    # Use Qwen3 model from Ollama (with the ollama/ prefix)
    model_id = "ollama/qwen3:latest"
    
    print("Chat with Qwen3 (type 'quit' to exit)")
    print("=" * 50)
    
    # Maintain conversation history
    messages = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]
    
    while True:
        # Get user input
        user_input = input("\nYou: ")
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        # Add user message to history
        messages.append({"role": "user", "content": user_input})
        
        try:
            # Get streaming response from Qwen3
            print("\nQwen3: ", end="", flush=True)
            
            response_stream = client.inference.chat_completion(
                model_id=model_id,
                messages=messages,
                stream=True,  # Changed to True for streaming
            )
            
            # Collect full response for history
            full_response = ""
            
            # Process the stream
            for chunk in response_stream:
                if hasattr(chunk, 'event'):
                    if chunk.event.event_type == "progress":
                        delta = chunk.event.delta
                        if delta and hasattr(delta, 'text'):
                            text = delta.text
                            full_response += text
                            print(text, end="", flush=True)
            
            print()  # New line after response
            
            # Add complete response to history
            messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            print(f"Error: {e}")
            print("Please make sure the Llama Stack server is running.")
            break

def streaming_example():
    """Example showing streaming responses"""
    client = LlamaStackClient(base_url="http://localhost:8321")
    model_id = "ollama/qwen3:latest"  # Fixed: use correct model ID
    
    print("\nStreaming Example:")
    print("=" * 50)
    
    # Define the conversation
    system_prompt = "You are a helpful assistant."
    user_message = "Explain what Python is in 3 sentences."
    
    print(f"System: {system_prompt}")
    print(f"User: {user_message}")
    print("-" * 50)
    
    try:
        # Create a streaming response
        stream = client.inference.chat_completion(
            model_id=model_id,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            stream=True,
        )
        
        print("Qwen3: ", end="", flush=True)
        
        # Process the stream
        for chunk in stream:
            if hasattr(chunk, 'event'):
                if chunk.event.event_type == "progress":
                    delta = chunk.event.delta
                    if delta and hasattr(delta, 'text'):
                        # Fixed: Extract the text from delta instead of printing the object
                        print(delta.text, end="", flush=True)
        
        print()  # New line at the end
        
    except Exception as e:
        print(f"Streaming error: {e}")

if __name__ == "__main__":
    print("Llama Stack + Qwen3 Examples")
    print("=" * 50)
    
    # Run streaming example first
    streaming_example()
    
    print("\n" + "=" * 50)
    print("Starting interactive chat...")
    print()
    
    # Start interactive chat
    chat_with_qwen()