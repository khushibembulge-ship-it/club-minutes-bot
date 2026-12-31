import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import streamlit as st

load_dotenv(override=True)

st.set_page_config(page_title="College Club Minutes Bot", page_icon="📝")
st.title("College Club Minutes Bot")
st.write("Paste your rough meeting notes below to turn them into clean, structured minutes.")

notes = st.text_area(
    "Rough meeting notes:",
    height=200,
    placeholder="e.g., decided budget 15000 for fest, rahul to talk to hod for auditorium...",
)

if st.button("Generate Minutes"):
    if not notes.strip():
        st.warning("Please paste some meeting notes before clicking Generate Minutes.")
    elif not os.getenv("GEMINI_API_KEY"):
        st.error("API key is missing. Add GEMINI_API_KEY to your .env file and restart the app.")
    else:
        try:
            with st.spinner("Formatting your minutes..."):
                client = genai.Client()
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=notes,
                    config=types.GenerateContentConfig(
                        system_instruction=(
                            "Turn these rough college club notes into clean, structured "
                            "meeting minutes with: Summary, Decisions Made, and Action Items "
                            "(with owners)."
                        ),
                    ),
                )

            st.subheader("Meeting Minutes")
            st.markdown(response.text)

            # Stretch: Show token count and estimated cost
            usage = response.usage_metadata
            if usage:
                in_tokens = usage.prompt_token_count or 0
                out_tokens = usage.candidates_token_count or 0
                # Estimated Flash-Lite pricing: $0.10 / 1M input, $0.40 / 1M output
                cost_usd = (in_tokens / 1_000_000) * 0.10 + (out_tokens / 1_000_000) * 0.40
                cost_inr = cost_usd * 85
                st.caption(
                    f"Tokens used: {in_tokens} in / {out_tokens} out  |  "
                    f"Estimated cost: ${cost_usd:.6f} (~₹{cost_inr:.4f})"
                )

        except Exception:
            st.error("Could not generate minutes right now. Please check your API key or internet connection and try again.")