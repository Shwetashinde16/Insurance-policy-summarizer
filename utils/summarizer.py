import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

def summarize(sentences, top_n=5):

    vectorizer = TfidfVectorizer(stop_words="english")

    X = vectorizer.fit_transform(sentences)

    scores = np.sum(X.toarray(), axis=1)

    ranked = np.argsort(scores)[::-1]

    summary = [sentences[i] for i in ranked[:top_n]]

    return summary