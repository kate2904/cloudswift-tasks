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
Message: "My card was billed twice for this month's subscription."
Reasoning: A duplicate charge is a billing issue that needs timely resolution without blocking active system access.
Category: Billing
Priority: Medium

Example 2:
Message: "Production exports fail with a 500 error and our whole team is blocked."
Reasoning: A server error blocking a team workflow is a technical problem with high urgency.
Category: Technical
Priority: High

Example 3:
Message: "I cannot log into my account and never received the password reset email."
Reasoning: Being locked out of an account prevents access and has medium urgency.
Category: Access/Account
Priority: Medium

Example 4:
Message: "Do you offer annual billing discounts or documentation on roles?"
Reasoning: Asking about plans and documentation is a routine inquiry with low urgency.
Category: General
Priority: Low

Now classify this message:
Message: "{ticket}"
"""

SAMPLE_TICKETS = [
    "Can you share a PDF copy of last month's invoice?",
    "The chart on the analytics page takes a long time to render on Chrome.",
    "Please remove a former contractor's access from our workspace.",
    "Where can I find your onboarding guide for new users?",
    "NOTHING WORKS RIGHT NOW AND THIS IS SO FRUSTRATING!!",
    "I'm locked out of my account AND I noticed an unexpected charge on my statement!",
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