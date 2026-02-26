from rake_nltk import Rake


def extract_keywords(text, num_keywords=15):
    rake = Rake()
    rake.extract_keywords_from_text(text)

    keywords = rake.get_ranked_phrases()
    return keywords[:num_keywords]