"""
prompts.py
----------
Yeh file project ka "dimagh" hai. Is mein REUSABLE PROMPT TEMPLATES hain.

3 main concepts:
1. System prompt  -> LLM ko role aur rules dena
2. Few-shot       -> LLM ko 1 sample example dikhana taake style samajh jaaye
3. JSON output    -> LLM se fixed format mein jawab lena
"""

import json

# ---------------------------------------------------------------
# 1) BRAND TONES: har tone ke liye LLM ko instruction
# ---------------------------------------------------------------
TONES = {
    "Professional": "Use a formal, clear and confident tone. No slang, no emojis.",
    "Friendly": "Use a warm, conversational tone, like talking to a friend. A few emojis are okay.",
    "Funny": "Use a playful, witty tone with light humor and puns. Emojis are welcome.",
    "Luxury": "Use an elegant, premium and exclusive tone. Short, polished sentences.",
}

# ---------------------------------------------------------------
# 2) CONTENT TYPES: har type ka apna template
#    - task:    LLM ko kya likhna hai
#    - schema:  JSON ka format (keys)
#    - example: few-shot example (sample input + sample output)
# ---------------------------------------------------------------
CONTENT_TYPES = {
    "Blog Post": {
        "task": "Write a short blog post (about 250-300 words) with an engaging introduction, 2-3 sections and a conclusion.",
        "schema": {
            "title": "string",
            "introduction": "string",
            "sections": [{"heading": "string", "body": "string"}],
            "conclusion": "string",
            "tags": ["string"],
        },
        "example_input": "Topic: Benefits of drinking water | Tone: Friendly",
        "example_output": {
            "title": "Why Water Is Your Body's Best Friend 💧",
            "introduction": "We all know we should drink more water, but do we know why?",
            "sections": [
                {"heading": "More energy", "body": "Even mild dehydration can make you feel tired."},
                {"heading": "Better skin", "body": "Water helps keep your skin fresh and healthy."},
            ],
            "conclusion": "Keep a bottle nearby and sip through the day!",
            "tags": ["health", "hydration", "wellness"],
        },
    },
    "Social Media Caption": {
        "task": "Write 3 different short social media captions (Instagram style), each under 40 words, plus hashtags.",
        "schema": {
            "captions": ["string", "string", "string"],
            "hashtags": ["string"],
            "best_time_to_post": "string",
        },
        "example_input": "Topic: New coffee shop opening | Tone: Funny",
        "example_output": {
            "captions": [
                "Our coffee is so strong, it does your Monday for you ☕😎",
                "New in town and already brewing trouble. Come say hi!",
                "Espresso yourself. Grand opening this Saturday!",
            ],
            "hashtags": ["#CoffeeLovers", "#GrandOpening", "#ButFirstCoffee"],
            "best_time_to_post": "Weekday mornings, 8-10 AM",
        },
    },
    "Marketing Email": {
        "task": "Write a short marketing email with a catchy subject line, greeting, body (2 short paragraphs) and a call to action.",
        "schema": {
            "subject_line": "string",
            "greeting": "string",
            "body": "string",
            "call_to_action": "string",
            "sign_off": "string",
        },
        "example_input": "Topic: 20% off winter sale | Tone: Professional",
        "example_output": {
            "subject_line": "Your exclusive 20% winter discount is here",
            "greeting": "Dear Customer,",
            "body": "This winter, we are pleased to offer 20% off our entire collection. The offer is valid until the end of the month.",
            "call_to_action": "Shop the winter sale now",
            "sign_off": "Best regards,\nThe Team",
        },
    },
}


def build_system_prompt(tone: str, brand_name: str, brand_description: str) -> str:
    """SYSTEM PROMPT: LLM ko role + tone + brand + rules batata hai."""
    brand_info = ""
    if brand_name:
        brand_info = f"\nYou are writing for the brand '{brand_name}'."
        if brand_description:
            brand_info += f" About the brand: {brand_description}"

    return (
        "You are an expert marketing copywriter."
        f"{brand_info}\n"
        f"Tone rules: {TONES[tone]}\n"
        "Always reply with ONLY valid JSON. No extra text, no markdown, no backticks."
    )


def build_user_prompt(content_type: str, topic: str, tone: str) -> str:
    """USER PROMPT: task + JSON format + few-shot example + asal topic."""
    t = CONTENT_TYPES[content_type]
    return (
        f"Task: {t['task']}\n\n"
        f"Return JSON in exactly this format:\n{json.dumps(t['schema'], indent=2)}\n\n"
        # ---- Few-shot example ----
        "Here is an example:\n"
        f"Input: {t['example_input']}\n"
        f"Output: {json.dumps(t['example_output'], ensure_ascii=False)}\n\n"
        # ---- Asal request ----
        f"Now do the same for:\nInput: Topic: {topic} | Tone: {tone}\n"
        "Output:"
    )
