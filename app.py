import streamlit as st
from utils.pdf_extractor import extract_text
from utils.preprocessing import clean_text, get_sentences
from utils.summarizer import summarize
from utils.keywords import extract_keywords
from utils.ner import load_model, get_entities
from utils.risk_analyzer import analyze_risk
from utils.clause_highlighter import highlight_risky_sentences


# PAGE CONFIG
st.set_page_config(
    page_title="– Insurance Policy Analyzer",
    page_icon="📄",
    layout="wide"
)


# SIDEBAR
with st.sidebar:

    st.title("📄 Policy Summarizer")

    st.write(" Insurance Policy Analyzer")

    st.markdown("---")

    st.subheader("Features")

    st.write("✔ Policy Summarization")
    st.write("✔ Keyword Extraction")
    st.write("✔ Named Entity Detection")
    st.write("✔ Risk Analysis")
    st.write("✔ Risky Clause Detection")

    st.markdown("---")

    st.write("Built with")
    st.write("Python • NLTK • spaCy • Streamlit")


# CUSTOM UI STYLING
st.markdown("""
<style>

/* MAIN PAGE TEXT */
section.main {
    color: black !important;
}

/* ALL TEXT INSIDE MAIN CONTENT */
section.main p,
section.main span,
section.main label,
section.main div {
    color: black !important;
}

/* SIDEBAR BACKGROUND */
section[data-testid="stSidebar"] {
    background-color: #0f172a;
}
/* KEEP SIDEBAR TEXT WHITE */
section[data-testid="stSidebar"] * {
    color: white !important;
}

/* YOUR CUSTOM BOXES */
.summary-box{
    # background:white;
    # padding:25px;
    # border-radius:12px;
    color:black;
}

.keyword-box{
    # background:#e8f0ff;
    # padding:20px;
    # border-radius:12px;
    color:black;
}

.entity-box{
    # background:#fff3e0;
    # padding:20px;
    # border-radius:12px;
    color:black;
}

.upload-box{
    # border:2px dashed #90caf9;
    # padding:30px;
    # border-radius:12px;
    # background:white;
    color:black;
}
div[data-testid="stAlert"] {
    color: black !important;
}

</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown(
'<p class="main-title">📄 PolicyPro – Insurance Policy Analyzer</p>',
unsafe_allow_html=True
)

st.markdown(
'<p class="sub-text">Upload an insurance policy PDF and get summary, keywords, entities and risk insights.</p>',
unsafe_allow_html=True
)


# SUMMARY LENGTH CONTROL
summary_length = st.slider(
    "Select Summary Length (sentences)",
    min_value=3,
    max_value=15,
    value=5
)


# FILE UPLOAD
st.markdown('<div class="upload-box">', unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "📤 Upload Insurance Policy PDF",
    type=["pdf"],
    help="Upload a PDF insurance document"
)

st.markdown('</div>', unsafe_allow_html=True)


# PROCESS DOCUMENT
if uploaded_file:

    with st.spinner("🔍 Analyzing policy document..."):

        text = extract_text(uploaded_file)

        text = clean_text(text)

        nlp = load_model()

        sentences = get_sentences(text, nlp)

        summary = summarize(sentences, summary_length)

        keywords = extract_keywords(text)

        entities = get_entities(text, nlp)

        risk_level = analyze_risk(text)

        risky_clauses = highlight_risky_sentences(sentences)


    st.success("✅ Policy processed successfully!")


    # RISK LEVEL DISPLAY
    st.subheader("⚠ Policy Risk Level")

    if "Low" in risk_level:
        st.success(risk_level)

    elif "Moderate" in risk_level:
        st.warning(risk_level)

    else:
        st.error(risk_level)


    # SUMMARY + KEYWORDS
    col1, col2 = st.columns(2)


    # SUMMARY
    with col1:

        st.subheader("📌 Policy Summary")

        st.markdown('<div class="summary-box">', unsafe_allow_html=True)

        for line in summary:
            st.write("•", line)

        st.markdown('</div>', unsafe_allow_html=True)

        summary_text = "\n".join(summary)

        st.download_button(
            label="⬇ Download Summary",
            data=summary_text,
            file_name="policy_summary.txt",
            mime="text/plain"
        )


    # KEYWORDS
    with col2:

        st.subheader("🔑 Important Keywords")

        st.markdown('<div class="keyword-box">', unsafe_allow_html=True)

        for word in keywords:
            st.write("•", word)

        st.markdown('</div>', unsafe_allow_html=True)


    # ENTITIES
    st.subheader("🏷 Named Entities Detected")

    st.markdown('<div class="entity-box">', unsafe_allow_html=True)

    if entities:
        for entity, label in entities:
            st.write(f"**{entity}** → {label}")
    else:
        st.write("No named entities detected.")

    st.markdown('</div>', unsafe_allow_html=True)


    # RISKY CLAUSES
    st.subheader("⚠ Risky Clauses Detected")

    if risky_clauses:

        for clause in risky_clauses:

            st.markdown(
                f"""
                <div style="
                background:#ffebee;
                padding:12px;
                border-radius:8px;
                margin-bottom:8px;
                border-left:5px solid red;
                ">
                {clause}
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.success("No risky clauses detected.")


    # FULL TEXT
    with st.expander("📄 View Extracted Policy Text"):
        st.write(text[:3000])
        
    # streamlit run app.py