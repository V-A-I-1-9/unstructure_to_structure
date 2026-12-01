import streamlit as st

from studio_ui import apply_style, masthead

st.set_page_config(page_title="About · Unstruct2Struct", page_icon="✳")
apply_style()
masthead()
st.page_link("app.py", label="Workspace", icon=":material/arrow_back:")
st.title("About Unstruct2Struct")
st.write("Built by Vaibhav MS to turn rough source material into reusable documents.")
st.subheader("Choose how your source is processed")
st.write(
    "Organize notes groups existing lines by heading. Python outline parses source code and reports where its imports and definitions appear. Format Python cleans up formatting and exports a Python file. All three run inside the app without model calls."
)
st.write(
    "The four AI transformations send your source to Groq. Action plans and blueprints include suggestions; check proposed estimates, technologies and deadlines before using them."
)
st.subheader("Take your result with you")
st.write(
    "Switch between Markdown, JSON and plain-text bullets or download a copy. The current result belongs to your browser session. Download it before closing or reloading the tab."
)
st.link_button(
    "View the source on GitHub", "https://github.com/V-A-I-1-9/unstructure_to_structure"
)
