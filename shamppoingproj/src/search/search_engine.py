from typing import Dict, List, Tuple, Optional
from src.run.txt_run import TextRun
from src.tokenizer.tokenizer import Tokenizer
from create_logs.logger import Logger
from src.search.base_search import BaseSearch

log = Logger.get(__name__)

class SearchEngine(BaseSearch):
    def __init__(self, repo, stopwords_file: str = "stopwords.txt"):
        self.repo = repo
        self.stopwords_file = stopwords_file
        self.tok = Tokenizer()

    def process_query(self, q: str) -> List[str]:
        log.debug("search: raw query='%s'", q)
        runner = TextRun()
        tokens = runner.run(q, self.stopwords_file)
        log.info("search: processed tokens=%s", tokens)
        return tokens

    def search(self, query: str, top_k: Optional[int] = None, include_zero: bool = False) -> List[Tuple[str, float]]:
        tokens = self.process_query(query)
        scores = self._score_tokens(tokens)
        if include_zero:
            self._pad_zero_scores(scores)
        ranked = self._rank_scores(scores, top_k)
        log.info("search: results=%d, best_score=%.6f", len(ranked), ranked[0][1] if ranked else 0.0)
        return ranked


    def _score_tokens(self, tokens: List[str]) -> Dict[str, float]:
        scores: Dict[str, float] = {}
        for w in tokens:
            for doc, s in self.repo.tfidf_for_word(w).items():
                scores[doc] = scores.get(doc, 0.0) + s
        return scores

    def _pad_zero_scores(self, scores: Dict[str, float]) -> None:
        for doc in self.repo.documents():
            scores.setdefault(doc, 0.0)

    def _rank_scores(self, scores: Dict[str, float], top_k: Optional[int]) -> List[Tuple[str, float]]:
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return ranked[:top_k] if top_k is not None else ranked
