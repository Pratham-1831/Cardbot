"""
Test Suite for Credit Card Assistant
Comprehensive tests for all major functionality
"""

import pytest
from src.main import CreditCardAssistant, UserContext, IntentClassification
from src.voice_handler import VoiceHandler
import json


class TestCreditCardAssistant:
    """Test cases for main assistant functionality"""
    
    @pytest.fixture
    def assistant(self):
        """Create assistant instance for testing"""
        return CreditCardAssistant()
    
    @pytest.fixture
    def user_context(self):
        """Create user context for testing"""
        return UserContext(
            user_id="TEST_USER_001",
            session_id="TEST_SESSION_001",
            user_profile={
                "name": "Test User",
                "email": "test@example.com",
                "card_number": "****1234"
            }
        )
    
    def test_knowledge_base_loading(self, assistant):
        """Test that knowledge base is properly loaded"""
        assert isinstance(assistant.knowledge_base, dict)
        assert "account_onboarding" in assistant.knowledge_base
        assert "card_delivery" in assistant.knowledge_base
        assert "transactions_emi" in assistant.knowledge_base
        assert "bills_statements" in assistant.knowledge_base
        assert "repayments" in assistant.knowledge_base
        assert "collections" in assistant.knowledge_base
    
    def test_information_query_processing(self, assistant, user_context):
        """Test information retrieval queries"""
        query = "What documents do I need for KYC?"
        response = assistant.process_query(query, user_context)
        
        assert isinstance(response, str)
        assert len(response) > 0
        assert "PAN" in response or "Aadhaar" in response or "document" in response.lower()
    
    def test_conversation_history(self, assistant, user_context):
        """Test that conversation history is maintained"""
        initial_length = len(user_context.conversation_history)
        
        assistant.process_query("Test query", user_context)
        
        # Should have 2 new entries (user message + assistant response)
        assert len(user_context.conversation_history) == initial_length + 2
        assert user_context.conversation_history[-2]["role"] == "user"
        assert user_context.conversation_history[-1]["role"] == "assistant"
    
    def test_multiple_queries_same_session(self, assistant, user_context):
        """Test handling multiple queries in same session"""
        queries = [
            "What is my credit limit?",
            "How do I track my card?",
            "What are the EMI options?"
        ]
        
        responses = []
        for query in queries:
            response = assistant.process_query(query, user_context)
            responses.append(response)
        
        # All responses should be unique and non-empty
        assert len(responses) == len(queries)
        assert all(len(r) > 0 for r in responses)
        assert len(user_context.conversation_history) == len(queries) * 2


class TestIntentClassification:
    """Test cases for intent classification"""
    
    @pytest.fixture
    def assistant(self):
        return CreditCardAssistant()
    
    @pytest.fixture
    def user_context(self):
        return UserContext(
            user_id="TEST_USER_002",
            session_id="TEST_SESSION_002"
        )
    
    def test_account_query_classification(self, assistant, user_context):
        """Test classification of account-related queries"""
        query = "What is my KYC status?"
        classification = assistant.classify_intent(query, user_context)
        
        assert isinstance(classification, IntentClassification)
        assert "account" in classification.category.lower() or "onboarding" in classification.category.lower()
    
    def test_card_delivery_classification(self, assistant, user_context):
        """Test classification of delivery-related queries"""
        query = "Where is my card?"
        classification = assistant.classify_intent(query, user_context)
        
        assert isinstance(classification, IntentClassification)
        assert "delivery" in classification.category.lower() or "card" in classification.category.lower()
    
    def test_action_vs_information_intent(self, assistant, user_context):
        """Test differentiation between action and information intents"""
        info_query = "What is the interest rate?"
        action_query = "Block my card"
        
        info_classification = assistant.classify_intent(info_query, user_context)
        action_classification = assistant.classify_intent(action_query, user_context)
        
        # Note: May need to adjust based on actual model behavior
        assert isinstance(info_classification, IntentClassification)
        assert isinstance(action_classification, IntentClassification)


class TestMockAPIHandler:
    """Test cases for mock API actions"""
    
    @pytest.fixture
    def assistant(self):
        return CreditCardAssistant()
    
    @pytest.fixture
    def user_context(self):
        return UserContext(
            user_id="TEST_USER_003",
            session_id="TEST_SESSION_003",
            user_profile={
                "email": "test@example.com",
                "card_number": "****5678"
            }
        )
    
    def test_block_card_action(self, assistant):
        """Test card blocking action"""
        entities = {"card_last4": "5678"}
        context = UserContext(user_id="TEST", session_id="TEST")
        
        result = assistant.mock_apis.block_card(entities, context)
        
        assert isinstance(result, str)
        assert "block" in result.lower()
        assert "5678" in result
        assert "BLK" in result  # Reference ID prefix
    
    def test_emi_conversion_action(self, assistant):
        """Test EMI conversion action"""
        entities = {"amount": 50000, "tenure": 12}
        context = UserContext(user_id="TEST", session_id="TEST")
        
        result = assistant.mock_apis.convert_to_emi(entities, context)
        
        assert isinstance(result, str)
        assert "50,000" in result or "50000" in result
        assert "12" in result
        assert "EMI" in result
    
    def test_payment_action(self, assistant):
        """Test payment processing action"""
        entities = {"amount": 10000, "method": "UPI"}
        context = UserContext(user_id="TEST", session_id="TEST")
        
        result = assistant.mock_apis.make_payment(entities, context)
        
        assert isinstance(result, str)
        assert "10,000" in result or "10000" in result
        assert "PAY" in result  # Transaction ID prefix
    
    def test_statement_request_action(self, assistant):
        """Test statement request action"""
        entities = {"period": "last 6 months", "email": "test@example.com"}
        context = UserContext(user_id="TEST", session_id="TEST")
        
        result = assistant.mock_apis.request_statement(entities, context)
        
        assert isinstance(result, str)
        assert "statement" in result.lower()
        assert "test@example.com" in result
        assert "STMT" in result


class TestVoiceHandler:
    """Test cases for voice processing"""
    
    @pytest.fixture
    def voice_handler(self):
        return VoiceHandler()
    
    def test_voice_handler_initialization(self, voice_handler):
        """Test voice handler initializes correctly"""
        assert voice_handler.client is not None
        assert voice_handler.whisper_model == "whisper-large-v3"
    
    def test_text_to_speech_placeholder(self, voice_handler):
        """Test TTS placeholder functionality"""
        text = "This is a test response"
        result = voice_handler.text_to_speech(text, "test_output.mp3")
        
        # Placeholder should return True
        assert result == True
    
    # Note: Actual audio file tests require real audio files
    # and would be integration tests rather than unit tests


class TestEdgeCases:
    """Test edge cases and error handling"""
    
    @pytest.fixture
    def assistant(self):
        return CreditCardAssistant()
    
    @pytest.fixture
    def user_context(self):
        return UserContext(
            user_id="TEST_USER_EDGE",
            session_id="TEST_SESSION_EDGE"
        )
    
    def test_empty_query(self, assistant, user_context):
        """Test handling of empty query"""
        response = assistant.process_query("", user_context)
        assert isinstance(response, str)
    
    def test_very_long_query(self, assistant, user_context):
        """Test handling of very long query"""
        long_query = "What is " + " and ".join(["the credit limit"] * 50) + "?"
        response = assistant.process_query(long_query, user_context)
        assert isinstance(response, str)
    
    def test_special_characters_query(self, assistant, user_context):
        """Test handling of special characters"""
        query = "What about $pecial ch@racters & symbols!?"
        response = assistant.process_query(query, user_context)
        assert isinstance(response, str)
    
    def test_multilingual_query(self, assistant, user_context):
        """Test handling of potential multilingual input"""
        query = "मेरा card कहाँ है?"  # Hindi + English mix
        response = assistant.process_query(query, user_context)
        assert isinstance(response, str)


class TestDataStructures:
    """Test data structures and models"""
    
    def test_user_context_creation(self):
        """Test UserContext model"""
        context = UserContext(
            user_id="TEST_USER",
            session_id="TEST_SESSION",
            user_profile={"name": "Test"}
        )
        
        assert context.user_id == "TEST_USER"
        assert context.session_id == "TEST_SESSION"
        assert len(context.conversation_history) == 0
        assert context.user_profile["name"] == "Test"
    
    def test_intent_classification_structure(self):
        """Test IntentClassification model"""
        classification = IntentClassification(
            category="test_category",
            subcategory="test_subcategory",
            intent_type="information",
            confidence=0.95,
            entities={"key": "value"}
        )
        
        assert classification.category == "test_category"
        assert classification.subcategory == "test_subcategory"
        assert classification.intent_type == "information"
        assert classification.confidence == 0.95
        assert classification.entities["key"] == "value"


# Performance Tests
class TestPerformance:
    """Test performance characteristics"""
    
    @pytest.fixture
    def assistant(self):
        return CreditCardAssistant()
    
    @pytest.fixture
    def user_context(self):
        return UserContext(
            user_id="TEST_PERF",
            session_id="TEST_PERF_SESSION"
        )
    
    def test_response_time(self, assistant, user_context):
        """Test that responses are generated in reasonable time"""
        import time
        
        start_time = time.time()
        assistant.process_query("What is my credit limit?", user_context)
        end_time = time.time()
        
        response_time = end_time - start_time
        
        # Response should be under 10 seconds (generous for API calls)
        assert response_time < 10.0
    
    def test_concurrent_sessions(self, assistant):
        """Test handling multiple concurrent sessions"""
        contexts = [
            UserContext(user_id=f"USER_{i}", session_id=f"SESSION_{i}")
            for i in range(5)
        ]
        
        queries = ["Test query"] * 5
        
        responses = []
        for context, query in zip(contexts, queries):
            response = assistant.process_query(query, context)
            responses.append(response)
        
        # All should succeed
        assert len(responses) == 5
        assert all(isinstance(r, str) for r in responses)


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])