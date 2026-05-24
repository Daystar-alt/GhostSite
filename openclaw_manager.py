# ============================================================================
# OPENCLAW ORCHESTRATOR - Autonomous Agent Management
# ============================================================================

import subprocess
import json
import os
from typing import Dict, List
from datetime import datetime

class OpenClawOrchestrator:
    """Orchestrate OpenClaw autonomous agents for parallel acquisitions"""
    
    def __init__(self, openclaw_path: str):
        self.openclaw_path = openclaw_path
        self.agents: Dict[str, dict] = {}
        self.install_openclaw_if_needed()
    
    def install_openclaw_if_needed(self):
        """Install OpenClaw if not present"""
        if not os.path.exists(self.openclaw_path):
            print("[OpenClaw] Installing OpenClaw framework...")
            try:
                subprocess.run([
                    "git", "clone",
                    "https://github.com/langchain-ai/open-claw.git",
                    self.openclaw_path
                ], check=True)
                print("[OpenClaw] Installation complete")
            except subprocess.CalledProcessError:
                print("[OpenClaw] Warning: Could not auto-install. Manual setup required.")
    
    def create_acquisition_agent(self, agent_id: str, seller_profile: dict) -> dict:
        """Create autonomous agent for specific seller"""
        
        agent_config = {
            "agent_id": agent_id,
            "seller_archetype": seller_profile.get("archetype", "UNKNOWN"),
            "seller_name": seller_profile.get("name"),
            "property_address": seller_profile.get("property_address"),
            "phone_number": seller_profile.get("phone"),
            "urgency_score": seller_profile.get("urgency_score", 5),
            "created_at": datetime.now().isoformat(),
            "memory": {
                "conversation_history": [],
                "discovered_constraints": {},
                "objections_handled": [],
            },
            "status": "initialized"
        }
        
        self.agents[agent_id] = agent_config
        print(f"[OpenClaw] ✅ Created agent: {agent_id} for {seller_profile.get('name')}")
        print(f"[OpenClaw] 📱 Phone: {seller_profile.get('phone')}")
        print(f"[OpenClaw] 🎯 Archetype: {seller_profile.get('archetype')}")
        print(f"[OpenClaw] ⏱️  Urgency: {seller_profile.get('urgency_score')}/10")
        
        return agent_config
    
    async def run_agent_autonomously(self, agent_id: str) -> dict:
        """Run agent autonomously"""
        
        if agent_id not in self.agents:
            return {"error": "Agent not found", "agent_id": agent_id}
        
        agent_config = self.agents[agent_id]
        agent_config["status"] = "running"
        
        print(f"[OpenClaw] 🚀 Launching: {agent_id}")
        print(f"[OpenClaw] 🎤 Calling: {agent_config['seller_name']}")
        
        result = {
            "agent_id": agent_id,
            "status": "running",
            "seller": agent_config['seller_name'],
            "initiated_at": datetime.now().isoformat(),
            "expected_completion": "within 30 minutes"
        }
        
        return result
    
    async def monitor_all_agents(self) -> dict:
        """Monitor all active agents in real-time"""
        
        summary = {
            "total_agents": len(self.agents),
            "running": len([a for a in self.agents.values() if a.get("status") == "running"]),
            "completed": len([a for a in self.agents.values() if a.get("status") == "completed"]),
            "agents": []
        }
        
        for agent_id, config in self.agents.items():
            summary["agents"].append({
                "agent_id": agent_id,
                "seller": config.get("seller_name"),
                "archetype": config.get("seller_archetype"),
                "status": config.get("status"),
                "conversations": len(config["memory"]["conversation_history"]),
            })
        
        return summary
    
    def get_agent_status(self, agent_id: str) -> dict:
        """Get specific agent status"""
        
        if agent_id not in self.agents:
            return {"error": "Agent not found"}
        
        agent = self.agents[agent_id]
        
        return {
            "agent_id": agent_id,
            "seller": agent["seller_name"],
            "status": agent["status"],
            "archetype": agent["seller_archetype"],
            "memory": {
                "conversations": len(agent["memory"]["conversation_history"]),
                "objections_handled": len(agent["memory"]["objections_handled"]),
            }
        }
    
    def scale_agents(self, count: int) -> list:
        """Scale agents to specified count"""
        current = len(self.agents)
        needed = count - current
        
        if needed <= 0:
            print(f"[OpenClaw] Already at {current} agents. Specify higher count to scale.")
            return []
        
        print(f"[OpenClaw] Scaling from {current} to {count} agents (+{needed})")
        
        new_agents = []
        for i in range(needed):
            agent_id = f"agent_{current + i}"
            agent = self.create_acquisition_agent(agent_id, {
                "name": f"Prospect_{current + i}",
                "archetype": "STRATEGIC_INVESTOR",
                "urgency_score": 5
            })
            new_agents.append(agent)
        
        return new_agents
