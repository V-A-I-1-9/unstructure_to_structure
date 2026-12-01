import os
from html import escape

import streamlit as st

from formatter import FORMATS, render
from schemas import CONTRACTS
from studio_ui import apply_style, document_html, masthead
from transformers import LIMIT, MODES, transform

st.set_page_config(
    page_title="Unstruct2Struct · Workspace", page_icon="✳", layout="wide"
)
apply_style()

EXAMPLES = {
    "Organize notes": "Field visit:\n• Interview the librarian on Friday\n• Record how books are returned\n\nOpen questions:\nWho approves a lost-book request?",
    "Format Python": "def total(items):\n return sum( item['price']*item['quantity'] for item in items )\n",
    "Python outline": "from pathlib import Path\n\nclass Notebook:\n    def read(self, path):\n        return Path(path).read_text()\n",
    "Action plan": "Our team has ten days to demo a library search tool. Build a search screen, test with five queries, and prepare a two-minute walkthrough.",
    "Project blueprint": "Students lose reading lists across chats. We want a searchable shelf for one class. Start with pasted links and titles.",
    "Requirements checklist": "Submit the report by Friday. Include setup instructions, a screenshot of search, and three test cases. The cover page is already finished.",
    "AI summary": "Team sync: Maya finished the search screen. Import is still blocked on a sample file. Ravi will send one on Thursday. We haven't picked a launch date.",
}
HINTS = {
    "Organize notes": "Group lines under existing headings and keep the original wording.",
    "Format Python": "Clean up spacing, indentation and line breaks with Ruff. Your code is never executed.",
    "Python outline": "Find imports, classes and functions with source line numbers. Code is never executed.",
    "Action plan": "Turn a goal into steps, deliverables and a time estimate.",
    "Project blueprint": "Describe the problem, audience, features and first release.",
    "Requirements checklist": "Extract tasks and their completion status.",
    "AI summary": "Group key facts, decisions and open questions under headings.",
}


def load_example():
    st.session_state.source = EXAMPLES[st.session_state.mode]


def groq_key():
    key = os.getenv("GROQ_API_KEY")
    if key:
        return key
    try:
        return st.secrets.get("GROQ_API_KEY")
    except FileNotFoundError:
        return None


SAMPLE_OUTPUT = {
    "Organize notes": (
        "Field visit",
        "Interview the librarian on Friday · Record how books are returned",
    ),
    "Format Python": (
        "Formatted Python",
        'return sum(item["price"] * item["quantity"] for item in items)',
    ),
    "Python outline": ("Notebook.read", "Method inside Notebook · lines 4–5"),
    "Action plan": (
        "Prepare the walkthrough",
        "Test five search queries, then record a two-minute demo.",
    ),
    "Project blueprint": (
        "First release",
        "A searchable shelf of reading links for one class.",
    ),
    "Requirements checklist": (
        "Report submission",
        "Pending · Include setup instructions and three test cases.",
    ),
    "AI summary": (
        "Open questions",
        "The launch date is undecided. Import is waiting on a sample file.",
    ),
}

masthead()
st.title("Structure studio")
st.write(
    "Shape rough notes, code and requirements into a document you can take with you."
)
left, right = st.columns([1, 1], gap="medium")
with left, st.container(key="source_panel"):
    st.header("Source")
    mode = st.selectbox("Transformation", MODES, key="mode")
    st.caption(HINTS[mode])
    key = groq_key() if mode in CONTRACTS else None
    needs_key = mode in CONTRACTS and not key
    if needs_key:
        st.info(
            "This AI mode needs GROQ_API_KEY in Streamlit Secrets or the app environment. Organize notes, Format Python and Python outline are available now."
        )
    source = st.text_area(
        "Source material",
        height=240,
        max_chars=LIMIT,
        key="source",
        placeholder="Paste Python code here…"
        if mode in ("Format Python", "Python outline")
        else "Paste your source here…",
    )
    action, sample = st.columns(2)
    submit = action.button(
        "Transform",
        icon=":material/arrow_forward:",
        type="primary",
        disabled=needs_key or not source.strip(),
        width="stretch",
    )
    sample.button(
        "Try example",
        on_click=load_example,
        disabled=bool(source) and source not in EXAMPLES.values(),
        width="stretch",
        help="Load the selected example into a blank editor, or replace an earlier example.",
    )
    if mode in CONTRACTS:
        st.caption("Transform sends this source to Groq.")
    else:
        st.caption("Processed by this app without an AI request.")
    if submit:
        try:
            previous = st.session_state.get("result")
            if not previous or (mode, source) != (previous["mode"], previous["source"]):
                with st.spinner("Structuring source…"):
                    data = transform(mode, source, key)
                st.session_state.result = {"mode": mode, "source": source, "data": data}
        except ValueError as exc:
            st.error(str(exc))

with right, st.container(key="result_panel"):
    st.header("Result")
    result = st.session_state.get("result")
    if not result:
        title, excerpt = SAMPLE_OUTPUT[mode]
        st.html(
            f'<aside class="studio-example"><small>Example output · {escape(mode)}</small><h4>{escape(title)}</h4><p>{escape(excerpt)}</p></aside>'
        )
        st.caption("Your result will appear here when you transform a source.")
    else:
        st.caption(result["mode"])
        if (mode, source) != (result["mode"], result["source"]):
            st.info(
                "Showing the previous result. Select Transform to use the current source."
            )
        with st.container(key="output_body"):
            if result["mode"] == "Format Python":
                content = result["data"]["code"]
                extension, mime = "py", "text/x-python"
                st.code(content, language="python", wrap_lines=True)
            else:
                preview, export = st.tabs(["Document", "Export source"])
                with preview:
                    st.html(document_html(result["data"]))
                with export:
                    fmt = st.segmented_control(
                        "File format", list(FORMATS), default="Markdown", required=True
                    )
                    content = render(result["data"], fmt)
                    extension, mime = FORMATS[fmt]
                    st.code(
                        content,
                        language={"JSON": "json", "Markdown": "markdown"}.get(fmt),
                        wrap_lines=True,
                        height=260,
                    )
        stem = result["mode"].lower().replace(" ", "-")
        st.download_button(
            "Download " + extension.upper(),
            content,
            file_name=f"{stem}.{extension}",
            mime=mime,
            on_click="ignore",
            icon=":material/download:",
        )
st.divider()
st.page_link("pages/02_About.py", label="About this tool", icon=":material/info:")
