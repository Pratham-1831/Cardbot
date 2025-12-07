"""
Complete Knowledge Base - 50+ Topics
Structured Q&A for credit card queries
"""

KNOWLEDGE_BASE = {
    "account_onboarding": {
        "title": "💳 Account & Onboarding",
        "keywords": ["account", "apply", "eligibility", "documents", "kyc", "what is", "types", "new"],
        "description": "Credit card basics, application, and eligibility"
    },
    "card_delivery": {
        "title": "🚚 Card Delivery",
        "keywords": ["delivery", "tracking", "courier", "when", "address", "where"],
        "description": "Card delivery and tracking information"
    },
    "transactions_emi": {
        "title": "💰 Transactions & EMI",
        "keywords": ["transaction", "emi", "installment", "convert", "limit", "international"],
        "description": "Transactions, limits, and EMI conversions"
    },
    "billing_statement": {
        "title": "📄 Billing & Statements",
        "keywords": ["bill", "statement", "due", "outstanding", "interest", "charges"],
        "description": "Bills, statements, and charges"
    },
    "repayments": {
        "title": "💸 Repayments",
        "keywords": ["payment", "pay", "autopay", "upi", "neft", "overdue"],
        "description": "Payment methods and options"
    },
    "collections": {
        "title": "🚨 Collections",
        "keywords": ["overdue", "late", "collection", "missed", "default"],
        "description": "Overdue payments and collections"
    },
    "rewards": {
        "title": "🎁 Rewards & Benefits",
        "keywords": ["rewards", "points", "cashback", "redeem", "lounge", "benefits"],
        "description": "Rewards and card benefits"
    },
    "card_management": {
        "title": "🔧 Card Management",
        "keywords": ["block", "lost", "stolen", "replace", "upgrade", "pin", "cvv"],
        "description": "Card blocking, replacement, and updates"
    }
}

# Detailed Q&A Database
DETAILED_QA = {
    "what_is_credit_card": {
        "questions": ["what is credit card", "define credit card", "explain credit card", "credit card meaning"],
        "answer": """A credit card lets you borrow money from a bank up to a limit for purchases.

**Key Features:**
• Borrow and repay repeatedly
• Interest-free period: 20-50 days
• Earn rewards on spending
• Emergency funds access

**How it works:**
1. Swipe/use card for purchase
2. Bank pays merchant
3. Get monthly statement
4. Pay minimum or full amount
5. Interest on unpaid balance

**Benefits:** Convenience, rewards, credit building, purchase protection"""
    },
    
    "how_to_apply": {
        "questions": ["how to apply", "apply credit card", "get credit card", "application process"],
        "answer": """**Apply Online (5 minutes):**
1. Fill form with personal/job details
2. Upload documents (PAN, Aadhaar, salary slips)
3. Submit application
4. Decision in 3-7 days

**Documents Needed:**
✓ PAN Card (mandatory)
✓ Aadhaar/Address proof
✓ 3 months salary slips
✓ 6 months bank statements

**Timeline:** 10-17 days total (approval + delivery)

**Eligibility:** Age 21-65, Income ₹25K/month, Credit score 700+

Say "I want to apply" to start!"""
    },
    
    "eligibility": {
        "questions": ["eligibility", "qualify", "criteria", "minimum income", "requirements"],
        "answer": """**Eligibility Criteria:**

**Age:** 21-65 years

**Income:**
• Classic: ₹25,000/month
• Gold: ₹50,000/month
• Platinum: ₹1,00,000/month

**Credit Score:**
• 750+: Excellent approval chance
• 700-750: Good chance
• Below 700: Difficult

**Employment:** 2 years experience (1 year current job)

**Documents:** PAN, Aadhaar, Income proof, Bank statements"""
    },
    
    "card_delivery_time": {
        "questions": ["when will i get card", "delivery time", "how long", "card arrival"],
        "answer": """**Timeline:** 7-10 working days after approval

**Breakdown:**
• Days 1-2: Card printing
• Day 3: Dispatch via courier
• Days 4-10: In transit & delivery

**You'll receive:**
1. Welcome kit with card
2. PIN mailer (separate)
3. Welcome letter

**Track:** SMS sent when dispatched with tracking number

**Not received in 15 days?** Contact customer care for replacement (free)"""
    },
    
    "track_card": {
        "questions": ["track card", "where is my card", "delivery status", "card tracking"],
        "answer": """**Track Your Card:**

**Methods:**
1. SMS updates (automatic)
2. Mobile app: Track Card section
3. Courier website with tracking number
4. Customer care: 1800-XXX-XXXX

**Status Meanings:**
• "Dispatched" - On the way
• "In Transit" - Moving to your city
• "Out for Delivery" - Arriving today
• "Delivered" - Received successfully

**Delivery failed?** Courier tries 3 times, then collect from office with ID"""
    },
    
    "activate_card": {
        "questions": ["activate card", "activation", "enable card", "how to activate"],
        "answer": """**Activation Methods:**

**1. Mobile App (Instant):**
• Login → Cards → Activate
• Enter last 4 digits
• Set PIN

**2. Phone (24/7):**
• Call 1800-XXX-XXXX
• Follow IVR instructions

**3. ATM:**
• Insert card
• Select 'PIN Generation'
• Set PIN

**Important:**
• Activate within 30 days
• Never share PIN
• Test with small purchase

Say "Activate my card" to proceed!"""
    },
    
    "transaction_limits": {
        "questions": ["transaction limit", "spending limit", "daily limit", "how much can i spend"],
        "answer": """**Default Limits:**

**Classic Card:**
• Per transaction: ₹50,000
• Daily: ₹1,00,000

**Gold Card:**
• Per transaction: ₹2,00,000
• Daily: ₹3,00,000

**Special Limits:**
• Online: 70% of credit limit
• ATM Cash: ₹25,000/day
• Contactless: ₹5,000 (no PIN)

**Change Limits:**
• App: Cards → Limits → Modify
• Temporary or permanent increase available

Say "Change my limit" to adjust!"""
    },
    
    "international_usage": {
        "questions": ["international", "use abroad", "foreign", "overseas", "travel"],
        "answer": """**Using Card Internationally:**

**Enable First:** Disabled by default
• App: Cards → International → ON
• Or call customer care

**Charges:**
• Currency conversion: 3.5%
• GST: 18% on fee
• Total: ~4.13% markup

**Tips:**
✓ Enable 24 hours before travel
✓ Inform bank of travel dates
✓ Choose LOCAL currency (not INR)
✓ Carry backup card

**Avoid:** ATM cash withdrawal abroad (expensive)

Say "Enable international" to activate!"""
    },
    
    "convert_emi": {
        "questions": ["emi", "installment", "convert to emi", "monthly payment"],
        "answer": """**EMI Conversion:**

**Eligibility:**
• Minimum: ₹2,500
• Convert within 30 days of purchase

**Example: ₹50,000 for 12 months:**
• Monthly EMI: ₹4,583
• Interest: 15% p.a.
• Processing fee: ₹199 + GST
• Total interest: ₹5,000

**How to Convert:**
1. App → Transactions → Select
2. Choose 'Convert to EMI'
3. Select tenure (3-24 months)
4. Confirm

**Benefits:** Fixed payment, better than personal loan

Say "Convert ₹[amount] to EMI" to proceed!"""
    },
    
    "billing_cycle": {
        "questions": ["billing cycle", "statement date", "due date", "when is bill"],
        "answer": """**Billing Cycle:**

**Statement Date:** E.g., 5th of every month
• All transactions included till this date
• Statement sent via email/app

**Due Date:** 20 days after statement
• E.g., Statement on 5th → Due on 25th
• Pay before this to avoid interest

**Interest-Free Period:** 20-50 days depending on purchase date

**Example:**
• Purchase on Dec 6
• Statement on Dec 5 (next month)
• Due date: Dec 25
• 20 days interest-free

**Grace Period:** Usually 3 days after due date"""
    },
    
    "minimum_due": {
        "questions": ["minimum due", "minimum payment", "how much to pay", "minimum amount"],
        "answer": """**Minimum Due Amount:**

**What is it?** 5-10% of total outstanding
• Example: ₹50,000 outstanding → ₹2,500 minimum due

**If you pay minimum:**
✓ No late fee
✓ Account stays active
✗ Interest on remaining balance (3.5% per month)
✗ Affects credit score over time

**If you pay full:**
✓ No interest charged
✓ Full interest-free period
✓ Better credit score

**Recommendation:** Always pay full amount if possible

**Interest Example:**
₹50,000 outstanding, pay ₹2,500 minimum
Interest: ₹47,500 × 3.5% = ₹1,662/month"""
    },
    
    "payment_methods": {
        "questions": ["how to pay", "payment methods", "pay bill", "payment options"],
        "answer": """**Payment Methods:**

**1. UPI (Instant):**
• Via PhonePe, Google Pay, Paytm
• Instant credit
• No charges

**2. Net Banking:**
• Login to bank account
• Transfer to card
• Credit in 2-4 hours

**3. Debit Card:**
• Via payment gateway
• Instant
• Small processing fee

**4. NEFT/RTGS:**
• Bank transfer
• Credit in 2-6 hours
• No charges

**5. Auto-debit:**
• Set up autopay
• Auto-deducted on due date

**6. Cash (at branch):**
• Visit bank branch
• Deposit cash
• Credit same day

Say "Make payment" to proceed!"""
    },
    
    "autopay": {
        "questions": ["autopay", "auto pay", "automatic payment", "setup autopay"],
        "answer": """**AutoPay Setup:**

**Options:**
1. Minimum due (5-10%)
2. Full amount

**How to Setup:**
• App: Payments → AutoPay → Enable
• Choose bank account
• Select amount type
• Confirm with OTP

**Benefits:**
✓ Never miss payment
✓ No late fees
✓ Better credit score
✓ Hassle-free

**Important:**
• Ensure sufficient balance
• SMS before each debit
• Can cancel anytime

**Charges:** FREE

Say "Setup autopay" to enable!"""
    },
    
    "late_payment": {
        "questions": ["late payment", "missed payment", "overdue", "late fee"],
        "answer": """**Late Payment Consequences:**

**Late Fee:**
• Outstanding <₹500: ₹100
• ₹500-5,000: ₹400
• ₹5,000-10,000: ₹750
• >₹10,000: ₹1,200

**Interest Charges:**
• 3.5% per month on outstanding
• Compounds monthly

**Credit Score Impact:**
• Reported to CIBIL
• Score drops 50-100 points
• Affects future loans

**Grace Period:** 3 days after due date

**What to do:**
1. Pay immediately (even minimum)
2. Call customer care for waiver request
3. Setup autopay to avoid future delays

Say "Pay my bill" to clear dues!"""
    },
    
    "overdue_collections": {
        "questions": ["overdue", "collection", "default", "missed payments", "dpd"],
        "answer": """**Overdue Management:**

**Timeline:**
• 1-30 days: SMS/email reminders
• 31-60 days: Phone calls
• 61-90 days: Final notice
• 90+ days: Collections agency

**Charges:**
• Late fee: ₹100-₹1,200
• Interest: 3.5% per month
• Penal charges may apply

**Impact:**
• Credit score drops significantly
• Legal action possible
• Future credit difficult

**Solutions:**
1. Pay immediately (even partial)
2. Request payment plan
3. Negotiate settlement
4. Consider debt consolidation

**Help:** Say "I need payment plan" for assistance"""
    },
    
    "reward_points": {
        "questions": ["rewards", "points", "reward points", "how many points"],
        "answer": """**Reward Points Program:**

**Earn Rate:**
• Classic: 1 point per ₹200
• Gold: 1 point per ₹150
• Platinum: 1 point per ₹100

**Point Value:** 1 point = ₹0.25-0.50

**Redeem Options:**
1. Statement credit
2. Shopping vouchers
3. Airline miles
4. Hotel bookings
5. Partner brands

**Minimum Redemption:** 1,000 points

**Expiry:** 2-3 years from earning

**Check Balance:** App or SMS POINTS to 5676765

Say "Redeem rewards" to use points!"""
    },
    
    "redeem_rewards": {
        "questions": ["redeem", "use points", "redeem rewards", "cashback"],
        "answer": """**Redeem Your Rewards:**

**Methods:**
1. **App:** Rewards → Redeem
2. **Website:** Login → Rewards
3. **Customer care:** Call support

**Options:**
• **Statement credit:** 1000 points = ₹250
• **Vouchers:** Amazon, Flipkart, etc.
• **Travel:** Flight/hotel bookings
• **Products:** Electronics, appliances

**Processing Time:**
• Statement credit: 2-3 days
• Vouchers: Instant
• Travel bookings: 1-2 days

**Tips:**
• Redeem in bulk for better value
• Check special offers
• Points expire in 2-3 years

Say "Redeem [X] points" to proceed!"""
    },
    
    "lounge_access": {
        "questions": ["lounge", "airport lounge", "lounge access", "free lounge"],
        "answer": """**Airport Lounge Access:**

**Eligibility:**
• Gold: 4 complimentary visits/year
• Platinum: Unlimited domestic
• Signature: Unlimited domestic + international

**How to Use:**
1. Visit participating lounge
2. Show credit card + boarding pass
3. Card swiped for ₹2 (refunded)
4. Entry granted

**Locations:** 1000+ lounges across India & worldwide

**Benefits:**
• Complimentary food & drinks
• Wi-Fi access
• Comfortable seating
• Shower facilities (select lounges)

**Charges if exceeded:**
• ₹300-500 per visit

**Find Lounges:** App → Benefits → Lounge Locator"""
    },
    
    "block_card": {
        "questions": ["block card", "lost card", "stolen card", "card lost", "freeze card"],
        "answer": """**Block Card Immediately:**

**Methods:**
1. **App:** Cards → Block Card (instant)
2. **SMS:** BLOCK XXXX to 5676765
3. **Customer Care:** 1800-XXX-XXXX (24/7)

**What happens:**
• All transactions blocked instantly
• Online purchases disabled
• Card cannot be unblocked (security)
• Replacement card dispatched

**Replacement Timeline:** 7-10 days

**Charges:**
• Lost/stolen: Free first time
• Damaged: ₹100-200

**Zero Liability:**
• Not liable for fraudulent transactions
• Report within 24 hours

**Temporary Block:** Use "Freeze card" for temporary hold

Say "Block my card" if lost/stolen!"""
    },
    
    "upgrade_card": {
        "questions": ["upgrade", "upgrade card", "better card", "premium card"],
        "answer": """**Card Upgrade:**

**Eligibility:**
• 6 months of usage
• Good repayment history
• Income increase
• Low utilization (<30%)

**Upgrade Options:**
• Classic → Gold
• Gold → Platinum
• Platinum → Signature

**Benefits:**
• Higher credit limit
• Better rewards
• More benefits
• Lounge access

**Process:**
1. App → Cards → Upgrade
2. Or call customer care
3. Income verification
4. Approval in 5-7 days
5. New card in 10-12 days

**Charges:**
• Joining fee waived (usually)
• Higher annual fee

Say "Upgrade my card" to start!"""
    },
    
    "dispute_transaction": {
        "questions": ["dispute", "wrong charge", "fraud", "unauthorized transaction"],
        "answer": """**Dispute Transaction:**

**Report Immediately:**
1. **App:** Transactions → Select → Dispute
2. **Customer Care:** 1800-XXX-XXXX
3. **Within 60 days** of transaction

**Information Needed:**
• Transaction ID
• Date & amount
• Merchant name
• Reason for dispute

**Investigation Timeline:** 7-10 working days

**Provisional Credit:** May get temporary credit during investigation

**Common Reasons:**
• Unauthorized transaction
• Duplicate charge
• Product not received
• Wrong amount charged

**Outcome:**
• Approved: Full refund
• Rejected: Amount stands

Say "Dispute transaction [ID]" to report!"""
    },
    
    "change_pin": {
        "questions": ["change pin", "reset pin", "forgot pin", "pin change"],
        "answer": """**Change/Reset PIN:**

**At ATM:**
1. Insert card
2. Select 'Change PIN'
3. Enter current PIN
4. Enter new PIN twice
5. Done!

**Via App:**
• Cards → Change PIN
• Enter current PIN
• OTP verification
• Set new PIN

**Forgot PIN:**
• ATM → 'Forgot PIN'
• OTP to mobile
• Generate new PIN

**PIN Blocked?**
• After 3 wrong attempts
• Unblock via app or customer care
• Takes 24 hours

**PIN Tips:**
❌ Don't use: 1234, DOB, phone number
✓ Use: Random 4 digits
• Change every 6 months
• Never share"""
    },
    
    "credit_score_impact": {
        "questions": ["credit score", "cibil", "credit report", "improve score"],
        "answer": """**Credit Score Impact:**

**What Improves Score:**
✓ Pay full amount on time (35% weightage)
✓ Keep utilization below 30% (30%)
✓ Long credit history (15%)
✓ Mix of credit types (10%)
✓ Few credit inquiries (10%)

**What Hurts Score:**
✗ Late/missed payments
✗ High credit utilization
✗ Closing old cards
✗ Too many loan applications

**Score Ranges:**
• 750-900: Excellent
• 700-749: Good
• 650-699: Fair
• Below 650: Poor

**How to Check:**
• Free annual report: cibil.com
• App may show score

**Improvement Tips:**
1. Pay on time (100%)
2. Use <30% of limit
3. Don't close old cards
4. Monitor regularly"""
    },
    
    "fees_charges": {
        "questions": ["fees", "charges", "annual fee", "joining fee", "costs"],
        "answer": """**Card Fees & Charges:**

**One-Time:**
• Joining fee: ₹500-₹5,000 (card dependent)
• Usually waived on spending milestone

**Annual:**
• Annual fee: ₹500-₹10,000
• Waived on spending ₹50,000-₹2,00,000/year

**Transaction:**
• Cash advance: 2.5% (min ₹500)
• Foreign currency: 3.5% + GST
• EMI processing: ₹199 + GST
• Fuel surcharge: ₹10 (waived on ₹400-5,000)

**Penalties:**
• Late payment: ₹100-₹1,200
• Overlimit: ₹500
• Cheque bounce: ₹500
• Card replacement: ₹100-₹200

**Interest:**
• Purchase: 3.5% per month (42% p.a.)
• Cash: 3.5% per month (from day 1)

**GST:** 18% on all fees"""
    },
    
    "travel_insurance": {
        "questions": ["insurance", "travel insurance", "coverage", "protection"],
        "answer": """**Travel Insurance (Premium Cards):**

**Coverage (when flight booked with card):**
• Lost baggage: Up to ₹50,000
• Flight delay: ₹5,000 (>4 hours)
• Trip cancellation: Up to ₹1,00,000
• Medical emergency: Up to ₹5,00,000

**Purchase Protection:**
• Theft/damage within 90 days
• Up to ₹50,000 per item
• Proof of purchase required

**Claim Process:**
1. Report incident immediately
2. File FIR (if theft)
3. Submit claim form + docs
4. Processing: 15-30 days

**Available on:**
• Platinum cards
• Signature cards
• Not on Classic/Gold

**Activation:** Automatic when booking with card"""
    }
}

def search_knowledge_base(query):
    """Simple search function"""
    query_lower = query.lower()
    
    # Search in detailed Q&A
    for topic_id, topic_data in DETAILED_QA.items():
        questions = topic_data.get("questions", [])
        for question in questions:
            if any(word in query_lower for word in question.split()):
                return topic_data.get("answer", "")
    
    # Search in categories
    for cat_key, cat_data in KNOWLEDGE_BASE.items():
        keywords = cat_data.get("keywords", [])
        if any(keyword in query_lower for keyword in keywords):
            return f"I can help with {cat_data['title']}. {cat_data['description']}\n\nPlease ask a specific question."
    
    return None