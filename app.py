"""
app.py
------
Main app (Streamlit UI). Chalane ke liye:  streamlit run app.py

Flow:
User input -> prompts.py se prompt bano -> Gemini LLM -> JSON -> screen par dikhao
"""

import os
import json
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import TONES, CONTENT_TYPES, build_system_prompt, build_user_prompt

# ---------------------------------------------------------------
# 1) Setup: .env file se API key load karo
# ---------------------------------------------------------------
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")

st.set_page_config(page_title="AI Content Generator", page_icon="✍️", layout="centered")

if not API_KEY or "yahan" in API_KEY:
    st.error("API key nahi mili. .env file mein GEMINI_API_KEY likhein (GUIDE.md dekhein).")
    st.stop()

client = genai.Client(api_key=API_KEY)


# ---------------------------------------------------------------
# 2) LLM call function
# ---------------------------------------------------------------
def generate_content(system_prompt: str, user_prompt: str, temperature: float) -> dict:
    """Gemini ko prompt bhejta hai aur JSON (dict) wapas deta hai.
    Agar JSON ghalat aaye to ek dafa dobara try karta hai."""
    for attempt in range(2):
        response = client.models.generate_content(
            model=MODEL,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,       # System prompt
                temperature=temperature,                 # Creativity level
                response_mime_type="application/json",   # JSON mode
            ),
        )
        text = response.text.strip()
        # Kabhi kabhi LLM ```json ... ``` laga deta hai, usay hata do
        text = text.replace("```json", "").replace("```", "").strip()
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            if attempt == 1:
                raise ValueError("LLM ne valid JSON nahi diya:\n" + text)


# ---------------------------------------------------------------
# 3) Result ko achhe tareeqe se dikhane ke functions
# ---------------------------------------------------------------
def show_blog(d):
    st.header(d.get("title", ""))
    st.write(d.get("introduction", ""))
    for s in d.get("sections", []):
        st.subheader(s.get("heading", ""))
        st.write(s.get("body", ""))
    st.write(d.get("conclusion", ""))
    st.caption("Tags: " + ", ".join(d.get("tags", [])))


def show_captions(d):
    for i, c in enumerate(d.get("captions", []), 1):
        st.info(f"**Caption {i}:** {c}")
    st.write("**Hashtags:** " + " ".join(d.get("hashtags", [])))
    st.write("**Best time to post:** " + d.get("best_time_to_post", ""))


def show_email(d):
    st.write(f"**Subject:** {d.get('subject_line', '')}")
    st.divider()
    st.write(d.get("greeting", ""))
    st.write(d.get("body", ""))
    st.success(d.get("call_to_action", ""))
    st.text(d.get("sign_off", ""))


DISPLAY = {"Blog Post": show_blog, "Social Media Caption": show_captions, "Marketing Email": show_email}

# ---------------------------------------------------------------
# 4) UI (Streamlit)
# ---------------------------------------------------------------
st.title("✍️ AI Content Generator")
st.write("Topic likhein, content type aur tone chunein, aur AI aapke liye marketing content likhega.")

# Sidebar: brand settings
with st.sidebar:
    st.header("Brand settings")
    brand_name = st.text_input("Brand name (optional)", placeholder="e.g. Chai Wala Cafe")
    brand_desc = st.text_area("Brand description (optional)", placeholder="e.g. Karachi ka cozy cafe, desi chai aur snacks")
    temperature = st.slider("Creativity (temperature)", 0.0, 1.0, 0.7, 0.1,
                            help="Kam = zyada consistent, Zyada = zyada creative")
    show_prompt = st.checkbox("Prompt dikhao (viva demo ke liye)")

# Main inputs
topic = st.text_input("Topic", placeholder="e.g. Eid sale on all clothes")
col1, col2 = st.columns(2)
content_type = col1.selectbox("Content type", list(CONTENT_TYPES.keys()))
tone = col2.selectbox("Tone", list(TONES.keys()))

if st.button("Generate content", type="primary", use_container_width=True):
    if not topic.strip():
        st.warning("Pehle topic likhein.")
    else:
        system_prompt = build_system_prompt(tone, brand_name, brand_desc)
        user_prompt = build_user_prompt(content_type, topic, tone)

        if show_prompt:
            with st.expander("System prompt"):
                st.code(system_prompt)
            with st.expander("User prompt (few-shot ke saath)"):
                st.code(user_prompt)

        try:
            with st.spinner("AI likh raha hai..."):
                result = generate_content(system_prompt, user_prompt, temperature)

            tab1, tab2 = st.tabs(["Result", "JSON output"])
            with tab1:
                DISPLAY[content_type](result)
            with tab2:
                st.json(result)

            st.download_button(
                "Download JSON",
                data=json.dumps(result, indent=2, ensure_ascii=False),
                file_name="content.json",
                mime="application/json",
            )
        except Exception as e:
            st.error(f"Kuch ghalat hua: {e}")
            st.caption("Agar model ka error hai to terminal mein 'python check_models.py' chala kar .env mein model ka naam badlein.")
