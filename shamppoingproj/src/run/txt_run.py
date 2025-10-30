from src.filter.lemmatization_filter import LemmatizationFilter
from src.run.base_run import BaseRun
from src.reader.text_reader import TextReader
from src.filter.lowercase_filter import LowercaseFilter
from src.filter.punctuation_filter import PunctuationFilter
from src.filter.stopwords_filter import StopwordsFilter
from src.tokenizer.tokenizer import Tokenizer
from create_logs.logger import Logger

log = Logger.get(__name__)

class TextRun(BaseRun):
    def __init__(self) -> None:
        self._reader = TextReader()
        self._lower = LowercaseFilter()
        self._punct = PunctuationFilter()
        self._lemma = LemmatizationFilter()
        self._stop = StopwordsFilter()
        self._tok = Tokenizer()

    def run(self, source: str, stopwords_file: str = "stopwords.txt") -> list[str]:
        log.debug("TextRun: raw query='%s'", source)
        text = self._read_source(source)
        text = self._normalize_text(text, stopwords_file)
        tokens = self._tokenize_text(text)
        log.info("TextRun: processed query tokens=%s", tokens)
        return tokens


    def _read_source(self, source: str) -> str:
        return self._reader.read(source)

    def _normalize_text(self, text: str, stopwords_file: str) -> str:
        text = self._lower.filtering(text)
        text = self._punct.filtering(text)
        text = self._lemma.filtering(text)
        return self._stop.filtering(text, stopwords_file)

    def _tokenize_text(self, text: str) -> list[str]:
        return self._tok.tokenize(text)
