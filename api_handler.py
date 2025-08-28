import requests
import json
import os
import streamlit as st
from typing import Optional, Dict, Any

class APIHandler:
    def __init__(self):
        self.api_configs = {
            "openrouter": {
                "base_url": "https://openrouter.ai/api/v1/chat/completions",
                "models": ["mistralai/mistral-7b-instruct", "google/gemma-7b-it", "meta-llama/llama-2-7b-chat"],
                "headers": lambda key: {
                    "Authorization": f"Bearer {key}",
                    "HTTP-Referer": "https://localhost:5000",
                    "X-Title": "FinCoach AI",
                    "Content-Type": "application/json"
                }
            },
            "huggingface": {
                "base_url": "https://api-inference.huggingface.co/models",
                "models": ["mistralai/Mistral-7B-Instruct-v0.1", "google/gemma-7b-it", "microsoft/DialoGPT-medium"],
                "headers": lambda key: {
                    "Authorization": f"Bearer {key}",
                    "Content-Type": "application/json"
                }
            },
            "groq": {
                "base_url": "https://api.groq.com/openai/v1/chat/completions",
                "models": ["mixtral-8x7b-32768", "llama2-70b-4096"],
                "headers": lambda key: {
                    "Authorization": f"Bearer {key}",
                    "Content-Type": "application/json"
                }
            },
            "together": {
                "base_url": "https://api.together.xyz/v1/chat/completions",
                "models": ["mistralai/Mistral-7B-Instruct-v0.1", "togethercomputer/llama-2-7b-chat"],
                "headers": lambda key: {
                    "Authorization": f"Bearer {key}",
                    "Content-Type": "application/json"
                }
            }
        }
    
    def get_ai_response(self, user_message: str, context_prompt: str, provider: str, api_key: str) -> Optional[str]:
        """Get AI response from the specified provider"""
        if not api_key:
            st.error("API key is required")
            return None
        
        if provider not in self.api_configs:
            st.error(f"Unsupported provider: {provider}")
            return None
        
        config = self.api_configs[provider]
        
        try:
            if provider == "openrouter":
                return self._call_openrouter(user_message, context_prompt, config, api_key)
            elif provider == "huggingface":
                return self._call_huggingface(user_message, context_prompt, config, api_key)
            elif provider == "groq":
                return self._call_groq(user_message, context_prompt, config, api_key)
            elif provider == "together":
                return self._call_together(user_message, context_prompt, config, api_key)
            else:
                st.error(f"Provider {provider} not implemented")
                return None
                
        except Exception as e:
            st.error(f"Error calling {provider} API: {str(e)}")
            return None
    
    def _call_openrouter(self, user_message: str, context_prompt: str, config: Dict, api_key: str) -> Optional[str]:
        """Call OpenRouter API"""
        headers = config["headers"](api_key)
        
        payload = {
            "model": config["models"][0],  # Use first model as default
            "messages": [
                {"role": "system", "content": context_prompt},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 1000,
            "temperature": 0.7,
            "top_p": 0.9,
            "frequency_penalty": 0.1,
            "presence_penalty": 0.1
        }
        
        response = requests.post(config["base_url"], headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            if "choices" in result and len(result["choices"]) > 0:
                return result["choices"][0]["message"]["content"].strip()
        else:
            st.error(f"OpenRouter API error: {response.status_code} - {response.text}")
        
        return None
    
    def _call_huggingface(self, user_message: str, context_prompt: str, config: Dict, api_key: str) -> Optional[str]:
        """Call Hugging Face Inference API"""
        headers = config["headers"](api_key)
        model = config["models"][0]
        url = f"{config['base_url']}/{model}"
        
        # Combine context and user message
        full_prompt = f"{context_prompt}\n\nUser: {user_message}\nFinCoach AI:"
        
        payload = {
            "inputs": full_prompt,
            "parameters": {
                "max_new_tokens": 1000,
                "temperature": 0.7,
                "top_p": 0.9,
                "do_sample": True,
                "return_full_text": False
            }
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            if isinstance(result, list) and len(result) > 0:
                return result[0].get("generated_text", "").strip()
            elif isinstance(result, dict) and "generated_text" in result:
                return result["generated_text"].strip()
        else:
            st.error(f"Hugging Face API error: {response.status_code} - {response.text}")
        
        return None
    
    def _call_groq(self, user_message: str, context_prompt: str, config: Dict, api_key: str) -> Optional[str]:
        """Call Groq API"""
        headers = config["headers"](api_key)
        
        payload = {
            "model": config["models"][0],
            "messages": [
                {"role": "system", "content": context_prompt},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 1000,
            "temperature": 0.7,
            "top_p": 0.9,
            "stream": False
        }
        
        response = requests.post(config["base_url"], headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            if "choices" in result and len(result["choices"]) > 0:
                return result["choices"][0]["message"]["content"].strip()
        else:
            st.error(f"Groq API error: {response.status_code} - {response.text}")
        
        return None
    
    def _call_together(self, user_message: str, context_prompt: str, config: Dict, api_key: str) -> Optional[str]:
        """Call Together AI API"""
        headers = config["headers"](api_key)
        
        payload = {
            "model": config["models"][0],
            "messages": [
                {"role": "system", "content": context_prompt},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 1000,
            "temperature": 0.7,
            "top_p": 0.9,
            "stop": ["Human:", "User:"]
        }
        
        response = requests.post(config["base_url"], headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            if "choices" in result and len(result["choices"]) > 0:
                return result["choices"][0]["message"]["content"].strip()
        else:
            st.error(f"Together AI API error: {response.status_code} - {response.text}")
        
        return None
    
    def test_api_connection(self, provider: str, api_key: str) -> bool:
        """Test API connection with a simple request"""
        if not api_key:
            return False
        
        test_message = "Hello, please respond with 'API connection successful'"
        test_context = "You are a helpful assistant. Respond exactly as requested."
        
        response = self.get_ai_response(test_message, test_context, provider, api_key)
        return response is not None and len(response) > 0
    
    def get_available_models(self, provider: str) -> list:
        """Get available models for a provider"""
        if provider in self.api_configs:
            return self.api_configs[provider]["models"]
        return []
