import streamlit as st

from modules.dataset_intelligence.profiling import (
    load_file,
    profile_dataframe,
    remove_duplicates,
)

st.set_page_config(page_title="PoisonGuard AI", page_icon="🛡️", layout="wide")

# Prototype login only. Replaced with secure user storage in a later review.
DEMO_USER = "admin"
DEMO_PASSWORD = "poisonguard"


def login_page():
    st.title("PoisonGuard AI")
    st.caption("An agentic framework for secure and adaptive dataset curation")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Sign in", type="primary")

    if submitted:
        if username == DEMO_USER and password == DEMO_PASSWORD:
            st.session_state["logged_in"] = True
            st.rerun()
        else:
            st.error("Invalid username or password.")


def upload_page():
    st.header("Upload Dataset")
    uploaded = st.file_uploader("Choose a CSV or XLSX file", type=["csv", "xlsx"])

    if uploaded is None:
        st.info("Upload a dataset to begin.")
        return

    try:
        df = load_file(uploaded)
    except Exception as error:
        st.error(f"Could not read the file: {error}")
        return

    st.session_state["dataset"] = df
    st.success(f"Loaded {uploaded.name}: {len(df):,} rows and {df.shape[1]} columns.")
    st.subheader("Preview (first 20 rows)")
    st.dataframe(df.head(20), use_container_width=True, hide_index=True)


def intelligence_page():
    st.header("Dataset Intelligence")
    df = st.session_state.get("dataset")

    if df is None:
        st.info("Upload a dataset first, then return to this page.")
        return

    report = profile_dataframe(df)
    cleaned, removed = remove_duplicates(df)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Rows", f"{report['rows']:,}")
    c2.metric("Columns", report["columns"])
    c3.metric("Duplicate rows", f"{report['duplicates']:,}")
    c4.metric("Quality score", f"{report['quality']} / 100")

    st.success(f"Duplicate removal would keep {len(cleaned):,} rows and remove {removed:,}. The original file is unchanged.")

    st.subheader("Column profile")
    st.dataframe(report["column_info"], use_container_width=True, hide_index=True)


def planned_page(title: str):
    st.header(title)
    st.info("This module is planned for Review 3.")


def main():
    if not st.session_state.get("logged_in", False):
        login_page()
        return

    with st.sidebar:
        st.markdown("### 🛡️ PoisonGuard AI")
        page = st.radio(
            "Navigate",
            [
                "Upload Dataset",
                "Dataset Intelligence",
                "Security",
                "Optimization",
                "Model Training",
                "Version History",
            ],
            label_visibility="collapsed",
        )
        st.divider()
        if st.button("Sign out"):
            st.session_state.clear()
            st.rerun()

    if page == "Upload Dataset":
        upload_page()
    elif page == "Dataset Intelligence":
        intelligence_page()
    else:
        planned_page(page)


main()