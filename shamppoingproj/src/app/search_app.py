import os
from dotenv import load_dotenv
from create_logs.logger import Logger
from src.indexer.invertedindex import InvertedIndex
from src.optimizer.tfidf import TFIDFCalculator
from src.repo.index_repo import IndexMemoryRepo
from src.search.search_engine import SearchEngine

log = Logger.get(__name__)

class SearchApp:
    def __init__(self) -> None:
        load_dotenv()
        self.sample_texts = os.getenv("SAMPLE_TEXT") or "sample_texts"
        self.stopwords_file = os.getenv("STOPWORDSTXT") or "stop_words/stopwords.txt"
        log.info("APP: config SAMPLE_TEXT=%s | STOPWORDS=%s", self.sample_texts, self.stopwords_file)

        self.inv = InvertedIndex()
        self.repo = IndexMemoryRepo()
        self.engine: SearchEngine | None = None

    def build_indexes(self) -> None:
        self.inv.create_index(self.sample_texts, stopwords_file=self.stopwords_file)
        tfidf_index = TFIDFCalculator(self.inv).compute_tfidf()
        self.repo.set_from_inverted(self.inv, tfidf_index)
        self.engine = SearchEngine(self.repo, self.stopwords_file)

    def run_query(self, query: str, top_k: int | None = None, include_zero: bool = True):
        if self.engine is None:
            self.build_indexes()
        results = self.engine.search(query=query, top_k=top_k, include_zero=include_zero)
        return sorted(results, key=lambda x: x[1], reverse=True)
