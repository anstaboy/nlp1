import streamlit as st
from summarizer import tfidf_summarize
from keywords import extract_keywords
from mcq_generator import generate_mcqs

st.set_page_config(
    page_title="Study Notes Generator",
    page_icon="📘",
    layout="wide"
)

st.markdown(
    """
    <style>
    .block-container { padding-top: 1.5rem; }
    textarea { font-size: 15px !important; }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Study Notes + MCQ Generator")
st.caption("Paste textbook content → get notes, keywords, and MCQs using lightweight NLP")

# --- Layout ---
left, right = st.columns([2.2, 1])

with left:
    text = st.text_area(
        "Paste textbook text here",
        height=360,
        placeholder="Paste 1–2 pages of textbook content here..."
    )

with right:
    st.subheader("Settings")

    summary_lines = st.slider("Summary bullet points", 3, 15, 8)
    keyword_count = st.slider("Number of keywords", 5, 30, 15)
    mcq_count = st.slider("Number of MCQs", 3, 15, 7)

    st.write("")
    generate_btn = st.button("Generate", use_container_width=True)

# --- Generate Output ---
if generate_btn:
    if not text.strip():
        st.error("Please paste textbook text first.")
    else:
        with st.spinner("Generating notes, keywords, and MCQs..."):
            summary = tfidf_summarize(text, num_sentences=summary_lines)
            keywords = extract_keywords(text, num_keywords=keyword_count)
            mcqs = generate_mcqs(text, keywords, num_questions=mcq_count)

        st.divider()

        tab1, tab2, tab3 = st.tabs(["Summary Notes", "Key Terms", "MCQs"])

        # --- Summary Tab ---
        with tab1:
            st.subheader("Bullet Notes")
            for i, s in enumerate(summary, 1):
                st.write(f"{i}. {s}")

            summary_text = "\n".join([f"{i}. {s}" for i, s in enumerate(summary, 1)])
            st.download_button(
                "Download Summary",
                data=summary_text,
                file_name="summary_notes.txt"
            )

        # --- Keywords Tab ---
        with tab2:
            st.subheader("Key Terms")
            st.write(", ".join(keywords))

            keyword_text = "\n".join([f"{i}. {k}" for i, k in enumerate(keywords, 1)])
            st.download_button(
                "Download Keywords",
                data=keyword_text,
                file_name="keywords.txt"
            )

        # --- MCQ Tab ---
        with tab3:
            st.subheader("Generated MCQs")

            for i, q in enumerate(mcqs, 1):
                st.markdown(f"### Q{i}. {q['question']}")
                for j, opt in enumerate(q["options"], 1):
                    st.write(f"{j}) {opt}")

            answer_key = "\n".join([f"Q{i}: {q['answer']}" for i, q in enumerate(mcqs, 1)])

            st.markdown("### Answer Key")
            st.text(answer_key)

            st.download_button(
                "Download MCQs + Answers",
                data=answer_key,
                file_name="mcqs_answer_key.txt"
            )