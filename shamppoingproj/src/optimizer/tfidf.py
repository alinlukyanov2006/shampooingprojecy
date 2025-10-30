import math
from typing import Dict
from create_logs.logger import Logger
from src.optimizer.base_optimizer import BaseOptimizer
from src.indexer.base_index import BaseIndex
log = Logger.get(__name__)
class TFIDFCalculator(BaseOptimizer):
    def __init__(self, inverted_index: BaseIndex):
        self.index = inverted_index
        self.N = len(inverted_index.documents())
        log.debug("TFIDF: corpus size N=%d", self.N)
        self.doc_lengths = self.calculate_doc_lengths()

    def calculate_doc_lengths(self) -> Dict[str, int]:
        lengths: Dict[str, int] = {}
        for word, files in self.index.index.items():
            for filename, count in files.items():
                lengths[filename] = lengths.get(filename, 0) + count
        log.debug("TFIDF: doc lengths computed for %d docs", len(lengths))
        return lengths

    def compute_tfidf_score(self) -> Dict[str, Dict[str, float]]:
        tfidf_index: Dict[str, Dict[str, float]] = {}

        for word in self.index.vocabulary():
            files = self.index.get_files_for_word(word)
            df = len(files)
            if df == 0:
                continue

            idf = math.log(self.N / df, 10)
            tfidf_index[word] = {}

            for filename, count in files.items():
                total_words = self.doc_lengths.get(filename, 1)
                tf = count / total_words
                score = tf * idf
                tfidf_index[word][filename] = round(score, 6)

        log.info("TFIDF: built tfidf for %d terms", len(tfidf_index))
        return tfidf_index
