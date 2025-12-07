"""
Enhanced Credit Card Assistant with Semantic Search
Fixed: Local cache directory for model
"""

import os
import json
from datetime import datetime
from typing import Dict, Optional, List
from dataclasses import dataclass, field
from groq import Groq
import numpy as np
from sentence_transformers import SentenceTransformer
import logging

# Import from your actual files
from mock_api import MockAPIHandler

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Set custom cache directory
CACHE_DIR = os.path.join(os.path.dirname(__file__), '.model_cache')
os.makedirs(CACHE_DIR, exist_ok=True)
os.environ['TRANSFORMERS_CACHE'] = CACHE_DIR
os.environ['HF_HOME'] = CACHE_DIR

@dataclass
class UserContext:
    """User context for conversation"""
    user_id: str
    session_id: str
    user_type: str = "guest"
    channel: str = "web"
    conversation_history: list = field(default_factory=list)


class SemanticKnowledgeBase:
    """Knowledge base with semantic search capabilities"""
    
    def __init__(self, kb_path="knowledge_base.json"):
        # Load sentence transformer model for semantic search
        logger.info("Loading semantic search model...")
        try:
            # Try to load with custom cache directory
            self.model = SentenceTransformer('all-MiniLM-L6-v2', cache_folder=CACHE_DIR)
        except Exception as e:
            logger.warning(f"Could not load semantic model: {e}")
            logger.info("Falling back to keyword-based search...")
            self.model = None
        
        # Load knowledge base
        with open(kb_path, 'r', encoding='utf-8') as f:
            self.kb_data = json.load(f)
        
        # Build embeddings index only if model loaded
        if self.model:
            self._build_embeddings_index()
            logger.info(f"✅ Knowledge base loaded with {len(self.topics)} topics (semantic search enabled)")
        else:
            self._build_keyword_index()
            logger.info(f"✅ Knowledge base loaded with {len(self.topics)} topics (keyword search)")
    
    def _build_keyword_index(self):
        """Fallback: Build keyword index if semantic model fails"""
        self.topics = []
        self.topic_keywords = []
        
        for category_key, category in self.kb_data['categories'].items():
            for topic in category.get('topics', []):
                self.topics.append({
                    'id': topic['id'],
                    'title': topic['title'],
                    'category': category_key,
                    'content': topic['content']
                })
                # Store keywords for matching
                keywords = set(topic.get('keywords', []))
                keywords.add(topic['title'].lower())
                self.topic_keywords.append(keywords)
    
    def _build_embeddings_index(self):
        """Build semantic embeddings for all topics"""
        self.topics = []
        self.topic_texts = []
        self.embeddings = []
        
        for category_key, category in self.kb_data['categories'].items():
            for topic in category.get('topics', []):
                # Combine title, keywords, and summary for better matching
                text_parts = [
                    topic['title'],
                    ' '.join(topic.get('keywords', [])),
                    topic['content'].get('summary', '')
                ]
                topic_text = ' '.join(text_parts)
                
                self.topics.append({
                    'id': topic['id'],
                    'title': topic['title'],
                    'category': category_key,
                    'content': topic['content']
                })
                self.topic_texts.append(topic_text)
        
        # Generate embeddings
        logger.info("Generating embeddings for semantic search...")
        self.embeddings = self.model.encode(self.topic_texts)
        logger.info("✅ Embeddings generated successfully")
    
    def search(self, query: str, top_k: int = 3, threshold: float = 0.3) -> List[Dict]:
        """
        Search for relevant topics (semantic or keyword-based)
        """
        if self.model and hasattr(self, 'embeddings'):
            return self._semantic_search(query, top_k, threshold)
        else:
            return self._keyword_search(query, top_k)
    
    def _keyword_search(self, query: str, top_k: int = 3) -> List[Dict]:
        """Fallback keyword-based search"""
        query_lower = query.lower()
        query_words = set(query_lower.split())
        
        matches = []
        for idx, (topic, keywords) in enumerate(zip(self.topics, self.topic_keywords)):
            # Calculate keyword overlap
            overlap = len(query_words.intersection(keywords))
            if overlap > 0:
                # Simple scoring based on keyword matches
                score = overlap / max(len(query_words), 1)
                matches.append({
                    'topic': topic,
                    'similarity': score,
                    'rank': 0
                })
        
        # Sort by score
        matches.sort(key=lambda x: x['similarity'], reverse=True)
        
        # Assign ranks and return top_k
        for idx, match in enumerate(matches[:top_k]):
            match['rank'] = idx + 1
        
        logger.info(f"Query: '{query[:50]}...' → Found {len(matches[:top_k])} matches (keyword)")
        return matches[:top_k]
    
    def _semantic_search(self, query: str, top_k: int = 3, threshold: float = 0.3) -> List[Dict]:
        """Semantic search using embeddings"""
        # Generate query embedding
        query_embedding = self.model.encode([query])[0]
        
        # Calculate cosine similarity
        similarities = np.dot(self.embeddings, query_embedding) / (
            np.linalg.norm(self.embeddings, axis=1) * np.linalg.norm(query_embedding)
        )
        
        # Get top matches above threshold
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            if similarities[idx] >= threshold:
                results.append({
                    'topic': self.topics[idx],
                    'similarity': float(similarities[idx]),
                    'rank': len(results) + 1
                })
        
        logger.info(f"Query: '{query[:50]}...' → Found {len(results)} matches (semantic)")
        return results


class EnhancedCreditCardAssistant:
    """Enhanced assistant with semantic search and better prompts"""
    
    def __init__(self, kb_path="knowledge_base.json"):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        self.model = "llama-3.3-70b-versatile"
        self.mock_api = MockAPIHandler()
        self.knowledge_base = SemanticKnowledgeBase(kb_path)
        
        # Enhanced intent categories
        self.ACTIONABLE_INTENTS = [
            "block_card", "convert_to_emi", "make_payment", "dispute_transaction",
            "setup_autopay", "request_statement", "activate_card", "increase_limit",
            "change_address", "redeem_rewards", "enable_international", "change_pin",
            "check_balance", "show_transactions", "check_rewards"
        ]
    
    def classify_intent(self, query: str, context: UserContext) -> Dict:
        """Enhanced intent classification with better prompts"""
        
        system_prompt = f"""You are an expert intent classifier for a credit card customer service system.

Your task: Analyze the user's query and classify it into the appropriate intent category.

CRITICAL CLASSIFICATION RULES:

1. ACTIONABLE INTENTS (requires_auth: true) - User wants to DO something:
   - check_balance: "show my balance", "what's my outstanding", "how much do I owe"
   - show_transactions: "my transactions", "recent purchases", "transaction history"
   - check_rewards: "my points", "reward balance", "how many points do I have"
   - block_card: "block my card", "card lost", "stolen card", "freeze card"
   - make_payment: "pay bill", "make payment", "pay my dues", "clear balance"
   - convert_to_emi: "convert to EMI", "installment", "pay in monthly"
   - setup_autopay: "setup autopay", "automatic payment", "auto debit"
   - dispute_transaction: "wrong charge", "fraud", "didn't make this purchase"
   - activate_card: "activate card", "start using card"
   - increase_limit: "increase limit", "raise limit", "need higher limit"
   - redeem_rewards: "redeem points", "use rewards", "claim cashback"
   - enable_international: "use abroad", "enable foreign", "international usage"
   - change_pin: "change pin", "reset pin", "forgot pin"

2. INFORMATIONAL INTENTS (requires_auth: false) - User wants to LEARN:
   - eligibility: "who can apply", "eligibility", "requirements", "qualify"
   - application: "how to apply", "application process", "get a card"
   - card_types: "types of cards", "which card", "compare cards"
   - fees_charges: "what are the fees", "charges", "annual fee", "costs"
   - emi_info: "what is EMI", "how EMI works", "EMI interest"
   - rewards_info: "how rewards work", "earning points", "reward program"
   - general_info: "what is credit card", "how credit card works", "explain"

3. KEYWORD DETECTION:
   - "MY" + any noun → ACTIONABLE (requires_auth: true)
   - "SHOW"/"CHECK"/"VIEW" + possessive → ACTIONABLE (requires_auth: true)
   - "WHAT IS"/"HOW TO"/"EXPLAIN" → INFORMATIONAL (requires_auth: false)
   - "APPLY"/"GET" without "MY" → INFORMATIONAL (requires_auth: false)

Current user: {context.user_type}

RESPONSE FORMAT (JSON only, no markdown):
{{
  "intent": "intent_name",
  "confidence": 0.0-1.0,
  "reasoning": "brief explanation",
  "entities": {{}},
  "requires_auth": true/false
}}"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Classify: {query}"}
                ],
                temperature=0.1,
                max_tokens=400
            )
            
            content = response.choices[0].message.content.strip()
            
            # Clean JSON response
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
            
            result = json.loads(content)
            logger.info(f"[Intent] {query[:50]}... → {result['intent']} (auth: {result.get('requires_auth')})")
            return result
            
        except Exception as e:
            logger.error(f"Intent classification error: {e}")
            return {
                "intent": "general_info",
                "confidence": 0.5,
                "entities": {},
                "requires_auth": False,
                "reasoning": "Error in classification"
            }
    
    def generate_response(self, query: str, intent_data: Dict, context: UserContext, 
                         user_data: Optional[Dict] = None) -> str:
        """Generate response with semantic search for informational queries"""
        
        intent = intent_data["intent"]
        entities = intent_data.get("entities", {})
        requires_auth = intent_data.get("requires_auth", False)
        
        # Check auth for actionable intents
        if requires_auth and context.user_type == "guest":
            return self._auth_required_message()
        
        # Handle actionable intents
        if intent in self.ACTIONABLE_INTENTS:
            return self._handle_action(intent, entities, context, user_data)
        
        # Handle informational queries
        return self._handle_information_semantic(query, intent, context)
    
    def _handle_information_semantic(self, query: str, intent: str, context: UserContext) -> str:
        """Enhanced information handling with semantic search"""
        
        # Search in knowledge base
        search_results = self.knowledge_base.search(query, top_k=2, threshold=0.3)
        
        if not search_results:
            logger.info("No matches found, using LLM fallback")
            return self._llm_fallback(query)
        
        # Get best match
        best_match = search_results[0]
        topic = best_match['topic']
        similarity = best_match['similarity']
        
        logger.info(f"Best match: {topic['title']} (similarity: {similarity:.2f})")
        
        # Build response
        response = self._format_topic_response(topic, query, similarity)
        
        # Add related topics
        if len(search_results) > 1:
            response += "\n\n**Related Topics:**\n"
            for result in search_results[1:]:
                response += f"• {result['topic']['title']}\n"
        
        return response
    
    def _format_topic_response(self, topic: Dict, query: str, similarity: float) -> str:
        """Format topic content into user-friendly response"""
        
        content = topic['content']
        response = f"**{topic['title']}**\n\n"
        
        # Add summary
        if 'summary' in content:
            response += f"{content['summary']}\n\n"
        
        # Add key points
        if 'key_points' in content:
            response += "**Key Points:**\n"
            for point in content['key_points'][:5]:
                response += f"• {point}\n"
            response += "\n"
        
        return response.strip()
    
    def _llm_fallback(self, query: str) -> str:
        """Fallback to LLM when no good match"""
        
        system_prompt = """You are a helpful credit card assistant. Provide accurate, concise answers.

Key Information:
- Cards: Classic (₹25k/mo), Gold (₹50k/mo), Platinum (₹100k/mo)
- Interest: 3.5% per month (42% p.a.)
- Application: 7-10 days approval
- Customer care: 1800-XXX-XXXX (24/7)
- Eligibility: Age 21-65, Credit score 700+

Format: Use bullet points. Keep under 200 words."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": query}
                ],
                temperature=0.3,
                max_tokens=600
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"LLM fallback error: {e}")
            return "I'm having trouble. Please contact customer care at 1800-XXX-XXXX"
    
    def _handle_action(self, intent: str, entities: Dict, context: UserContext, 
                      user_data: Optional[Dict]) -> str:
        """Execute actions via mock APIs"""
        
        action_map = {
            "block_card": self.mock_api.block_card,
            "convert_to_emi": self.mock_api.convert_to_emi,
            "make_payment": self.mock_api.make_payment,
            "dispute_transaction": self.mock_api.dispute_transaction,
            "setup_autopay": self.mock_api.setup_autopay,
            "request_statement": self.mock_api.request_statement,
            "activate_card": self.mock_api.activate_card,
            "increase_limit": self.mock_api.increase_limit,
            "change_address": self.mock_api.change_address,
            "redeem_rewards": self.mock_api.redeem_rewards,
            "enable_international": self.mock_api.enable_international,
            "check_balance": self.mock_api.check_balance,
            "show_transactions": self.mock_api.show_transactions,
            "check_rewards": self.mock_api.check_rewards
        }
        
        action_func = action_map.get(intent)
        if action_func:
            return action_func(entities, context, user_data)
        
        return "Action not implemented. Contact customer care at 1800-XXX-XXXX"
    
    def _auth_required_message(self) -> str:
        """Authentication required message"""
        return """🔒 **Authentication Required**

This action requires you to be logged in.

**Demo Users:**
• USER001 - Rajesh Kumar (Platinum)
• USER002 - Priya Sharma (Gold)
• USER003 - Amit Patel (Classic)

Click **Login** to access your account."""
    
    def process_query(self, query: str, context: UserContext, 
                     user_data: Optional[Dict] = None) -> str:
        """Main entry point"""
        
        # Add to history
        context.conversation_history.append({
            "role": "user",
            "content": query,
            "timestamp": datetime.now().isoformat()
        })
        
        # Classify intent
        intent_data = self.classify_intent(query, context)
        
        # Generate response
        response = self.generate_response(query, intent_data, context, user_data)
        
        # Add to history
        context.conversation_history.append({
            "role": "assistant",
            "content": response,
            "intent": intent_data.get("intent"),
            "timestamp": datetime.now().isoformat()
        })
        
        return response


# Backward compatibility
CreditCardAssistant = EnhancedCreditCardAssistant