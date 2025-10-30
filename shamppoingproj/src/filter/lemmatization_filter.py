from src.filter.filter import Filter
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag, word_tokenize
from nltk.corpus import wordnet
class LemmatizationFilter(Filter):
    def _wn_pos(self, tag: str):
        if tag.startswith('J'):
            return wordnet.ADJ
        if tag.startswith('V'):
            return wordnet.VERB
        if tag.startswith('N'):
            return wordnet.NOUN
        if tag.startswith('R'):
            return wordnet.ADV
        return None

    def filtering(self, text: str) -> str:
        lem = WordNetLemmatizer()
        tokens = word_tokenize(text)
        tagged = pos_tag(tokens)

        out = []
        for w, tag in tagged:
            pos = self._wn_pos(tag)
            base = lem.lemmatize(w, pos) if pos else lem.lemmatize(w)
            v = lem.lemmatize(w, 'v')
            n = lem.lemmatize(w, 'n')
            chosen = min({base, v, n}, key=len)
            out.append(chosen)
        return " ".join(out)