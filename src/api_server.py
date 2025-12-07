"""
Enhanced Flask API Server - Multi-Channel Support
Supports: Web, WhatsApp, Voice, RCS
Guest Mode + Demo Users + New User Registration
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import uuid
import os
import logging
import tempfile

# Import after defining user_db to avoid circular imports
from main import CreditCardAssistant, UserContext
from voice_handler import VoiceHandler
from user_database import user_db  # FIXED: Added this import


app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize assistant
assistant = CreditCardAssistant()
voice_handler = VoiceHandler()

# In-memory session storage (use Redis in production)
sessions = {}

def get_or_create_session(user_id: str = None, session_id: str = None, channel: str = "web"):
    """Get existing or create new session (supports guest users)"""
    
    # If session exists
    if session_id and session_id in sessions:
        return sessions[session_id]
    
    # If user_id provided and is demo/registered user
    if user_id and user_db.get_user(user_id):
        new_session_id = session_id or str(uuid.uuid4())
        user_data = user_db.get_user(user_id)
        context = UserContext(
            user_id=user_id,
            session_id=new_session_id,
            user_type=user_data.get('user_type', 'registered'),
            channel=channel
        )
        sessions[new_session_id] = context
        logger.info(f"Session created: {new_session_id} for user {user_id} ({context.user_type})")
        return context
    
    # Create guest session
    from user_database import get_or_create_user
    guest_id, guest_data = get_or_create_user(user_id, session_id)
    new_session_id = session_id or str(uuid.uuid4())
    
    context = UserContext(
        user_id=guest_id,
        session_id=new_session_id,
        user_type="guest",
        channel=channel
    )
    sessions[new_session_id] = context
    logger.info(f"Guest session created: {new_session_id} for {guest_id}")
    return context


# ============================================================================
# MAIN CHAT ENDPOINT
# ============================================================================

@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Main chat endpoint - Handles all queries (guest + authenticated)
    
    Body: {
        "user_id": "USER001" (optional - creates guest if not provided),
        "message": "User query",
        "session_id": "optional",
        "channel": "web" (optional: web, whatsapp, voice, rcs)
    }
    """
    try:
        data = request.json
        
        if not data or 'message' not in data:
            return jsonify({"error": "Missing 'message' field"}), 400
        
        user_id = data.get('user_id')  # Can be None for guest
        message = data.get('message', '').strip()
        session_id = data.get('session_id')
        channel = data.get('channel', 'web')
        
        if not message:
            return jsonify({"error": "Empty message"}), 400
        
        # Get/create session (guest or authenticated)
        context = get_or_create_session(user_id, session_id, channel)
        
        logger.info(f"[{context.user_id}] ({context.user_type}) Query: {message[:50]}...")
        
        # Get user data if authenticated
        user_data = None
        if context.user_type in ["demo", "registered"]:
            user_data = user_db.get_user(context.user_id)
        
        # Process query through assistant
        response = assistant.process_query(message, context, user_data)
        
        return jsonify({
            "success": True,
            "user_id": context.user_id,
            "user_type": context.user_type,
            "session_id": context.session_id,
            "response": response,
            "timestamp": datetime.now().isoformat(),
            "channel": channel
        })
        
    except Exception as e:
        logger.error(f"Chat error: {e}", exc_info=True)
        return jsonify({
            "success": False,
            "error": "Processing error occurred"
        }), 500


# ============================================================================
# USER AUTHENTICATION & MANAGEMENT
# ============================================================================

@app.route('/api/auth/login', methods=['POST'])
def login():
    """
    User login endpoint
    
    Body: {
        "user_id": "USER001",
        "session_id": "optional"
    }
    """
    try:
        data = request.json
        user_id = data.get('user_id')
        session_id = data.get('session_id')
        
        if not user_id:
            return jsonify({"error": "Missing user_id"}), 400
        
        # Check if user exists
        user_data = user_db.get_user(user_id)
        
        if not user_data:
            return jsonify({
                "success": False,
                "error": "User not found",
                "message": "User ID not found. Try USER001, USER002, or USER003 for demo."
            }), 404
        
        # Create authenticated session
        context = get_or_create_session(user_id, session_id, "web")
        
        return jsonify({
            "success": True,
            "user_id": user_id,
            "session_id": context.session_id,
            "user_type": context.user_type,
            "user_info": {
                "name": user_data['personal_info']['name'],
                "email": user_data['personal_info']['email'],
                "card_type": user_data['card_info']['card_type'],
                "account_status": user_data['account_info']['account_status']
            },
            "message": f"Welcome back, {user_data['personal_info']['name']}!"
        })
        
    except Exception as e:
        logger.error(f"Login error: {e}", exc_info=True)
        return jsonify({"success": False, "error": "Login failed"}), 500


@app.route('/api/auth/logout', methods=['POST'])
def logout():
    """
    Logout endpoint - Clears session
    
    Body: {
        "session_id": "SESSION_ID"
    }
    """
    try:
        data = request.json
        session_id = data.get('session_id')
        
        if session_id and session_id in sessions:
            del sessions[session_id]
            return jsonify({
                "success": True,
                "message": "Logged out successfully"
            })
        
        return jsonify({"success": True, "message": "No active session"}), 200
        
    except Exception as e:
        logger.error(f"Logout error: {e}", exc_info=True)
        return jsonify({"success": False, "error": "Logout failed"}), 500


@app.route('/api/auth/guest', methods=['POST'])
def create_guest():
    """Create guest session explicitly"""
    try:
        session_id = str(uuid.uuid4())
        context = get_or_create_session(None, session_id, "web")
        
        return jsonify({
            "success": True,
            "user_id": context.user_id,
            "session_id": context.session_id,
            "user_type": "guest",
            "message": "Guest session created. You can ask general questions!"
        })
        
    except Exception as e:
        logger.error(f"Guest creation error: {e}", exc_info=True)
        return jsonify({"success": False, "error": "Failed to create guest session"}), 500


# ============================================================================
# NEW USER REGISTRATION
# ============================================================================

@app.route('/api/registration/initiate', methods=['POST'])
def initiate_registration():
    """
    Start new user registration
    
    Body: {
        "name": "John Doe",
        "email": "john@example.com",
        "phone": "+91-9999999999"
    }
    """
    try:
        data = request.json
        
        name = data.get('name')
        email = data.get('email')
        phone = data.get('phone')
        
        if not all([name, email, phone]):
            return jsonify({"error": "Missing required fields"}), 400
        
        # Check if user already exists
        existing = user_db.get_user_by_phone(phone) or user_db.get_user_by_email(email)
        if existing:
            return jsonify({
                "success": False,
                "error": "User already exists",
                "message": "Phone or email already registered. Please login."
            }), 409
        
        # Initiate registration
        application = user_db.initiate_registration(phone, email, name)
        
        return jsonify({
            "success": True,
            "application_id": application['application_id'],
            "status": application['status'],
            "next_steps": application['next_steps'],
            "message": "Application initiated successfully!"
        })
        
    except Exception as e:
        logger.error(f"Registration error: {e}", exc_info=True)
        return jsonify({"success": False, "error": "Registration failed"}), 500


@app.route('/api/registration/status/<application_id>', methods=['GET'])
def registration_status(application_id):
    """Check registration application status"""
    try:
        app = user_db.pending_applications.get(application_id)
        
        if not app:
            return jsonify({"error": "Application not found"}), 404
        
        return jsonify({
            "success": True,
            "application_id": application_id,
            "status": app['status'],
            "stage": app['application_stage'],
            "created_at": app['created_at'],
            "next_steps": app['next_steps']
        })
        
    except Exception as e:
        logger.error(f"Status check error: {e}", exc_info=True)
        return jsonify({"success": False, "error": "Failed to fetch status"}), 500


# ============================================================================
# VOICE ENDPOINTS
# ============================================================================

@app.route('/api/voice', methods=['POST'])
def voice_chat():
    """
    Voice query endpoint
    
    Form data:
    - audio_file: Audio file (mp3, wav, etc.)
    - user_id: User identifier (optional - creates guest if not provided)
    - session_id: Session identifier (optional)
    """
    try:
        if 'audio_file' not in request.files:
            return jsonify({"error": "No audio file provided"}), 400
        
        audio_file = request.files['audio_file']
        user_id = request.form.get('user_id')
        session_id = request.form.get('session_id')
        
        # Save temporary audio file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as temp:
            audio_file.save(temp.name)
            temp_path = temp.name
        
        logger.info(f"Processing voice input...")
        
        # Speech to text
        transcribed_text = voice_handler.speech_to_text(temp_path)
        
        if not transcribed_text:
            os.unlink(temp_path)
            return jsonify({
                "success": False,
                "error": "Could not transcribe audio"
            }), 400
        
        logger.info(f"Transcribed: {transcribed_text}")
        
        # Process through assistant
        context = get_or_create_session(user_id, session_id, "voice")
        
        # Get user data if authenticated
        user_data = None
        if context.user_type in ["demo", "registered"]:
            user_data = user_db.get_user(context.user_id)
        
        response = assistant.process_query(transcribed_text, context, user_data)
        
        # Cleanup
        os.unlink(temp_path)
        
        return jsonify({
            "success": True,
            "user_id": context.user_id,
            "user_type": context.user_type,
            "session_id": context.session_id,
            "transcribed_text": transcribed_text,
            "response": response,
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        logger.error(f"Voice error: {e}", exc_info=True)
        return jsonify({
            "success": False,
            "error": "Voice processing failed"
        }), 500


# ============================================================================
# WHATSAPP WEBHOOK (SIMULATION)
# ============================================================================

@app.route('/api/whatsapp/webhook', methods=['POST'])
def whatsapp_webhook():
    """
    WhatsApp webhook endpoint (simulated)
    
    Body: {
        "from": "+919999999999",
        "message": "User message",
        "message_id": "optional"
    }
    """
    try:
        data = request.json
        
        phone = data.get('from')
        message = data.get('message')
        message_id = data.get('message_id', str(uuid.uuid4()))
        
        if not phone or not message:
            return jsonify({"error": "Missing required fields"}), 400
        
        # Get user by phone or create guest
        user_data = user_db.get_user_by_phone(phone)
        
        if user_data:
            user_id = user_data.get('user_id')
        else:
            user_id = None  # Guest
        
        # Create/get session
        session_id = f"WA_{phone.replace('+', '').replace('-', '')}"
        context = get_or_create_session(user_id, session_id, "whatsapp")
        
        logger.info(f"[WhatsApp] {phone} ({context.user_type}): {message}")
        
        # Process query
        response = assistant.process_query(message, context, user_data)
        
        return jsonify({
            "success": True,
            "to": phone,
            "message": response,
            "message_id": message_id,
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        logger.error(f"WhatsApp error: {e}", exc_info=True)
        return jsonify({
            "success": False,
            "error": "WhatsApp processing failed"
        }), 500


# ============================================================================
# UTILITY ENDPOINTS
# ============================================================================

@app.route('/api/users', methods=['GET'])
def get_demo_users():
    """Get list of available demo users"""
    demo_users = [
        {
            "user_id": user_id,
            "name": data['personal_info']['name'],
            "email": data['personal_info']['email'],
            "card_type": data['card_info']['card_type'],
            "status": data['account_info']['account_status'],
            "user_type": data.get('user_type', 'demo')
        }
        for user_id, data in user_db.users.items()
        if data.get('user_type') == 'demo'
    ]
    
    return jsonify({
        "success": True,
        "demo_users": demo_users,
        "guest_mode": {
            "enabled": True,
            "description": "No login required for general information queries"
        },
        "message": "Select any user_id to demo the assistant or start as guest"
    })


@app.route('/api/session/<session_id>', methods=['GET'])
def get_session(session_id):
    """Get conversation history for a session"""
    if session_id not in sessions:
        return jsonify({"error": "Session not found"}), 404
    
    context = sessions[session_id]
    return jsonify({
        "success": True,
        "session_id": session_id,
        "user_id": context.user_id,
        "user_type": context.user_type,
        "channel": context.channel,
        "conversation_history": context.conversation_history,
        "message_count": len(context.conversation_history)
    })


@app.route('/api/session/<session_id>', methods=['DELETE'])
def delete_session(session_id):
    """Clear/reset a session"""
    if session_id in sessions:
        del sessions[session_id]
        logger.info(f"Session deleted: {session_id}")
        return jsonify({
            "success": True,
            "message": "Session cleared"
        })
    return jsonify({"error": "Session not found"}), 404


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get knowledge base categories"""
    from knowledge_base import KNOWLEDGE_BASE
    
    categories_summary = {}
    
    for cat_key, cat_data in KNOWLEDGE_BASE.items():
        subcats = cat_data.get('subcategories', {})
        categories_summary[cat_key] = {
            "title": cat_data.get('title', cat_key),
            "subcategories": [
                {
                    "key": subcat_key,
                    "title": subcat_data.get('title', subcat_key),
                    "topic_count": len(subcat_data.get('topics', {}))
                }
                for subcat_key, subcat_data in subcats.items()
            ]
        }
    
    return jsonify({
        "success": True,
        "categories": categories_summary,
        "total_categories": len(categories_summary)
    })


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get system statistics"""
    
    total_users = len(user_db.users)
    demo_users = len([u for u in user_db.users.values() if u.get('user_type') == 'demo'])
    registered_users = len([u for u in user_db.users.values() if u.get('user_type') == 'registered'])
    guest_sessions = len(user_db.guest_users)
    pending_apps = len(user_db.pending_applications)
    
    return jsonify({
        "success": True,
        "statistics": {
            "total_users": total_users,
            "demo_users": demo_users,
            "registered_users": registered_users,
            "guest_sessions": guest_sessions,
            "pending_applications": pending_apps,
            "active_sessions": len(sessions)
        },
        "channels": {
            "web": True,
            "whatsapp": True,
            "voice": True,
            "rcs": False  # Not implemented yet
        },
        "features": {
            "guest_mode": True,
            "registration": True,
            "voice_input": True,
            "multi_channel": True,
            "knowledge_base_topics": "50+"
        }
    })


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "Enhanced Credit Card Assistant Bot",
        "version": "2.0",
        "timestamp": datetime.now().isoformat(),
        "active_sessions": len(sessions),
        "features": {
            "guest_mode": True,
            "authentication": True,
            "registration": True,
            "voice": True,
            "whatsapp": True,
            "multi_channel": True
        }
    })


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({"success": False, "error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({"success": False, "error": "Internal server error"}), 500


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    
    print("="*80)
    print("🤖 Enhanced GenAI Credit Card Assistant - API Server v2.0")
    print("="*80)
    print(f"📍 Host: 0.0.0.0:{port}")
    print("="*80)
    print("\n📚 MAIN ENDPOINTS:")
    print("  POST /api/chat                      - Universal chat (guest + auth)")
    print("  POST /api/voice                     - Voice input")
    print("  POST /api/whatsapp/webhook          - WhatsApp integration")
    print("\n🔐 AUTHENTICATION:")
    print("  POST /api/auth/login                - User login")
    print("  POST /api/auth/logout               - User logout")
    print("  POST /api/auth/guest                - Create guest session")
    print("\n📝 REGISTRATION:")
    print("  POST /api/registration/initiate     - Start new application")
    print("  GET  /api/registration/status/<id>  - Check application status")
    print("\n📊 UTILITY:")
    print("  GET  /api/users                     - Get demo users")
    print("  GET  /api/categories                - Get knowledge base")
    print("  GET  /api/stats                     - System statistics")
    print("  GET  /api/session/<id>              - Get conversation")
    print("  DEL  /api/session/<id>              - Clear session")
    print("  GET  /health                        - Health check")
    print("="*80)
    print("\n💡 USER MODES:")
    print("  🌐 Guest Mode     - No login, information queries only")
    print("  👤 Demo Users     - USER001, USER002, USER003")
    print("  ✅ Registered     - After application approval")
    print("="*80)
    print("\n🌍 CHANNELS SUPPORTED:")
    print("  ✅ Web Chat")
    print("  ✅ WhatsApp")
    print("  ✅ Voice/Phone")
    print("  ⏳ RCS (Coming soon)")
    print("="*80)
    print("\n✨ KEY FEATURES:")
    print("  • Guest Mode (No authentication needed)")
    print("  • Demo User Testing (3 users)")
    print("  • New User Registration Flow")
    print("  • 50+ Knowledge Base Topics")
    print("  • Multi-channel Support")
    print("  • Voice Input (Speech-to-Text)")
    print("  • Action Execution (Mock APIs)")
    print("="*80)
    
    app.run(host='0.0.0.0', port=port, debug=True)