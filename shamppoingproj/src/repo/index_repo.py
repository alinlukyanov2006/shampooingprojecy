from typing import Dict, List
from src.indexer.invertedindex import InvertedIndex

class IndexMemoryRepo:

    def __init__(self):
        self._inv_index: Dict[str, Dict[str, int]] = {}
        self._docs: List[str] = []
        self._tfidf: Dict[str, Dict[str, float]] = {}


    def set_from_inverted(self, inv: InvertedIndex, tfidf_index: Dict[str, Dict[str, float]]):

        self._inv_index = {w: dict(files) for w, files in inv.index.items()}
        self._docs = inv.documents()
        self._tfidf = tfidf_index

    def postings(self, word: str) -> Dict[str, int]:
        return self._inv_index.get(word, {})

    def vocab(self) -> List[str]:
        return sorted(self._inv_index.keys())

    def documents(self) -> List[str]:
        return list(self._docs)

    def tfidf_for_word(self, word: str) -> Dict[str, float]:
        return self._tfidf.get(word, {})



