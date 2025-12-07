"""
Voice Integration Module
Handles Speech-to-Text and Text-to-Speech for multi-modal support
"""

import os
from groq import Groq
from typing import Optional
import base64

class VoiceHandler:
    """Handles voice input/output processing"""
    
    def __init__(self):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        self.whisper_model = "whisper-large-v3"
        
    def speech_to_text(self, audio_file_path: str, language: str = "en") -> Optional[str]:
        """
        Convert speech to text using Groq's Whisper API
        
        Args:
            audio_file_path: Path to audio file (mp3, mp4, mpeg, mpga, m4a, wav, webm)
            language: Language code (default: "en" for English)
            
        Returns:
            Transcribed text or None if error
        """
        try:
            with open(audio_file_path, "rb") as audio_file:
                transcription = self.client.audio.transcriptions.create(
                    file=(audio_file_path, audio_file.read()),
                    model=self.whisper_model,
                    language=language,
                    response_format="json",
                    temperature=0.0  # More deterministic output
                )
                
            return transcription.text
            
        except Exception as e:
            print(f"Speech-to-text error: {e}")
            return None
    
    def text_to_speech(self, text: str, output_path: str = "response.mp3") -> bool:
        """
        Convert text to speech (placeholder for TTS integration)
        
        For production, integrate with:
        - Google Cloud Text-to-Speech
        - Amazon Polly
        - Azure Speech Services
        - ElevenLabs API
        
        Args:
            text: Text to convert to speech
            output_path: Path to save audio file
            
        Returns:
            Success status
        """
        # This is a placeholder - integrate with actual TTS service
        print(f"[TTS] Would convert to speech: {text[:100]}...")
        print(f"[TTS] Output path: {output_path}")
        
        # Example integration with external TTS (pseudo-code):
        """
        import requests
        
        tts_api_url = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
        headers = {
            "xi-api-key": os.environ.get("ELEVENLABS_API_KEY"),
            "Content-Type": "application/json"
        }
        data = {
            "text": text,
            "model_id": "eleven_monolingual_v1",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.5
            }
        }
        
        response = requests.post(tts_api_url, json=data, headers=headers)
        
        if response.status_code == 200:
            with open(output_path, "wb") as f:
                f.write(response.content)
            return True
        """
        
        return True  # Simulated success
    
    def process_voice_input(self, audio_file_path: str) -> Optional[str]:
        """
        Complete pipeline: Audio → Text
        
        Args:
            audio_file_path: Path to input audio file
            
        Returns:
            Transcribed text ready for processing
        """
        transcribed_text = self.speech_to_text(audio_file_path)
        
        if transcribed_text:
            print(f"✅ Transcription successful: {transcribed_text}")
            return transcribed_text
        else:
            print("❌ Transcription failed")
            return None
    
    def process_voice_output(self, response_text: str, output_path: str = "response.mp3") -> bool:
        """
        Complete pipeline: Text → Audio
        
        Args:
            response_text: Text response to convert to speech
            output_path: Path to save audio response
            
        Returns:
            Success status
        """
        success = self.text_to_speech(response_text, output_path)
        
        if success:
            print(f"✅ TTS successful: {output_path}")
        else:
            print("❌ TTS failed")
            
        return success


class VoiceEnabledAssistant:
    """Integration of Voice Handler with Credit Card Assistant"""
    
    def __init__(self, assistant):
        self.assistant = assistant
        self.voice_handler = VoiceHandler()
    
    def handle_voice_query(self, audio_file_path: str, context) -> tuple[str, str]:
        """
        Process voice query end-to-end
        
        Args:
            audio_file_path: Path to audio file with user query
            context: User context object
            
        Returns:
            Tuple of (text_response, audio_response_path)
        """
        # Step 1: Convert speech to text
        user_query = self.voice_handler.process_voice_input(audio_file_path)
        
        if not user_query:
            return "I couldn't understand your query. Please try again.", None
        
        # Step 2: Process query through assistant
        text_response = self.assistant.process_query(user_query, context)
        
        # Step 3: Convert response to speech
        audio_output_path = f"response_{context.session_id}.mp3"
        self.voice_handler.process_voice_output(text_response, audio_output_path)
        
        return text_response, audio_output_path


# Example usage
if __name__ == "__main__":
    from src.main import CreditCardAssistant, UserContext
    
    # Initialize
    assistant = CreditCardAssistant()
    voice_assistant = VoiceEnabledAssistant(assistant)
    
    # Create user context
    context = UserContext(
        user_id="USER123",
        session_id="VOICE_SESSION_001",
        user_profile={
            "name": "Jane Doe",
            "email": "jane@example.com"
        }
    )
    
    # Test voice processing (requires actual audio file)
    print("=" * 60)
    print("Voice-Enabled Credit Card Assistant")
    print("=" * 60)
    
    # Simulate processing
    test_audio_file = "user_query.mp3"  # This should be an actual audio file
    
    print(f"\n🎤 Processing voice input from: {test_audio_file}")
    print("Note: For actual testing, provide a valid audio file path")
    
    # Uncomment below when you have an actual audio file:
    # text_response, audio_path = voice_assistant.handle_voice_query(test_audio_file, context)
    # print(f"\n📝 Text Response: {text_response}")
    # print(f"🔊 Audio Response saved to: {audio_path}")