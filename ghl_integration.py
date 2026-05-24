# ============================================================================
# GHL INTEGRATION - GoHighLevel CRM & AI Employee
# ============================================================================

import aiohttp
from typing import Dict, List

class GoHighLevelClient:
    """Integration with GoHighLevel CRM and AI Employee"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.gohighlevel.com/v1"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    async def create_contact(self, contact_data: dict) -> dict:
        """Create or update contact in GHL"""
        
        async with aiohttp.ClientSession() as session:
            payload = {
                "firstName": contact_data.get("first_name"),
                "lastName": contact_data.get("last_name"),
                "phone": contact_data.get("phone"),
                "email": contact_data.get("email"),
                "tags": contact_data.get("tags", []),
                "customFields": contact_data.get("custom_fields", {}),
            }
            
            async with session.post(
                f"{self.base_url}/contacts",
                json=payload,
                headers=self.headers
            ) as response:
                return await response.json()
    
    async def move_contact_in_pipeline(self, contact_id: str, pipeline_stage: str) -> dict:
        """Move contact to specific pipeline stage"""
        
        stage_mapping = {
            "prospect": "stage_1",
            "discovered": "stage_2",
            "qualified": "stage_3",
            "negotiating": "stage_4",
            "closing": "stage_5",
            "closed": "stage_6",
        }
        
        async with aiohttp.ClientSession() as session:
            payload = {"stageId": stage_mapping.get(pipeline_stage, "stage_1")}
            
            async with session.put(
                f"{self.base_url}/contacts/{contact_id}",
                json=payload,
                headers=self.headers
            ) as response:
                return await response.json()
    
    async def log_call(self, contact_id: str, call_data: dict) -> dict:
        """Log call to contact record"""
        
        async with aiohttp.ClientSession() as session:
            payload = {
                "type": "call",
                "duration": call_data.get("duration"),
                "notes": call_data.get("transcript"),
                "outcome": call_data.get("outcome"),
            }
            
            async with session.post(
                f"{self.base_url}/contacts/{contact_id}/notes",
                json=payload,
                headers=self.headers
            ) as response:
                return await response.json()
    
    async def get_pipeline_stats(self) -> dict:
        """Get acquisition pipeline statistics"""
        
        async with aiohttp.ClientSession() as session:
            async with session.get(
                f"{self.base_url}/pipelines/stats",
                headers=self.headers
            ) as response:
                return await response.json()
