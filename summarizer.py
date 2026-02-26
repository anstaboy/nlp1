import nltk
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


def tfidf_summarize(text, num_sentences=7):
    sentences = nltk.sent_tokenize(text)

    if len(sentences) <= num_sentences:
        return sentences

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(sentences)

    scores = np.array(tfidf_matrix.sum(axis=1)).flatten()

    ranked_sentences = sorted(
        ((score, sent, idx) for idx, (score, sent) in enumerate(zip(scores, sentences))),
        reverse=True
    )

    top_sentences = sorted(ranked_sentences[:num_sentences], key=lambda x: x[2])

    return [sent for _, sent, _ in top_sentences]