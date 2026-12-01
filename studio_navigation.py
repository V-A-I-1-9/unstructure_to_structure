import streamlit as st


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
