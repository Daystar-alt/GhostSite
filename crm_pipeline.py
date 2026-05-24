# ============================================================================
# ACQUISITION PIPELINE - Multi-Stage Deal Management
# ============================================================================

from enum import Enum
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List

class PipelineStage(Enum):
    PROSPECT = "prospect"
    DISCOVERED = "discovered"
    QUALIFIED = "qualified"
    NEGOTIATING = "negotiating"
    OFFER_ACCEPTED = "offer_accepted"
    UNDER_CONTRACT = "under_contract"
    CLOSING = "closing"
    CLOSED = "closed"
    LOST = "lost"

@dataclass
class Deal:
    contact_id: str
    seller_name: str
    property_address: str
    property_type: str
    asking_price: float
    our_offer: float
    seller_archetype: str
    stage: PipelineStage
    created_at: datetime
    last_activity: datetime
    conversation_history: list
    objections: list
    next_action: str

class AcquisitionPipeline:
    """Multi-stage acquisition pipeline"""
    
    def __init__(self, ghl_client):
        self.ghl = ghl_client
        self.deals: Dict[str, Deal] = {}
    
    async def add_deal(self, deal: Deal) -> Dict:
        """Add deal to pipeline"""
        self.deals[deal.contact_id] = deal
        await self.ghl.move_contact_in_pipeline(deal.contact_id, deal.stage.value)
        return {"status": "added", "deal_id": deal.contact_id}
    
    async def advance_deal(self, contact_id: str, next_stage: PipelineStage) -> Dict:
        """Advance deal to next stage"""
        if contact_id not in self.deals:
            return {"error": "Deal not found"}
        
        deal = self.deals[contact_id]
        deal.stage = next_stage
        deal.last_activity = datetime.now()
        await self.ghl.move_contact_in_pipeline(contact_id, next_stage.value)
        return {"status": "advanced", "new_stage": next_stage.value}
    
    async def get_pipeline_overview(self) -> Dict:
        """Get overview of all deals by stage"""
        overview = {stage: [] for stage in PipelineStage}
        for deal_id, deal in self.deals.items():
            overview[deal.stage].append({
                "seller": deal.seller_name,
                "property": deal.property_address,
                "asking": deal.asking_price,
                "offer": deal.our_offer,
            })
        return overview
    
    async def get_deal_details(self, contact_id: str) -> Dict:
        """Get detailed view of specific deal"""
        if contact_id not in self.deals:
            return {"error": "Deal not found"}
        
        deal = self.deals[contact_id]
        return {
            "seller": deal.seller_name,
            "property": deal.property_address,
            "stage": deal.stage.value,
            "asking_price": deal.asking_price,
            "our_offer": deal.our_offer,
            "discount": deal.asking_price - deal.our_offer,
        }
