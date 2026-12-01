import streamlit as st

from mode_guide import EXAMPLES, HINTS, SAMPLE_OUTPUT
from schemas import CONTRACTS
from studio_navigation import masthead
from studio_ui import apply_style
from transformers import MODES

st.set_page_config(page_title="About · Unstruct2Struct", page_icon="✳")
apply_style()
# Keep the editor draft when its widgets are absent on this page.
for field in ("source", "mode"):
    if field in st.session_state:
        st.session_state[field] = st.session_state[field]
masthead(about=True)
st.title("About Unstruct2Struct")
st.write(
    "A workspace for turning rough notes, requirements and Python code into documents you can use. Built by Vaibhav MS."
)
st.header("Why use it?")
st.write(
    "A meeting note can mix a decision, an unfinished task and a suggestion in one paragraph. A checklist makes the status of each item visible. A summary helps you brief someone who missed the meeting. Choose the output that fits what you need to do next."
)
st.header("How it works")
st.markdown("""
1. **Choose a transformation.** Paste up to 16,000 characters, or load the example for that mode.
2. **Select Transform.** Notes and Python tools process the source on the app server. The four AI modes send the submitted text to Groq and check that the response has the fields the mode requires.
3. **Review and export.** Read the document, then open **Export source** for Markdown, JSON or plain-text bullets. Format Python offers a downloadable Python file. Switching formats reuses the result.
""")
st.header("Features and examples")
st.write(
    "Open a mode to see what you can paste and an excerpt of the result. AI wording can vary."
)
for mode in MODES:
    with st.expander(mode):
        st.write(HINTS[mode])
        st.caption(
            "Uses Groq"
            if mode in CONTRACTS
            else "Runs on the app server without an AI request"
        )
        st.markdown("**Example input**")
        st.code(
            EXAMPLES[mode],
            language="python" if mode in {"Python outline", "Format Python"} else None,
            wrap_lines=True,
        )
        title, excerpt = SAMPLE_OUTPUT[mode]
        st.markdown("**Example output excerpt**")
        st.text(f"{title}\n{excerpt}")
st.header("Working with your result")
st.write(
    "Editing the source keeps the previous result visible until you transform again. Download the version you want before closing or reloading the tab. For AI plans and blueprints, review proposed technologies and time estimates against your actual constraints."
)
st.link_button(
    "Source code on GitHub", "https://github.com/V-A-I-1-9/unstructure_to_structure"
)
