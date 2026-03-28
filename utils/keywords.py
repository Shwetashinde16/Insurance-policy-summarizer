from sklearn.feature_extraction.text import TfidfVectorizer

def extract_keywords(text):

    tfidf = TfidfVectorizer(stop_words="english", max_features=10)

    X = tfidf.fit_transform([text])

    return tfidf.get_feature_names_out()