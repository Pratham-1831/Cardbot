"""
Enhanced User Database - Supports Demo Users, Guest Users, and New Registrations
Comprehensive mock data for credit card customer lifecycle
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional
import random
import uuid

class UserDatabase:
    """Enhanced database with guest users and registration support"""
    
    def __init__(self):
        self.users = self._generate_mock_users()
        self.guest_users = {}  # Temporary guest sessions
        self.pending_applications = {}  # KYC pending users
        
    def _generate_mock_users(self) -> Dict:
        """Generate realistic mock user data for demo accounts"""
        
        return {
            "USER001": {
                "user_type": "demo",
                "personal_info": {
                    "name": "Rajesh Kumar",
                    "email": "rajesh.kumar@email.com",
                    "phone": "+91-9876543210",
                    "dob": "1990-05-15",
                    "pan": "ABCDE1234F",
                    "address": "123, MG Road, Bangalore, Karnataka - 560001",
                    "city": "Bangalore",
                    "state": "Karnataka",
                    "pincode": "560001"
                },
                "account_info": {
                    "customer_id": "CUST789012",
                    "account_status": "Active",
                    "kyc_status": "Verified",
                    "kyc_verified_date": "2023-03-15",
                    "account_opened_date": "2023-03-20",
                    "customer_segment": "Premium",
                    "cibil_score": 785
                },
                "card_info": {
                    "card_number": "4567 **** **** 1234",
                    "card_last4": "1234",
                    "card_type": "Platinum Credit Card",
                    "card_status": "Active",
                    "expiry_date": "12/2027",
                    "cvv": "***",
                    "credit_limit": 200000,
                    "available_credit": 145000,
                    "activation_date": "2023-03-25",
                    "pin_set": True,
                    "international_enabled": True,
                    "contactless_enabled": True,
                    "annual_fee": 5000,
                    "joining_fee": 2500
                },
                "billing_info": {
                    "billing_cycle_date": 5,
                    "payment_due_date": 25,
                    "last_statement_date": "2024-12-05",
                    "next_statement_date": "2025-01-05",
                    "current_outstanding": 55000,
                    "minimum_due": 2750,
                    "total_due": 55000,
                    "last_payment_date": "2024-11-22",
                    "last_payment_amount": 48000,
                    "autopay_enabled": False,
                    "autopay_type": None,
                    "interest_rate": 3.5,
                    "late_fee": 0
                },
                "transactions": [
                    {
                        "transaction_id": "TXN001234567",
                        "date": "2024-12-06",
                        "merchant": "Amazon India",
                        "category": "Online Shopping",
                        "amount": 5499,
                        "status": "Posted",
                        "type": "Purchase",
                        "mcc": "5999"
                    },
                    {
                        "transaction_id": "TXN001234568",
                        "date": "2024-12-05",
                        "merchant": "Swiggy",
                        "category": "Food & Dining",
                        "amount": 850,
                        "status": "Posted",
                        "type": "Purchase",
                        "mcc": "5812"
                    },
                    {
                        "transaction_id": "TXN001234569",
                        "date": "2024-12-04",
                        "merchant": "HP Petrol Pump",
                        "category": "Fuel",
                        "amount": 3000,
                        "status": "Posted",
                        "type": "Purchase",
                        "mcc": "5541"
                    },
                    {
                        "transaction_id": "TXN001234570",
                        "date": "2024-12-03",
                        "merchant": "BookMyShow",
                        "category": "Entertainment",
                        "amount": 1200,
                        "status": "Posted",
                        "type": "Purchase",
                        "mcc": "7832"
                    },
                    {
                        "transaction_id": "TXN001234571",
                        "date": "2024-12-02",
                        "merchant": "Zara",
                        "category": "Shopping",
                        "amount": 8999,
                        "status": "Posted",
                        "type": "Purchase",
                        "mcc": "5651"
                    }
                ],
                "emi_details": [
                    {
                        "emi_id": "EMI789456",
                        "transaction_id": "TXN001230000",
                        "original_amount": 45000,
                        "tenure": 12,
                        "monthly_emi": 4167,
                        "interest_rate": 15.0,
                        "processing_fee": 199,
                        "start_date": "2024-09-05",
                        "end_date": "2025-08-05",
                        "paid_installments": 3,
                        "remaining_installments": 9,
                        "merchant": "Apple Store",
                        "status": "Active"
                    }
                ],
                "rewards": {
                    "total_points": 8450,
                    "points_expiring_soon": 1200,
                    "expiry_date": "2025-03-31",
                    "cashback_earned": 2350,
                    "cashback_redeemed": 1000,
                    "cashback_available": 1350,
                    "lifetime_points": 15600,
                    "reward_rate": "1 point per ₹100"
                },
                "payment_history": [
                    {
                        "date": "2024-11-22",
                        "amount": 48000,
                        "method": "UPI",
                        "status": "Success",
                        "reference": "PAY20241122145623"
                    },
                    {
                        "date": "2024-10-23",
                        "amount": 52000,
                        "method": "Net Banking",
                        "status": "Success",
                        "reference": "PAY20241023123456"
                    }
                ],
                "pending_requests": [
                    {
                        "request_id": "REQ123456",
                        "type": "Credit Limit Enhancement",
                        "requested_amount": 300000,
                        "status": "Under Review",
                        "requested_date": "2024-12-01",
                        "expected_resolution": "7-10 days"
                    }
                ],
                "alerts_preferences": {
                    "sms_alerts": True,
                    "email_alerts": True,
                    "transaction_alerts": True,
                    "payment_reminders": True,
                    "offer_notifications": True
                }
            },
            
            "USER002": {
                "user_type": "demo",
                "personal_info": {
                    "name": "Priya Sharma",
                    "email": "priya.sharma@email.com",
                    "phone": "+91-9876543211",
                    "dob": "1995-08-22",
                    "pan": "FGHIJ5678K",
                    "address": "456, Park Street, Mumbai, Maharashtra - 400001",
                    "city": "Mumbai",
                    "state": "Maharashtra",
                    "pincode": "400001"
                },
                "account_info": {
                    "customer_id": "CUST789013",
                    "account_status": "Active",
                    "kyc_status": "Verified",
                    "kyc_verified_date": "2024-01-10",
                    "account_opened_date": "2024-01-15",
                    "customer_segment": "Gold",
                    "cibil_score": 752
                },
                "card_info": {
                    "card_number": "4567 **** **** 5678",
                    "card_last4": "5678",
                    "card_type": "Gold Credit Card",
                    "card_status": "Active",
                    "expiry_date": "06/2028",
                    "cvv": "***",
                    "credit_limit": 150000,
                    "available_credit": 132000,
                    "activation_date": "2024-01-20",
                    "pin_set": True,
                    "international_enabled": False,
                    "contactless_enabled": True,
                    "annual_fee": 2500,
                    "joining_fee": 1000
                },
                "billing_info": {
                    "billing_cycle_date": 15,
                    "payment_due_date": 5,
                    "last_statement_date": "2024-11-15",
                    "next_statement_date": "2024-12-15",
                    "current_outstanding": 18000,
                    "minimum_due": 900,
                    "total_due": 18000,
                    "last_payment_date": "2024-11-03",
                    "last_payment_amount": 25000,
                    "autopay_enabled": True,
                    "autopay_type": "Full Amount",
                    "interest_rate": 3.5,
                    "late_fee": 0
                },
                "transactions": [
                    {
                        "transaction_id": "TXN002234567",
                        "date": "2024-12-06",
                        "merchant": "Flipkart",
                        "category": "Online Shopping",
                        "amount": 3499,
                        "status": "Posted",
                        "type": "Purchase",
                        "mcc": "5999"
                    },
                    {
                        "transaction_id": "TXN002234568",
                        "date": "2024-12-04",
                        "merchant": "Cafe Coffee Day",
                        "category": "Food & Dining",
                        "amount": 650,
                        "status": "Posted",
                        "type": "Purchase",
                        "mcc": "5812"
                    }
                ],
                "emi_details": [],
                "rewards": {
                    "total_points": 3200,
                    "points_expiring_soon": 0,
                    "expiry_date": "2025-06-30",
                    "cashback_earned": 890,
                    "cashback_redeemed": 500,
                    "cashback_available": 390,
                    "lifetime_points": 4100,
                    "reward_rate": "1 point per ₹150"
                },
                "payment_history": [
                    {
                        "date": "2024-11-03",
                        "amount": 25000,
                        "method": "Auto-debit",
                        "status": "Success",
                        "reference": "PAY20241103080000"
                    }
                ],
                "pending_requests": [],
                "alerts_preferences": {
                    "sms_alerts": True,
                    "email_alerts": True,
                    "transaction_alerts": True,
                    "payment_reminders": True,
                    "offer_notifications": False
                }
            },
            
            "USER003": {
                "user_type": "demo",
                "personal_info": {
                    "name": "Amit Patel",
                    "email": "amit.patel@email.com",
                    "phone": "+91-9876543212",
                    "dob": "1988-03-10",
                    "pan": "KLMNO9012P",
                    "address": "789, Civil Lines, Delhi - 110054",
                    "city": "Delhi",
                    "state": "Delhi",
                    "pincode": "110054"
                },
                "account_info": {
                    "customer_id": "CUST789014",
                    "account_status": "Active - Overdue",
                    "kyc_status": "Verified",
                    "kyc_verified_date": "2022-11-20",
                    "account_opened_date": "2022-12-01",
                    "customer_segment": "Classic",
                    "cibil_score": 680
                },
                "card_info": {
                    "card_number": "4567 **** **** 9012",
                    "card_last4": "9012",
                    "card_type": "Classic Credit Card",
                    "card_status": "Active",
                    "expiry_date": "11/2026",
                    "cvv": "***",
                    "credit_limit": 100000,
                    "available_credit": 25000,
                    "activation_date": "2022-12-05",
                    "pin_set": True,
                    "international_enabled": False,
                    "contactless_enabled": True,
                    "annual_fee": 1000,
                    "joining_fee": 500
                },
                "billing_info": {
                    "billing_cycle_date": 20,
                    "payment_due_date": 10,
                    "last_statement_date": "2024-11-20",
                    "next_statement_date": "2024-12-20",
                    "current_outstanding": 75000,
                    "minimum_due": 3750,
                    "total_due": 75000,
                    "last_payment_date": "2024-10-25",
                    "last_payment_amount": 5000,
                    "overdue_amount": 15000,
                    "overdue_days": 27,
                    "late_fee_charged": 1500,
                    "autopay_enabled": False,
                    "autopay_type": None,
                    "interest_rate": 3.5
                },
                "transactions": [
                    {
                        "transaction_id": "TXN003234567",
                        "date": "2024-12-05",
                        "merchant": "Big Bazaar",
                        "category": "Grocery",
                        "amount": 4500,
                        "status": "Posted",
                        "type": "Purchase",
                        "mcc": "5411"
                    }
                ],
                "emi_details": [
                    {
                        "emi_id": "EMI789457",
                        "transaction_id": "TXN003230000",
                        "original_amount": 60000,
                        "tenure": 18,
                        "monthly_emi": 3889,
                        "interest_rate": 16.0,
                        "processing_fee": 199,
                        "start_date": "2024-05-20",
                        "end_date": "2025-10-20",
                        "paid_installments": 7,
                        "remaining_installments": 11,
                        "merchant": "Samsung Store",
                        "status": "Active"
                    }
                ],
                "rewards": {
                    "total_points": 1200,
                    "points_expiring_soon": 800,
                    "expiry_date": "2025-01-31",
                    "cashback_earned": 450,
                    "cashback_redeemed": 450,
                    "cashback_available": 0,
                    "lifetime_points": 2800,
                    "reward_rate": "1 point per ₹200"
                },
                "payment_history": [
                    {
                        "date": "2024-10-25",
                        "amount": 5000,
                        "method": "UPI",
                        "status": "Success",
                        "reference": "PAY20241025120000"
                    }
                ],
                "pending_requests": [
                    {
                        "request_id": "REQ123457",
                        "type": "Payment Plan",
                        "status": "Pending",
                        "requested_date": "2024-12-01",
                        "expected_resolution": "3-5 days"
                    }
                ],
                "alerts_preferences": {
                    "sms_alerts": True,
                    "email_alerts": True,
                    "transaction_alerts": True,
                    "payment_reminders": True,
                    "offer_notifications": True
                },
                "collections_info": {
                    "days_past_due": 27,
                    "overdue_amount": 15000,
                    "late_fees": 1500,
                    "interest_accumulated": 2625,
                    "last_reminder_date": "2024-12-05",
                    "next_action": "Collections Call Scheduled"
                }
            }
        }
    
    # ============================================================================
    # GUEST USER MANAGEMENT
    # ============================================================================
    
    def create_guest_user(self, session_id: str = None) -> Dict:
        """Create temporary guest user for information queries"""
        guest_id = session_id or f"GUEST_{str(uuid.uuid4())[:8]}"
        
        guest_data = {
            "user_type": "guest",
            "guest_id": guest_id,
            "created_at": datetime.now().isoformat(),
            "personal_info": {
                "name": "Guest User",
                "email": None,
                "phone": None
            },
            "access_level": "information_only",
            "can_perform_actions": False,
            "queries_count": 0,
            "session_expires": (datetime.now() + timedelta(hours=2)).isoformat()
        }
        
        self.guest_users[guest_id] = guest_data
        return guest_data
    
    def get_guest_user(self, guest_id: str) -> Optional[Dict]:
        """Get guest user data"""
        guest = self.guest_users.get(guest_id)
        if guest:
            # Check if session expired
            if datetime.fromisoformat(guest['session_expires']) < datetime.now():
                del self.guest_users[guest_id]
                return None
        return guest
    
    # ============================================================================
    # NEW USER REGISTRATION
    # ============================================================================
    
    def initiate_registration(self, phone: str, email: str, name: str) -> Dict:
        """Start new user registration process"""
        application_id = f"APP{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        application_data = {
            "application_id": application_id,
            "status": "initiated",
            "created_at": datetime.now().isoformat(),
            "personal_info": {
                "name": name,
                "email": email,
                "phone": phone,
                "dob": None,
                "pan": None,
                "address": None
            },
            "kyc_info": {
                "kyc_status": "pending",
                "documents_uploaded": [],
                "verification_stage": "personal_details"
            },
            "application_stage": "personal_info",
            "next_steps": [
                "Complete personal details",
                "Upload KYC documents (PAN, Aadhaar)",
                "Income verification",
                "Credit assessment"
            ]
        }
        
        self.pending_applications[application_id] = application_data
        return application_data
    
    def update_application(self, application_id: str, data: Dict) -> bool:
        """Update application with new information"""
        if application_id not in self.pending_applications:
            return False
        
        app = self.pending_applications[application_id]
        
        # Update fields
        if 'personal_info' in data:
            app['personal_info'].update(data['personal_info'])
        
        if 'kyc_documents' in data:
            app['kyc_info']['documents_uploaded'].extend(data['kyc_documents'])
        
        if 'stage' in data:
            app['application_stage'] = data['stage']
        
        app['updated_at'] = datetime.now().isoformat()
        return True
    
    def approve_application(self, application_id: str, credit_limit: int = 50000) -> Dict:
        """Approve application and create user account"""
        if application_id not in self.pending_applications:
            return None
        
        app = self.pending_applications[application_id]
        user_id = f"USER{str(uuid.uuid4())[:6].upper()}"
        
        # Create new user account
        new_user = {
            "user_type": "registered",
            "personal_info": app['personal_info'],
            "account_info": {
                "customer_id": f"CUST{datetime.now().strftime('%Y%m%d%H%M')}",
                "account_status": "Active - Pending Card Delivery",
                "kyc_status": "Verified",
                "kyc_verified_date": datetime.now().isoformat(),
                "account_opened_date": datetime.now().isoformat(),
                "customer_segment": "Classic",
                "cibil_score": random.randint(720, 800)
            },
            "card_info": {
                "card_number": None,  # Will be assigned on delivery
                "card_last4": None,
                "card_type": "Classic Credit Card",
                "card_status": "Not Delivered",
                "expiry_date": None,
                "credit_limit": credit_limit,
                "available_credit": credit_limit,
                "activation_date": None,
                "pin_set": False,
                "annual_fee": 500,
                "joining_fee": 0
            },
            "billing_info": {
                "billing_cycle_date": 1,
                "payment_due_date": 21,
                "current_outstanding": 0,
                "minimum_due": 0,
                "total_due": 0,
                "autopay_enabled": False
            },
            "transactions": [],
            "emi_details": [],
            "rewards": {
                "total_points": 0,
                "cashback_available": 0,
                "reward_rate": "1 point per ₹200"
            },
            "payment_history": [],
            "pending_requests": [],
            "alerts_preferences": {
                "sms_alerts": True,
                "email_alerts": True,
                "transaction_alerts": True,
                "payment_reminders": True,
                "offer_notifications": True
            }
        }
        
        self.users[user_id] = new_user
        app['status'] = 'approved'
        app['user_id'] = user_id
        
        return {
            "success": True,
            "user_id": user_id,
            "customer_id": new_user['account_info']['customer_id'],
            "credit_limit": credit_limit,
            "message": "Application approved! Card will be dispatched in 3-5 business days."
        }
    
    # ============================================================================
    # USER RETRIEVAL
    # ============================================================================
    
    def get_user(self, user_id: str) -> Optional[Dict]:
        """Get user data by ID"""
        return self.users.get(user_id)
    
    def get_user_by_phone(self, phone: str) -> Optional[Dict]:
        """Get user by phone number"""
        for user_id, data in self.users.items():
            if data["personal_info"]["phone"] == phone:
                return {**data, "user_id": user_id}
        return None
    
    def get_user_by_email(self, email: str) -> Optional[Dict]:
        """Get user by email"""
        for user_id, data in self.users.items():
            if data["personal_info"]["email"] == email:
                return {**data, "user_id": user_id}
        return None
    
    def get_account_summary(self, user_id: str) -> Optional[Dict]:
        """Get quick account summary"""
        user = self.get_user(user_id)
        if not user:
            return None
        
        return {
            "name": user["personal_info"]["name"],
            "card_type": user["card_info"]["card_type"],
            "card_last4": user["card_info"].get("card_last4"),
            "credit_limit": user["card_info"]["credit_limit"],
            "available_credit": user["card_info"]["available_credit"],
            "current_outstanding": user["billing_info"]["current_outstanding"],
            "minimum_due": user["billing_info"]["minimum_due"],
            "payment_due_date": user["billing_info"]["payment_due_date"],
            "account_status": user["account_info"]["account_status"],
            "rewards_points": user["rewards"]["total_points"]
        }
    
    def is_demo_user(self, user_id: str) -> bool:
        """Check if user is a demo user"""
        user = self.get_user(user_id)
        return user and user.get("user_type") == "demo"
    
    def is_guest_user(self, user_id: str) -> bool:
        """Check if user is a guest"""
        return user_id.startswith("GUEST_") or user_id in self.guest_users
    
    def can_perform_actions(self, user_id: str) -> bool:
        """Check if user can perform actions (not guest)"""
        if self.is_guest_user(user_id):
            return False
        return self.get_user(user_id) is not None


# Global instance
user_db = UserDatabase()


# Utility functions
def get_or_create_user(user_id: str = None, session_id: str = None) -> tuple[str, Dict]:
    """Get existing user or create guest user"""
    
    # If user_id provided and exists
    if user_id and user_db.get_user(user_id):
        return user_id, user_db.get_user(user_id)
    
    # If guest_id provided
    if user_id and user_db.is_guest_user(user_id):
        guest = user_db.get_guest_user(user_id)
        if guest:
            return user_id, guest
    
    # Create new guest user
    guest_data = user_db.create_guest_user(session_id)
    return guest_data['guest_id'], guest_data


def authenticate_user(user_id: str, card_last4: str = None) -> bool:
    """Simple authentication check"""
    user = user_db.get_user(user_id)
    if not user:
        return False
    
    if card_last4:
        return user["card_info"].get("card_last4") == card_last4
    
    return True