"""
Mock API Handler - Simulates actionable operations
UPDATED: Added check_balance, show_transactions, check_rewards
"""

from datetime import datetime

class MockAPIHandler:
    """Mock API implementations for actionable requests"""

    def _ref_id(self, prefix: str) -> str:
        """Generate reference ID"""
        return f"{prefix}{datetime.now().strftime('%Y%m%d%H%M%S')}"

    def check_balance(self, entities, ctx, user_data=None) -> str:
        """Show account balance"""
        if not user_data:
            return "Unable to fetch balance. Please login first."

        billing = user_data.get("billing_info", {})
        card = user_data.get("card_info", {})
        
        outstanding = billing.get("current_outstanding", 0)
        min_due = billing.get("minimum_due", 0)
        due_date = billing.get("payment_due_date", "N/A")
        credit_limit = card.get("credit_limit", 0)
        available = card.get("available_credit", 0)

        return f"""💳 **Account Balance**

**Credit Card:** ••••{card.get('card_last4', 'XXXX')}
**Card Type:** {card.get('card_type', 'N/A')}

**Outstanding Amount:** ₹{outstanding:,}
**Minimum Due:** ₹{min_due:,}
**Payment Due Date:** {due_date}th of this month

**Credit Limit:** ₹{credit_limit:,}
**Available Credit:** ₹{available:,}

**Quick Actions:**
• Say "Pay my bill" to make payment
• Say "Convert to EMI" for installments
• Say "Show transactions" for recent activity"""

    def show_transactions(self, entities, ctx, user_data=None) -> str:
        """Show recent transactions"""
        if not user_data:
            return "Unable to fetch transactions. Please login first."

        transactions = user_data.get("transactions", [])
        
        if not transactions:
            return "No recent transactions found."

        txn_list = "📊 **Recent Transactions**\n\n"
        
        for txn in transactions[:5]:  # Show last 5
            txn_list += f"""**{txn.get('date')}**
• Merchant: {txn.get('merchant')}
• Amount: ₹{txn.get('amount'):,}
• Category: {txn.get('category')}
• Status: {txn.get('status')}

"""
        
        txn_list += "\n**Actions:**\n"
        txn_list += "• Say 'Dispute transaction TXN123' to dispute\n"
        txn_list += "• Say 'Convert ₹50000 to EMI' for installments"
        
        return txn_list

    def check_rewards(self, entities, ctx, user_data=None) -> str:
        """Show reward points"""
        if not user_data:
            return "Unable to fetch rewards. Please login first."

        rewards = user_data.get("rewards", {})
        
        points = rewards.get("total_points", 0)
        cashback = rewards.get("cashback_available", 0)
        expiring = rewards.get("points_expiring_soon", 0)
        expiry_date = rewards.get("expiry_date", "N/A")

        return f"""🎁 **Rewards Summary**

**Available Points:** {points:,} points
**Cashback Balance:** ₹{cashback:,.2f}
**Points Value:** ₹{(points * 0.25):,.2f}

**Expiring Soon:** {expiring:,} points
**Expiry Date:** {expiry_date}

**Redemption Options:**
• Statement credit (1000 pts = ₹250)
• Shopping vouchers
• Airline miles
• Hotel bookings

**Redeem Now:** Say "Redeem {points} points" """

    def block_card(self, entities, ctx, user_data=None) -> str:
        """Block credit card"""
        if not user_data:
            return "Unable to block card. Please login first."

        card_last4 = user_data["card_info"].get("card_last4", "1234")

        return f"""✅ **Card Blocked Successfully**

**Card:** ••••{card_last4}
**Reference:** {self._ref_id('BLK')}
**Time:** {datetime.now().strftime('%d-%m-%Y %I:%M %p')}

**Security Measures:**
• All transactions blocked immediately
• Online transactions disabled
• Card flagged in system

**Next Steps:**
• Replacement card dispatched in 3-5 days
• New card number assigned
• Track via app or SMS

**Need Help?** Call 1800-XXX-XXXX (24/7)"""

    def convert_to_emi(self, entities, ctx, user_data=None) -> str:
        """Convert purchase to EMI"""
        amt = entities.get("amount", 50000)
        tenure = entities.get("tenure", 12)
        rate = 15.0

        monthly_rate = rate / (12 * 100)
        emi = (amt * monthly_rate * (1 + monthly_rate) ** tenure) / ((1 + monthly_rate) ** tenure - 1)
        total_interest = (emi * tenure) - amt
        processing_fee = 199 + (199 * 0.18)

        return f"""✅ **EMI Conversion Successful**

**Transaction Details:**
• Amount: ₹{amt:,}
• Tenure: {tenure} months
• Interest Rate: {rate}% p.a.
• Processing Fee: ₹{processing_fee:.0f} (inc. GST)

**Monthly Payment:**
• EMI Amount: ₹{emi:,.0f}
• Starts From: Next billing cycle

**Cost Breakdown:**
• Principal: ₹{amt:,}
• Total Interest: ₹{total_interest:,.0f}
• **Total Payable:** ₹{(emi * tenure):,.0f}

**Reference:** {self._ref_id('EMI')}

**Important:** Cannot be reversed once confirmed"""

    def make_payment(self, entities, ctx, user_data=None) -> str:
        """Make bill payment"""
        if not user_data:
            amt = entities.get("amount", 5000)
        else:
            billing = user_data["billing_info"]
            amt = entities.get("amount", billing.get("minimum_due", 5000))

        method = entities.get("method", "UPI").upper()

        return f"""✅ **Payment Initiated**

**Payment Details:**
• Amount: ₹{amt:,}
• Method: {method}
• Transaction ID: {self._ref_id('PAY')}
• Date & Time: {datetime.now().strftime('%d-%m-%Y %I:%M %p')}

**Status:** ✅ Processing

**What Happens Next:**
• SMS/Email confirmation once posted
• Available credit increases after posting
• Late fees/interest adjusted automatically

**Timeline:** Credit within 2-4 hours for UPI/Net Banking"""

    def dispute_transaction(self, entities, ctx, user_data=None) -> str:
        """Dispute a transaction"""
        txn_id = entities.get("transaction_id", entities.get("txn_id", "UNKNOWN"))
        amount = entities.get("amount")
        reason = entities.get("reason", "Not specified")

        amount_line = f"• Amount: ₹{amount:,}\n" if amount else ""

        return f"""⚠️ **Transaction Dispute Logged**

**Transaction ID:** {txn_id}
{amount_line}**Reason:** {reason}
**Reference Number:** {self._ref_id('DIS')}

**Next Steps:**
• Review starts within 2 working days
• You may get a call for details
• Provisional reversal in 7-10 days (if eligible)

**Important:**
• Don't confirm OTPs for unknown transactions
• Block card if compromised: "Block my card"

**Investigation Timeline:** 7-10 working days"""

    def setup_autopay(self, entities, ctx, user_data=None) -> str:
        """Setup autopay"""
        autopay_type = entities.get("autopay_type", "minimum_due")
        debit_date = entities.get("debit_date", "due_date")

        autopay_label = "Minimum Amount Due" if autopay_type == "minimum_due" else "Total Amount Due"

        return f"""✅ **AutoPay Setup Successful**

**AutoPay Details:**
• Debit Type: {autopay_label}
• Debit Date: {debit_date}
• Bank Account: Registered primary account
• Reference ID: {self._ref_id('AUT')}

**How It Works:**
• Amount auto-debited every billing cycle
• SMS/Email before each debit
• You can still make manual payments

**Note:** Ensure sufficient balance 24 hours before debit date

**To change:** Say "Change my autopay settings"""

    def request_statement(self, entities, ctx, user_data=None) -> str:
        """Request statement"""
        period = entities.get("period", "last_month")
        delivery_mode = entities.get("mode", "email")

        period_map = {
            "last_month": "Last Month's Statement",
            "current": "Current Unbilled Statement",
            "last_3_months": "Last 3 Months",
        }
        period_label = period_map.get(period, "Last Month's Statement")

        return f"""📄 **Statement Request Submitted**

**Details:**
• Period: {period_label}
• Delivery Mode: {delivery_mode.upper()}
• Request ID: {self._ref_id('STM')}

**Delivery Timelines:**
• Email: Within few minutes
• App download: Almost instant
• Physical copy: 5-7 working days

Statement will be sent to your registered {delivery_mode}."""

    def activate_card(self, entities, ctx, user_data=None) -> str:
        """Activate credit card"""
        last4 = entities.get("last4") or (user_data["card_info"].get("card_last4") if user_data else "XXXX")

        return f"""✅ **Card Activated Successfully**

**Card:** ••••{last4}
**Activation Time:** {datetime.now().strftime('%d-%m-%Y %I:%M %p')}
**Reference ID:** {self._ref_id('ACT')}

**You Can Now:**
• Make online and offline purchases
• Add card to wallets (Google Pay, Apple Pay)
• Set transaction limits in app

**Security Tips:**
• Never share CVV, PIN or OTP
• Enable transaction alerts
• Set spending limits

**Next Step:** Set your PIN via ATM or app"""

    def increase_limit(self, entities, ctx, user_data=None) -> str:
        """Request credit limit increase"""
        if user_data:
            current_limit = user_data["card_info"]["credit_limit"]
        else:
            current_limit = 100000

        requested_increase = entities.get("requested_increase")
        if requested_increase:
            new_limit = current_limit + requested_increase
        else:
            new_limit = int(current_limit * 1.2)

        return f"""📈 **Credit Limit Increase Request Received**

**Current Limit:** ₹{current_limit:,}
**Proposed New Limit:** ₹{new_limit:,}
**Request ID:** {self._ref_id('LIM')}

**What Happens Next:**
• Income & repayment history check
• Credit bureau verification
• May need updated income documents
• Decision within 3-5 working days

**Note:** Final approved limit may vary based on assessment"""

    def change_address(self, entities, ctx, user_data=None) -> str:
        """Change address"""
        new_address = entities.get("address", "New address not provided")
        pincode = entities.get("pincode", "")

        return f"""📬 **Address Change Request Logged**

**New Address:**
{new_address}
{f'Pincode: {pincode}' if pincode else ''}

**Request ID:** {self._ref_id('ADR')}

**Verification:**
• Address proof required
• KYC verification may be needed
• May receive verification call

**Timeline:** Update in 1-3 working days

**Upload address proof:** Via app or website"""

    def redeem_rewards(self, entities, ctx, user_data=None) -> str:
        """Redeem reward points"""
        if user_data:
            rewards = user_data["rewards"]
            points = entities.get("points", rewards["total_points"])
        else:
            points = entities.get("points", 1000)

        cashback_value = points / 4  # 1 point = ₹0.25

        mode = entities.get("mode", "statement_credit")

        return f"""🎁 **Reward Redemption Successful**

**Redemption Details:**
• Points Redeemed: {points:,}
• Value: ₹{cashback_value:,.2f}
• Mode: {mode.replace('_', ' ').title()}
• Reference ID: {self._ref_id('RWD')}

**Credit Timelines:**
• Statement credit: 2-3 working days
• Vouchers: Instant via SMS/Email
• Partner miles: 3-7 working days

**Note:** Redemptions cannot be reversed once processed"""

    def enable_international(self, entities, ctx, user_data=None) -> str:
        """Enable international transactions"""
        countries = entities.get("countries", "All countries")
        duration = entities.get("duration", "30 days")

        return f"""🌍 **International Usage Enabled**

**Activation Details:**
• Enabled For: {countries}
• Duration: {duration}
• Reference ID: {self._ref_id('INT')}

**Charges:**
• Currency markup: 3.5% + GST
• Total: ~4.13% on foreign transactions

**Important Tips:**
• Always choose LOCAL currency at merchant
• Inform bank of travel dates
• Keep customer care number handy
• Monitor SMS alerts

**To disable:** Say "Disable international usage"

**Active from:** Immediately"""