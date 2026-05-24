# ============================================================================
# PLATFORM INTEGRATIONS - VAPI, Retell, Bland, ElevenLabs, Voiceflow
# ============================================================================

import aiohttp
import json
from typing import Dict

class VAPIClient:
    """VAPI Voice AI Integration"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.vapi.ai"
        self.headers = {"Authorization": f"Bearer {api_key}"}
    
    async def initiate_call(self, config: dict) -> dict:
        """Initiate outbound VAPI call"""
        payload = {
            "phoneNumber": config.get("phone_number"),
            "systemPrompt": "You are Daystar, an autonomous real estate acquisition agent...",
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/call",
                json=payload,
                headers=self.headers
            ) as response:
                return await response.json()

class RetellAIClient:
    """Retell AI Integration"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.retellai.com/v1"
        self.headers = {"Authorization": f"Bearer {api_key}"}
    
    async def initiate_call(self, config: dict) -> dict:
        """Initiate Retell AI call"""
        payload = {
            "agent_id": config.get("agent_id", "default"),
            "phone_number": config.get("phone_number"),
            "metadata": config.get("property_details", {}),
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/create-phone-call",
                json=payload,
                headers=self.headers
            ) as response:
                return await response.json()

class BlandAIClient:
    """Bland AI Mass Calling Integration"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.bland.ai"
        self.headers = {"Authorization": f"Bearer {api_key}"}
    
    async def initiate_call(self, config: dict) -> dict:
        """Initiate Bland AI call"""
        payload = {
            "phone_number": config.get("phone_number"),
            "task": "Daystar acquisition discovery call",
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/calls",
                json=payload,
                headers=self.headers
            ) as response:
                return await response.json()

class ElevenLabsClient:
    """ElevenLabs Voice Agent"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.elevenlabs.io"
        self.headers = {"xi-api-key": api_key}
    
    async def create_voice_agent(self, config: dict) -> dict:
        """Create voice agent with custom voice"""
        payload = {
            "agent_name": "Daystar Voice Agent",
            "voice_id": config.get("voice_id", "default"),
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.base_url}/agents",
                json=payload,
                headers=self.headers
            ) as response:
                return await response.json()
