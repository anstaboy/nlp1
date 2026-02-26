from summarizer import tfidf_summarize
from keywords import extract_keywords
from mcq_generator import generate_mcqs


def load_text(filepath="sample_text.txt"):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def main():
    text = load_text()

    print("\n==============================")
    print(" STUDY NOTES GENERATOR (NLP) ")
    print("==============================\n")

    # 1) Summary Notes
    summary = tfidf_summarize(text, num_sentences=8)

    print("---- BULLET NOTES (SUMMARY) ----")
    for i, s in enumerate(summary, 1):
        print(f"{i}. {s}")

    # 2) Keywords
    keywords = extract_keywords(text, num_keywords=15)

    print("\n---- KEY TERMS ----")
    for i, kw in enumerate(keywords, 1):
        print(f"{i}. {kw}")

    # 3) MCQs
    mcqs = generate_mcqs(text, keywords, num_questions=7)

    print("\n---- MCQs ----")
    for i, q in enumerate(mcqs, 1):
        print(f"\nQ{i}. {q['question']}")
        for j, opt in enumerate(q["options"], 1):
            print(f"   {j}) {opt}")

    print("\n---- ANSWER KEY ----")
    for i, q in enumerate(mcqs, 1):
        print(f"Q{i}: {q['answer']}")

    print("\nDone.\n")


if __name__ == "__main__":
    main()