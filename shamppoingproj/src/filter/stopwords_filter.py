import os
from dotenv import load_dotenv
from src.filter.filter import Filter
from create_logs.logger import Logger
load_dotenv()
log = Logger.get(__name__)

class StopwordsFilter(Filter):
    def filtering(self, text: str, stopwords_file: str | None = None) -> str:
        path = stopwords_file or os.getenv("STOPWORDSTXT") or "stop_words/stopwords.txt"
        stopwords = self._load_stopwords(path)
        return self._remove_stopwords(text, stopwords)

    def _load_stopwords(self, path: str) -> set[str]:
        try:
            log.debug("StopwordsFilter: loading stopwords from %s", path)
            with open(path, "r", encoding="utf-8") as f:
                return set(f.read().split())
        except Exception as e:
            log.error("StopwordsFilter: failed reading %s: %s", path, e, exc_info=True)
            return set()

    def _remove_stopwords(self, text: str, stopwords: set[str]) -> str:
        return " ".join(w for w in text.split() if w not in stopwords)
