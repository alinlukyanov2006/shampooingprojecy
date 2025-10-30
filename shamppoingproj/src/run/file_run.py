from src.filter.lemmatization_filter import LemmatizationFilter
from src.run.base_run import BaseRun
from src.reader.file_reader import FileReader
from src.filter.lowercase_filter import LowercaseFilter
from src.filter.punctuation_filter import PunctuationFilter
from src.filter.stopwords_filter import StopwordsFilter
from src.tokenizer.tokenizer import Tokenizer
from create_logs.logger import Logger

log = Logger.get(__name__)

class FileRun(BaseRun):
    def __init__(self) -> None:
        self._reader = FileReader()
        self._lower = LowercaseFilter()
        self._punct = PunctuationFilter()
        self._lemma = LemmatizationFilter()
        self._stop = StopwordsFilter()
        self._tok = Tokenizer()

    def run(self, source: str, stopwords_file: str = "stopwords.txt") -> list[str]:
        log.info("FileRun: start processing file %s", source)
        try:
            text = self._read_source(source)
            text = self._normalize_text(text, stopwords_file)
            tokens = self._tokenize_text(text)
            log.debug("FileRun: tokens after filtering=%d", len(tokens))
            log.info("FileRun: finished %s", source)
            return tokens
        except Exception as e:
            log.error("FileRun: error processing %s: %s", source, e, exc_info=True)
            return []


    def _read_source(self, source: str) -> str:
        text = self._reader.read(source)
        log.debug("FileRun: raw text length=%d", len(text))
        return text

    def _normalize_text(self, text: str, stopwords_file: str) -> str:
        text = self._lower.filtering(text)
        text = self._punct.filtering(text)
        text = self._lemma.filtering(text)
        return self._stop.filtering(text, stopwords_file)

    def _tokenize_text(self, text: str) -> list[str]:
        return self._tok.tokenize(text)
