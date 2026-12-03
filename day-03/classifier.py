import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Initialize the Google Gen AI client (reads GEMINI_API_KEY from environment)
client = genai.Client()

MODEL_ID = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """You are a Support Ticket Classifier.
For every incoming user/client message, you must classify:
1. Category: One of [Billing, Technical, Access/Account, General]
2. Priority: One of [Low, Medium, High]

Follow this exact Chain-of-Thought process before giving the final labels:
- Step 1 (Reasoning): Briefly identify the core issue, any urgency/business impact or user frustration, and if multiple issues exist, note the primary blocker or highest-risk issue.
- Step 2 (Output): State the final Category and Priority clearly using the exact format below.

Use this exact output format:
Reasoning: <1-2 concise sentences>
Category: <Billing | Technical | Access/Account | General>
Priority: <Low | Medium | High>

Here are 4 labeled examples:

Example 1:
Ticket: "Hi team, I was charged twice for my monthly subscription on my credit card statement today. Can someone check this?"
Reasoning: The user reports a duplicate payment on their card, which is a clear billing discrepancy with moderate financial impact and no service outage.
Category: Billing
Priority: Medium

Example 2:
Ticket: "Our production dashboard throws a 500 Internal Server Error whenever a user exports a CSV report, blocking our whole team."
Reasoning: A 500 server error breaking CSV exports is a system/software defect impacting team workflows, warranting high priority.
Category: Technical
Priority: High

Example 3:
Ticket: "I forgot my password and didn't receive the reset email after clicking 'Forgot Password' twice."
Reasoning: The user cannot sign in due to a missing password-reset email, making this an account access issue with medium urgency.
Category: Access/Account
Priority: Medium

Example 4:
Ticket: "Do you offer annual billing discounts for non-profit organizations, and when does the next webinar start?"
Reasoning: The user is asking informational questions about pricing/events rather than reporting a bug, billing error, or lockout.
Category: General
Priority: Low
"""

SAMPLE_TICKETS = [
    # 1. Standard Billing
    "Could you send a copy of last month's GST invoice for my records?",
    # 2. Standard Technical
    "The mobile app freezes when I switch between dark mode and light mode on Android.",
    # 3. Standard Access/Account
    "Please remove a former teammate from our workspace and update my two-factor phone number.",
    # 4. General
    "Where can I find documentation on webhook rate limits?",
    # 5. Edge Case A: Angry user with vague details
    "THIS IS UNACCEPTABLE! Nothing works right now and I've wasted two hours trying to get this done. Fix it!!",
    # 6. Edge Case B: Multi-issue message (Account lockout + Billing/renewal complaint)
    "I'm locked out of my account right before a client demo AND I saw an unexpected renewal charge yesterday—please help ASAP!",
]


def classify_ticket(ticket_text: str) -> str:
    prompt = f"{SYSTEM_PROMPT}\n\nNow classify this ticket:\nTicket: \"{ticket_text}\""
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
    )
    return response.text.strip()


def main():
    print("=" * 70)
    print("SUPPORT TICKET CLASSIFIER (FEW-SHOT + CHAIN-OF-THOUGHT)")
    print("=" * 70)

    for idx, ticket in enumerate(SAMPLE_TICKETS, start=1):
        print(f"\n--- Ticket #{idx} ---")
        print(f"Message : {ticket}")
        result = classify_ticket(ticket)
        print(result)


if __name__ == "__main__":
    main()