# 🚀 DAYSTAR AUTONOMOUS WHOLESALE ACQUISITIONS FRAMEWORK

Complete AI-powered autonomous real estate acquisition system using seller psychology, ethical persuasion, multi-agent orchestration, and OpenClaw integration.

## ✨ What's Inside

### 🧠 Core Psychology Engines
- **8 Seller Archetypes** with emotional mapping & urgency scoring
- **5-Question Discovery Engine** (motive-based, not cold-caller scripts)
- **6-Lever Ethical Persuasion Framework**
- **3-Round Negotiation Engine** with MAO formulas
- **10 Common Objections** with AARA framework
- **Real-Time Emotional Intelligence** detection
- **Humanization Behaviors** for genuine trust-building

### 🤖 Platform Integrations
- ✅ **VAPI** - Voice AI for outbound calls
- ✅ **Retell AI** - Conversational AI with webhooks
- ✅ **Bland AI** - Mass calling
- ✅ **ElevenLabs** - Custom voice cloning
- ✅ **Voiceflow** - No-code automation
- ✅ **LangGraph** - Multi-agent orchestration
- ✅ **GoHighLevel** - CRM + AI employee
- ✅ **OpenClaw** - Autonomous agent deployment

### 🎯 Key Features
- Multi-agent autonomous acquisitions (25-50+ simultaneous agents)
- CRM-integrated pipeline with real-time tracking
- Personal follow-up sequences (not automated drip campaigns)
- **Telegram real-time notifications** (with bot token pre-configured)
- Stalled deal detection and remediation
- Complete deal analytics

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/Daystar-alt/GhostSite.git
cd GhostSite
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
cp .env.example .env
# Edit .env with your API keys
```

### 4. Run Framework
```bash
python main.py
```

## 📋 Configuration

### Telegram Setup (Pre-Configured)
Your Telegram bot token is already set:
```
TELEGRAM_BOT_TOKEN=8907909013:AAGfdur0PxBkLQfA7yfWC98QuJiFZqmtZ9g
```

Just add your chat ID to `.env`:
```bash
TELEGRAM_CHAT_ID=your_telegram_user_id
```

Find your Telegram ID by:
1. Message @userinfobot on Telegram
2. Copy the "You" ID number
3. Paste into .env

## 💻 Usage Examples

### Deploy Autonomous Agents
```python
from main import DaystarFramework
import asyncio

async def run():
    framework = DaystarFramework(config)
    
    # Deploy 10 autonomous agents
    sellers = [
        {"name": "John Smith", "phone": "555-0001", "archetype": "DISTRESSED_MOTIVATED"},
        {"name": "Sarah Jones", "phone": "555-0002", "archetype": "STRATEGIC_INVESTOR"},
        # ... more sellers
    ]
    
    agents = await framework.deploy_autonomous_agents(sellers, num_agents=10)
    
    # Monitor all agents
    status = await framework.monitor_all_agents()
    print(f"Active agents: {status['running']}/{status['total_agents']}")

asyncio.run(run())
```

### Get Real-Time Notifications
```python
# When a deal is updated, you'll get Telegram notifications:
# 🔷 DEAL UPDATE 🔷
# Seller: John Smith
# Property: 123 Main St
# Asking: $300,000
# Offer: $180,000
# Status: ✅ Negotiating
```

## 📊 Seller Archetypes

1. **Distressed & Motivated** (Urgency: 85/100) - Need speed & certainty
2. **Strategic Investor** (Urgency: 55/100) - Need data & ROI clarity
3. **Inherited Property** (Urgency: 60/100) - Need empathy & clarity
4. **Tired Landlord** (Urgency: 70/100) - Need burden relief
5. **Business Owner Liquidating** (Urgency: 65/100) - Need capital redeployment
6. **Downsizer/Retiree** (Urgency: 50/100) - Need stability & attention
7. **Developer/Hodler** (Urgency: 45/100) - Need market thesis respect
8. **Corporate Real Estate** (Urgency: 40/100) - Need process & documentation

## 🎓 AARA Objection Framework

**A**cknowledge → **A**lign → **R**eframe → **A**dvance

```
Objection: "Your price is too low"

ACKNOWLEDGE: "I totally get it. You want fair market value."
ALIGN: "I'm not looking to steal property. I'm looking for wins for both sides."
REFRAME: "Traditional sale costs 8-10% in fees. My offer saves you that while giving certainty."
ADVANCE: "What matters most—the number on the check, or certainty of closing fast?"
```

## 💰 MAO (Maximum Acceptable Offer) Formulas

- **Single Family Fix-and-Flip**: `(ARV × 0.70) - Rehab Cost`
- **Multifamily Buy-and-Hold**: `Annual NOI ÷ 0.05` (5% cap rate)
- **Land Development**: `ARV × 0.45` (development potential)

## 📈 Scale Roadmap

### Phase 1: Foundation (Weeks 1-2)
- Deploy 1-3 agents
- 2-5 calls/day
- Focus: agent tuning
- Cost: $50-100/week

### Phase 2: Expansion (Weeks 3-4)
- Deploy 5-10 agents
- 25-50 calls/day
- Add follow-up automation
- Cost: $200-300/week

### Phase 3: Scaling (Months 2-3)
- Deploy 15-25 agents
- 100-150 calls/day
- Predictive lead scoring
- Cost: $500-800/week

### Phase 4: Enterprise (Months 3+)
- Deploy 25-50 agents
- 200+ calls/day
- Full automation
- Revenue: $3-8K+/month
- Cost: $1000-1500/week

## 🔐 Ethical Guidelines

✅ **DO:**
- Give genuine insights
- Admit when you don't know
- Share relevant past failures
- Be transparent about incentives
- Keep small promises

❌ **DON'T:**
- Use artificial scarcity
- Fake testimonials
- Hide incentives
- Apply pressure tactics
- Misrepresent data

## 📞 Support

1. Check README thoroughly
2. Review example scripts
3. Open an issue on GitHub

## 📄 License

Proprietary - Daystar Acquisitions Framework

---

**Built with psychology, ethics, and OpenClaw automation.** Ready to acquire at scale.
