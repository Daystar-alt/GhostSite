# ============================================================================
# TELEGRAM WEBHOOK - Real-Time Notifications
# ============================================================================

import aiohttp
from typing import Dict

class TelegramNotifier:
    """Send real-time deal updates to Telegram"""
    
    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.api_url = f"https://api.telegram.org/bot{bot_token}"
    
    async def send_deal_update(self, deal_data: Dict) -> bool:
        """Send deal update to Telegram"""
        
        message = f"""
🔷 **DEAL UPDATE** 🔷

Seller: {deal_data.get('seller_name')}
Property: {deal_data.get('property_address')}
Asking: ${deal_data.get('asking_price'):,.0f}
Offer: ${deal_data.get('offer'):,.0f}

Archetype: {deal_data.get('archetype')}
Stage: {deal_data.get('stage')}
Status: ✅ {deal_data.get('status')}
        """
        
        return await self._send_message(message)
    
    async def send_objection_alert(self, objection_data: Dict) -> bool:
        """Alert when objection raised"""
        
        message = f"""
⚠️  **OBJECTION RAISED** ⚠️

Seller: {objection_data.get('seller_name')}
Objection: {objection_data.get('objection_type')}
Response: {objection_data.get('recommended_response')}
        """
        
        return await self._send_message(message)
    
    async def send_deal_closed(self, deal_data: Dict) -> bool:
        """Celebrate deal closure"""
        
        message = f"""
🎉 **DEAL CLOSED!** 🎉

Seller: {deal_data.get('seller_name')}
Property: {deal_data.get('property_address')}
Final Price: ${deal_data.get('final_price'):,.0f}
        """
        
        return await self._send_message(message)
    
    async def _send_message(self, text: str) -> bool:
        """Send message to Telegram"""
        
        async with aiohttp.ClientSession() as session:
            payload = {
                "chat_id": self.chat_id,
                "text": text,
                "parse_mode": "Markdown"
            }
            
            try:
                async with session.post(
                    f"{self.api_url}/sendMessage",
                    json=payload
                ) as response:
                    result = await response.json()
                    return result.get("ok", False)
            except Exception as e:
                print(f"Telegram error: {e}")
                return False
