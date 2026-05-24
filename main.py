# ============================================================================
# DAYSTAR AUTONOMOUS WHOLESALE ACQUISITIONS FRAMEWORK
# Complete Implementation with OpenClaw Integration
# ============================================================================

import asyncio
import logging
from datetime import datetime
from daystar_core import (
    SellerArchetype,
    MotiveBasedDiscovery,
    EthicalPersuasion,
    NegotiationEngine,
    ObjectionHandler,
    HumanizationBehaviors,
    EmotionalIntelligence,
)
from platform_integrations import VAPIClient, RetellAIClient, BlandAIClient
from langgraph_agent import DaystarLangGraphAgent
from openclaw_manager import OpenClawOrchestrator
from ghl_integration import GoHighLevelClient
from crm_pipeline import AcquisitionPipeline
from telegram_webhook import TelegramNotifier

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DaystarFramework:
    """Main framework orchestrator"""
    
    def __init__(self, config: dict):
        self.config = config
        self.vapi = VAPIClient(config.get("vapi_api_key"))
        self.retell = RetellAIClient(config.get("retell_api_key"))
        self.bland = BlandAIClient(config.get("bland_api_key"))
        self.ghl = GoHighLevelClient(config.get("ghl_api_key"))
        self.openclaw = OpenClawOrchestrator(config.get("openclaw_path", "./openclaw"))
        self.agent_graph = DaystarLangGraphAgent.build_graph()
        self.pipeline = AcquisitionPipeline(self.ghl)
        self.telegram = TelegramNotifier(
            config.get("telegram_bot_token"),
            config.get("telegram_chat_id")
        )
    
    async def start_vapi_agent(self, phone_number: str, property_address: str):
        """Start VAPI voice agent for outbound acquisition call"""
        logger.info(f"Starting VAPI agent for {phone_number}")
        
        call_config = {
            "phone_number": phone_number,
            "property_address": property_address,
        }
        
        call_result = await self.vapi.initiate_call(call_config)
        await self.telegram.send_deal_update({
            "seller_name": "Prospect",
            "property_address": property_address,
            "asking_price": 0,
            "offer": 0,
            "archetype": "PENDING",
            "stage": "initial_contact",
            "status": "Call initiated via VAPI"
        })
        return call_result
    
    async def start_retell_agent(self, phone_number: str, property_details: dict):
        """Start Retell AI agent with GHL webhook mapping"""
        logger.info(f"Starting Retell agent for {phone_number}")
        
        call_config = {
            "phone_number": phone_number,
            "property_details": property_details,
            "webhook_url": self.config.get("ghl_webhook_url"),
        }
        
        call_result = await self.retell.initiate_call(call_config)
        return call_result
    
    async def process_discovery(self, seller_responses: dict) -> dict:
        """Process discovery and identify seller archetype"""
        archetype, confidence, scoring = SellerArchetype.identify_archetype(seller_responses)
        
        logger.info(f"Identified archetype: {archetype} ({confidence:.0%} confidence)")
        
        return {
            "archetype": archetype,
            "confidence": confidence,
            "scoring": scoring,
            "recommended_strategy": self._get_strategy(archetype)
        }
    
    async def generate_offer(self, property_data: dict, archetype: str) -> dict:
        """Generate offer using MAO calculation"""
        arv = property_data.get("estimated_arv", 0)
        rehab_cost = property_data.get("estimated_rehab", 0)
        property_type = property_data.get("property_type", "SINGLE_FAMILY")
        
        negotiation = NegotiationEngine(property_type, arv, rehab_cost)
        mao = negotiation.mao
        
        offer_price = mao.get("CONSERVATIVE", 0)
        
        logger.info(f"Generated offer: ${offer_price:,.0f}")
        
        return {
            "offer_price": offer_price,
            "mao_range": mao.get("RANGE"),
            "justification": self._build_offer_justification(property_data, mao),
        }
    
    async def handle_objection(self, objection_type: str, seller_response: str) -> dict:
        """Handle seller objection with AARA framework"""
        handler_response = ObjectionHandler.handle_objection(objection_type, seller_response)
        
        logger.info(f"Handling objection: {objection_type}")
        
        await self.telegram.send_objection_alert({
            "seller_name": "Current Seller",
            "objection_type": objection_type,
            "recommended_response": handler_response.get("recommended_approach")
        })
        
        return handler_response
    
    async def run_negotiation(self, seller_counteroffer: float, mao: dict, round_num: int) -> dict:
        """Run negotiation round"""
        response = NegotiationEngine.negotiation_response_handler(seller_counteroffer, mao, round_num)
        
        logger.info(f"Negotiation round {round_num}: {response['response_type']}")
        
        return response
    
    async def deploy_autonomous_agents(self, seller_list: list, num_agents: int = 10):
        """Deploy autonomous agents for seller list"""
        logger.info(f"Deploying {num_agents} autonomous agents for {len(seller_list)} sellers")
        
        deployed = []
        for i in range(min(num_agents, len(seller_list))):
            seller = seller_list[i]
            agent = self.openclaw.create_acquisition_agent(f"agent_{i}", seller)
            deployed.append(agent)
            logger.info(f"Deployed agent_{i} for {seller.get('name')}")
        
        await self.telegram.send_deal_update({
            "seller_name": f"{num_agents} Agents",
            "property_address": "Multiple Properties",
            "asking_price": 0,
            "offer": 0,
            "archetype": "AUTONOMOUS",
            "stage": "deployed",
            "status": f"✅ {num_agents} agents now active"
        })
        
        return deployed
    
    async def monitor_all_agents(self) -> dict:
        """Monitor all active agents"""
        return await self.openclaw.monitor_all_agents()
    
    def _get_strategy(self, archetype: str) -> dict:
        """Get recommended strategy for archetype"""
        return {
            "persuasion_levers": EthicalPersuasion.apply_lever_sequence(archetype, "discovery"),
            "discovery_sequence": MotiveBasedDiscovery.generate_personalized_discovery(archetype),
        }
    
    def _build_offer_justification(self, property_data: dict, mao: dict) -> str:
        """Build data-driven offer justification"""
        return f"""
Offer Justification:
- After Repair Value: ${property_data.get('estimated_arv'):,.0f}
- Estimated Rehab: ${property_data.get('estimated_rehab'):,.0f}
- Your Net (after costs): ${mao.get('CONSERVATIVE'):,.0f}
- Timeline: 14 days to close
- Certainty: No contingencies, no appraisal risk
        """


if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    
    config = {
        "vapi_api_key": os.getenv("VAPI_API_KEY"),
        "retell_api_key": os.getenv("RETELL_API_KEY"),
        "bland_api_key": os.getenv("BLAND_API_KEY"),
        "ghl_api_key": os.getenv("GHL_API_KEY"),
        "openclaw_path": os.getenv("OPENCLAW_PATH", "./openclaw"),
        "telegram_bot_token": os.getenv("TELEGRAM_BOT_TOKEN"),
        "telegram_chat_id": os.getenv("TELEGRAM_CHAT_ID"),
    }
    
    framework = DaystarFramework(config)
    print("✅ Daystar Framework initialized successfully")
    print(f"🤖 OpenClaw path: {config['openclaw_path']}")
    print(f"📱 Telegram notifications: Enabled")
