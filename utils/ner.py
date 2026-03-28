import spacy

def load_model():

    return spacy.load("en_core_web_sm")


def get_entities(text, nlp):

    doc = nlp(text)

    return [(ent.text, ent.label_) for ent in doc.ents]