from html import escape
from pathlib import Path

import streamlit as st


def apply_style():
    st.html(Path(__file__).with_name("studio.css"))


def masthead(*, about):
    with st.container(
        key="studio_navigation",
        horizontal=True,
        horizontal_alignment="distribute",
        vertical_alignment="center",
    ):
        st.html(
            '<div class="studio-brand"><span aria-hidden="true" class="studio-mark">≡</span> Unstruct2Struct</div>'
        )
        if about:
            st.page_link("app.py", label="Workspace", icon=":material/arrow_back:")
        else:
            st.page_link("pages/02_About.py", label="About", icon=":material/info:")


def document_html(data):
    """Render source and model text as inert text inside a document."""

    def text(value):
        return escape(str(value))

    def body(value):
        if isinstance(value, list):
            if not value:
                return '<p class="quiet">None</p>'
            return (
                "<ul>" + "".join(f"<li>{body(item)}</li>" for item in value) + "</ul>"
            )
        if isinstance(value, dict):
            if "item" in value and "status" in value:
                return f"{text(value['item'])} <small>{text(value['status'])}</small>"
            return " · ".join(
                f"{text(key.replace('_', ' '))}: {text(detail)}"
                for key, detail in value.items()
            )
        return text(value)

    blocks = []

    def section(title, value):
        blocks.append(
            f"<section><h4>{text(title)}</h4><div>{body(value)}</div></section>"
        )

    for key, value in data.items():
        if key == "sections":
            for group in value:
                section(group["heading"], group["points"])
        else:
            section(key.replace("_", " ").capitalize(), value)

    return '<article class="studio-document">' + "".join(blocks) + "</article>"
