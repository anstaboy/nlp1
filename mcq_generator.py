import random
import spacy
from nltk.corpus import wordnet as wn

nlp = spacy.load("en_core_web_sm")


def get_distractors_wordnet(word, max_distractors=3):
    distractors = set()

    synsets = wn.synsets(word)
    if not synsets:
        return []

    for syn in synsets:
        for lemma in syn.lemmas():
            candidate = lemma.name().replace("_", " ")
            if candidate.lower() != word.lower():
                distractors.add(candidate)

    distractors = list(distractors)
    random.shuffle(distractors)
    return distractors[:max_distractors]


def generate_mcqs(text, keywords, num_questions=7):
    doc = nlp(text)
    sentences = [sent.text.strip() for sent in doc.sents]

    mcqs = []
    used_keywords = set()

    for kw in keywords:
        if len(mcqs) >= num_questions:
            break

        if kw in used_keywords:
            continue

        # Find a sentence containing the keyword
        matching_sentence = None
        for s in sentences:
            if kw.lower() in s.lower() and len(s.split()) > 8:
                matching_sentence = s
                break

        if not matching_sentence:
            continue

        used_keywords.add(kw)

        question_text = matching_sentence.replace(kw, "_____")

        distractors = get_distractors_wordnet(kw, max_distractors=3)

        # If distractors are weak, use random keywords
        if len(distractors) < 3:
            extra = [k for k in keywords if k.lower() != kw.lower()]
            random.shuffle(extra)
            distractors += extra[: (3 - len(distractors))]

        options = distractors + [kw]
        options = list(set(options))
        random.shuffle(options)

        # Ensure 4 options
        if len(options) > 4:
            options = options[:4]
        elif len(options) < 4:
            while len(options) < 4:
                options.append(random.choice(keywords))

        random.shuffle(options)

        mcqs.append({
            "question": question_text,
            "options": options,
            "answer": kw
        })

    return mcqs