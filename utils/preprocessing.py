import re

def clean_text(text):

    text = re.sub(r"\n+", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def get_sentences(text, nlp):

    doc = nlp(text)

    return [sent.text for sent in doc.sents]