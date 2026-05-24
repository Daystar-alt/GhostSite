# ============================================================================
# DAYSTAR CORE: SELLER PSYCHOLOGY, SCRIPTS, NEGOTIATION, OBJECTIONS
# ============================================================================

class SellerArchetype:
    """8 distinct seller personality types with psychological profiles"""
    
    ARCHETYPES = {
        "DISTRESSED_MOTIVATED": {
            "name": "Distressed & Motivated",
            "urgency_baseline": 85,
            "primary_emotions": ["fear", "desperation", "relief-seeking"],
            "key_motivators": ["speed", "certainty", "no-contingencies"],
            "pain_triggers": ["foreclosure timeline", "debt burden", "family stress"],
            "trust_builders": ["transparent timeline", "proof of funds", "past deals"],
            "objection_frequency": {"price": 0.4, "timeline": 0.3, "contingencies": 0.3},
            "communication_style": "Direct, urgent, emotional",
            "optimal_approach": "Lead with urgency validation + speed certainty",
        },
        "STRATEGIC_INVESTOR": {
            "name": "Strategic Real Estate Investor",
            "urgency_baseline": 55,
            "primary_emotions": ["curiosity", "confidence", "calculation"],
            "key_motivators": ["ROI clarity", "portfolio balance", "market timing"],
            "pain_triggers": ["capital sitting idle", "portfolio concentration", "opportunity cost"],
            "trust_builders": ["data-driven analysis", "comparable deals", "market thesis"],
            "objection_frequency": {"price": 0.5, "timeline": 0.2, "contingencies": 0.3},
            "communication_style": "Analytical, methodical, metric-focused",
            "optimal_approach": "Lead with numbers + market opportunity thesis",
        },
        "INHERITED_PROPERTY": {
            "name": "Inherited Property Owner",
            "urgency_baseline": 60,
            "primary_emotions": ["guilt", "confusion", "relief-seeking"],
            "key_motivators": ["simplicity", "fairness", "no-responsibility"],
            "pain_triggers": ["property maintenance burden", "tax liability", "family complexity"],
            "trust_builders": ["emotional validation", "process clarity", "no-surprises"],
            "objection_frequency": {"price": 0.3, "timeline": 0.2, "contingencies": 0.5},
            "communication_style": "Gentle, educational, reassuring",
            "optimal_approach": "Lead with empathy + complete clarity on process",
        },
        "LANDLORD_TIRED": {
            "name": "Tired Landlord",
            "urgency_baseline": 70,
            "primary_emotions": ["exhaustion", "frustration", "resignation"],
            "key_motivators": ["simplicity", "no-tenants", "passive income conversion"],
            "pain_triggers": ["tenant problems", "maintenance calls", "vacancy periods"],
            "trust_builders": ["proof of professionalism", "rental market data", "peace-of-mind"],
            "objection_frequency": {"price": 0.4, "timeline": 0.3, "contingencies": 0.3},
            "communication_style": "Empathetic, action-oriented, problem-solving",
            "optimal_approach": "Lead with pain validation + burden removal promise",
        },
        "BUSINESS_OWNER_LIQUIDATING": {
            "name": "Business Owner Liquidating",
            "urgency_baseline": 65,
            "primary_emotions": ["ambition", "stress", "transition-anxiety"],
            "key_motivators": ["capital redeployment", "liquidity", "tax efficiency"],
            "pain_triggers": ["business cash flow demands", "opportunity cost", "tax burden"],
            "trust_builders": ["business-minded perspective", "tax knowledge", "exit strategy support"],
            "objection_frequency": {"price": 0.45, "timeline": 0.25, "contingencies": 0.3},
            "communication_style": "Professional, strategic, future-focused",
            "optimal_approach": "Lead with capital redeployment strategy + tax positioning",
        },
        "DOWNSIZER_RETIREE": {
            "name": "Downsizer / Retiree",
            "urgency_baseline": 50,
            "primary_emotions": ["nostalgia", "security-seeking", "simplicity-desire"],
            "key_motivators": ["steady income", "property simplification", "legacy clarity"],
            "pain_triggers": ["maintenance burden", "property taxes", "life stage transition"],
            "trust_builders": ["long-term relationship", "stability promise", "personal connection"],
            "objection_frequency": {"price": 0.3, "timeline": 0.4, "contingencies": 0.3},
            "communication_style": "Patient, respectful, relationship-focused",
            "optimal_approach": "Lead with stability + personalized attention",
        },
        "DEVELOPER_HODLER": {
            "name": "Developer / Land Hodler",
            "urgency_baseline": 45,
            "primary_emotions": ["conviction", "patience", "strategic-thinking"],
            "key_motivators": ["appreciation potential", "long-game strategy", "portfolio diversity"],
            "pain_triggers": ["capital locked up", "opportunity elsewhere", "market timing"],
            "trust_builders": ["market thesis respect", "development understanding", "future upside"],
            "objection_frequency": {"price": 0.6, "timeline": 0.2, "contingencies": 0.2},
            "communication_style": "Visionary, strategic, patient",
            "optimal_approach": "Lead with market thesis + mutual upside potential",
        },
        "CORPORATE_REAL_ESTATE": {
            "name": "Corporate Real Estate Division",
            "urgency_baseline": 40,
            "primary_emotions": ["process-driven", "risk-averse", "approval-seeking"],
            "key_motivators": ["procedure compliance", "documented ROI", "fiduciary responsibility"],
            "pain_triggers": ["balance sheet optimization", "asset efficiency", "portfolio review cycles"],
            "trust_builders": ["institutional credibility", "documentation", "legal clarity"],
            "objection_frequency": {"price": 0.35, "timeline": 0.4, "contingencies": 0.25},
            "communication_style": "Formal, documented, committee-aware",
            "optimal_approach": "Lead with institutional credibility + documented process",
        }
    }

    @staticmethod
    def identify_archetype(discovery_responses: dict) -> tuple:
        """AI-powered archetype identification from discovery questions"""
        scoring = {}
        
        for archetype_key, archetype_data in SellerArchetype.ARCHETYPES.items():
            score = 0
            
            if "motivation" in discovery_responses:
                if discovery_responses["motivation"] in archetype_data["key_motivators"]:
                    score += 30
                if any(pain in discovery_responses.get("pain_points", "") 
                       for pain in archetype_data["pain_triggers"]):
                    score += 25
            
            if "timeline" in discovery_responses:
                score += (discovery_responses.get("timeline_urgency", 0) * 0.3)
            
            scoring[archetype_key] = score
        
        top_archetype = max(scoring, key=scoring.get)
        confidence = min(scoring[top_archetype] / 100, 1.0)
        
        return top_archetype, confidence, scoring


class MotiveBasedDiscovery:
    """5-question discovery system based on seller psychology"""
    
    DISCOVERY_SEQUENCE = [
        {
            "question_type": "SITUATION_MAPPING",
            "question": "Walk me through your situation with this property right now. What's the main thing on your plate with it?",
            "purpose": "Identify primary pain point and emotional state",
        },
        {
            "question_type": "MOTIVE_REVEAL",
            "question": "If we could make this property situation completely disappear today, what would that free you up to focus on instead?",
            "purpose": "Uncover true underlying motive",
        },
        {
            "question_type": "CONSTRAINT_DISCOVERY",
            "question": "What constraints are non-negotiable for you? (timeline, price range, how you want to be treated)",
            "purpose": "Identify hard stops vs. soft objections",
        },
        {
            "question_type": "TRUST_BUILDER",
            "question": "What would need to be true for you to feel confident moving forward with someone on this?",
            "purpose": "Identify exactly what builds trust",
        },
        {
            "question_type": "URGENCY_CALIBRATION",
            "question": "On a scale of 1-10, where 1 is 'nice to solve' and 10 is 'needs solving ASAP', where are you?",
            "purpose": "Get explicit urgency score for negotiation",
        }
    ]
    
    @staticmethod
    def generate_personalized_discovery(archetype: str) -> list:
        """Generate discovery pathway specific to identified archetype"""
        personalization_map = {
            "DISTRESSED_MOTIVATED": [0, 2, 4, 1, 3],
            "STRATEGIC_INVESTOR": [1, 2, 0, 4, 3],
            "INHERITED_PROPERTY": [3, 1, 2, 0, 4],
            "LANDLORD_TIRED": [0, 1, 3, 2, 4],
            "BUSINESS_OWNER_LIQUIDATING": [1, 0, 2, 4, 3],
            "DOWNSIZER_RETIREE": [3, 1, 0, 2, 4],
            "DEVELOPER_HODLER": [1, 2, 0, 4, 3],
            "CORPORATE_REAL_ESTATE": [2, 0, 3, 4, 1],
        }
        
        order = personalization_map.get(archetype, [0, 1, 2, 3, 4])
        return [MotiveBasedDiscovery.DISCOVERY_SEQUENCE[i] for i in order]


class EthicalPersuasion:
    """6 evidence-based persuasion levers"""
    
    PERSUASION_LEVERS = {
        "RECIPROCITY": {
            "principle": "People feel obligated to return favors",
            "language_patterns": [
                "I want to help you understand what's actually happening in your market...",
                "Most sellers don't know this, but I'm going to share it with you anyway...",
            ],
        },
        "SOCIAL_PROOF": {
            "principle": "People trust what others like them have done",
            "language_patterns": [
                "Other investors/sellers in your situation typically see...",
                "The pattern we've found with similar properties is...",
            ],
        },
        "REAL_SCARCITY": {
            "principle": "Opportunities with genuine limits feel more valuable",
            "language_patterns": [
                "My capital this quarter is allocated for specific deal types...",
                "Market inventory is down significantly, which means...",
            ],
        },
        "AUTHORITY_THROUGH_TRANSPARENCY": {
            "principle": "Honest expertise is more powerful than fluff",
            "language_patterns": [
                "Based on 200+ deals in this area, here's what typically happens...",
                "I don't have perfect data on that, but here's what the range typically is...",
            ],
        },
        "MICRO_YES_LADDER": {
            "principle": "Small agreements create momentum toward larger ones",
            "language_patterns": [
                "So just to confirm—your biggest concern is timeline, correct?",
                "If I could solve that, would the deal move forward?",
            ],
        },
        "GENUINE_LIKABILITY": {
            "principle": "People buy from people they like and trust",
            "language_patterns": [
                "That's a situation I've seen before, and it's harder than people realize...",
                "I genuinely think you're in a better position than you believe...",
            ],
        }
    }
    
    @staticmethod
    def apply_lever_sequence(archetype: str, current_stage: str) -> list:
        """Sequence persuasion levers by archetype"""
        sequences = {
            "DISTRESSED_MOTIVATED": {
                "discovery": ["RECIPROCITY", "REAL_SCARCITY", "AUTHORITY_THROUGH_TRANSPARENCY"],
                "negotiation": ["MICRO_YES_LADDER", "REAL_SCARCITY", "GENUINE_LIKABILITY"],
            },
            "STRATEGIC_INVESTOR": {
                "discovery": ["AUTHORITY_THROUGH_TRANSPARENCY", "SOCIAL_PROOF", "RECIPROCITY"],
                "negotiation": ["REAL_SCARCITY", "AUTHORITY_THROUGH_TRANSPARENCY", "MICRO_YES_LADDER"],
            },
        }
        
        return sequences.get(archetype, {}).get(current_stage, ["GENUINE_LIKABILITY"])


class NegotiationEngine:
    """3-round negotiation psychology with MAO formulas"""
    
    def __init__(self, property_type: str, arv: float, rehab_cost: float):
        self.property_type = property_type
        self.arv = arv
        self.rehab_cost = rehab_cost
        self.mao = self.calculate_mao()
    
    def calculate_mao(self) -> dict:
        """Calculate Maximum Acceptable Offer"""
        
        if self.property_type == "SINGLE_FAMILY":
            conservative_mao = (self.arv * 0.70) - self.rehab_cost
            distressed_mao = (self.arv * 0.60) - self.rehab_cost
            
            return {
                "CONSERVATIVE": conservative_mao,
                "DISTRESSED": distressed_mao,
                "RANGE": (distressed_mao, conservative_mao)
            }
        
        elif self.property_type == "MULTI_FAMILY":
            annual_noi = self.arv * 0.05
            cap_mao = annual_noi / 0.05
            
            return {
                "CAP_RATE": cap_mao,
                "RANGE": (cap_mao * 0.85, cap_mao * 1.05)
            }
        
        elif self.property_type == "LAND":
            land_mao = self.arv * 0.45
            
            return {
                "DEVELOPMENT_POTENTIAL": land_mao,
                "RANGE": (self.arv * 0.40, self.arv * 0.50)
            }
        
        else:
            return {"RANGE": (0, self.arv * 0.70)}
    
    @staticmethod
    def negotiation_response_handler(seller_counteroffer: float, mao: dict, round_num: int) -> dict:
        """Handle seller counteroffers strategically"""
        
        acceptable_low = mao["RANGE"][0]
        acceptable_high = mao["RANGE"][1]
        
        if seller_counteroffer > acceptable_high:
            response_type = "WALKAWAY"
            message = f"I appreciate the counter. That's above where my numbers work."
        
        elif seller_counteroffer > acceptable_high * 0.95:
            response_type = "FINAL_COUNTER"
            counter_offer = acceptable_high
            message = f"You're close. I can go to ${counter_offer:,.0f}. That's my max."
        
        else:
            response_type = "ACCEPT"
            message = "Your number works. Let's move forward."
        
        return {
            "response_type": response_type,
            "message": message,
            "counter_offer": counter_offer if response_type == "FINAL_COUNTER" else None,
            "round": round_num,
        }


class ObjectionHandler:
    """10 common objections with AARA framework"""
    
    OBJECTIONS = {
        "PRICE_TOO_LOW": {
            "hidden_question": "Am I getting a fair deal?",
            "aara_framework": {
                "ACKNOWLEDGE": "I totally get it. You want fair market value.",
                "ALIGN": "I'm not looking to steal property. I'm looking for wins for both sides.",
                "REFRAME": "Here's what I see: traditional sale costs 8-10% in agent fees. My offer saves you that while giving certainty.",
                "ADVANCE": "What matters most—the number on the check, or certainty of closing fast?",
            }
        },
        "WANT_TO_LIST_ON_MLS": {
            "hidden_question": "Am I missing out on more money?",
            "aara_framework": {
                "ACKNOWLEDGE": "That's a completely legitimate approach.",
                "ALIGN": "I actually WANT you to know what the market will pay.",
                "REFRAME": "MLS listings average 60-90 days, 8-10% commission, inspection risks. Net difference?",
                "ADVANCE": "My offer is good for 7 days. List if you want. Call me back if better offers don't materialize.",
            }
        },
        "NEED_HIGHER_PRICE": {
            "hidden_question": "Will this money solve my underlying problem?",
            "aara_framework": {
                "ACKNOWLEDGE": "It sounds like you need to hit that number.",
                "ALIGN": "I'm not in the business of leaving money on the table.",
                "REFRAME": "Is it specifically that dollar amount, or is it solving the problem that amount would solve?",
                "ADVANCE": "What would I need to do to bridge that gap?",
            }
        },
        "WANT_RETAIL_BUYER": {
            "hidden_question": "Will I feel bad about who ends up with this property?",
            "aara_framework": {
                "ACKNOWLEDGE": "I get that. There's something meaningful about a family making this their home.",
                "ALIGN": "I usually improve properties and sell them to families. Same outcome.",
                "REFRAME": "You sell to me (certainty), I improve it, then it ends up with a family in better condition.",
                "ADVANCE": "What if I committed to improving it and selling to an owner-occupant within 6 months?",
            }
        },
        "FAMILY_WANTS_DIFFERENT_PRICE": {
            "hidden_question": "Who actually has the decision power here?",
            "aara_framework": {
                "ACKNOWLEDGE": "Family input is important.",
                "ALIGN": "I want to work with your family, not against them.",
                "REFRAME": "Is everyone aware of what MLS listing actually costs and the risks?",
                "ADVANCE": "I'm happy to have a call with your family. I'll show everyone the analysis.",
            }
        },
        "TIMELINE_NOT_URGENT": {
            "hidden_question": "What happens if my situation changes?",
            "aara_framework": {
                "ACKNOWLEDGE": "That puts you in a good position.",
                "ALIGN": "I'm not pushing you to rush. But opportunity costs matter even when not desperate.",
                "REFRAME": "If stable now, capturing my price with zero risk means you've locked in certainty.",
                "ADVANCE": "I'll hold my offer for 60 days. You test the market. No pressure.",
            }
        },
    }
    
    @staticmethod
    def handle_objection(objection_type: str, seller_response: str = None) -> dict:
        """Main objection handling"""
        
        if objection_type not in ObjectionHandler.OBJECTIONS:
            return {"error": "Objection type not recognized"}
        
        objection_data = ObjectionHandler.OBJECTIONS[objection_type]
        
        return {
            "objection_type": objection_type,
            "hidden_question": objection_data["hidden_question"],
            "aara_framework": objection_data["aara_framework"],
            "recommended_approach": objection_data["aara_framework"]["ACKNOWLEDGE"],
        }


class EmotionalIntelligence:
    """Real-time emotional state detection"""
    
    EMOTIONAL_STATES = {
        "DISTRESSED": {
            "markers": ["urgent", "quick", "desperate", "timeline"],
            "response": "Calm confidence + path clarity",
        },
        "SKEPTICAL": {
            "markers": ["but", "prove it", "not sure", "however"],
            "response": "Data + transparency + proof",
        },
        "DEFENSIVE": {
            "markers": ["you don't understand", "that doesn't work"],
            "response": "Validate + acknowledge + reframe",
        },
        "CURIOUS": {
            "markers": ["how", "what if", "tell me", "interested"],
            "response": "Educational + detailed",
        },
    }
    
    @staticmethod
    def detect_emotional_state(seller_speech: str) -> str:
        """Detect emotional state from language"""
        
        for emotion, data in EmotionalIntelligence.EMOTIONAL_STATES.items():
            for marker in data["markers"]:
                if marker.lower() in seller_speech.lower():
                    return emotion
        
        return "NEUTRAL"
