import os
from collections import defaultdict
from typing import Dict, List, Iterable
from src.run.file_run import FileRun
from create_logs.logger import Logger
from src.indexer.base_index import BaseIndex

log = Logger.get(__name__)

class InvertedIndex(BaseIndex):
    def __init__(self):
        log.debug("InvertedIndex: initialize containers")
        self.index: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
        self._runner = FileRun()

    def create_index(self, folder_path: str, stopwords_file: str = "stopwords.txt"):
        log.info("InvertedIndex: building from folder %s", folder_path)
        files_count = 0
        terms_added = 0

        for filename in self._iter_txt_files(folder_path):
            full_path = self._join_path(folder_path, filename)
            tokens = self._tokens_for_file(full_path, stopwords_file)
            self._add_tokens(filename, tokens)
            files_count += 1
            terms_added += len(tokens)

        log.info("InvertedIndex: done. files=%d, postings_added=%d, vocab=%d",
                 files_count, terms_added, len(self.index))


    def _iter_txt_files(self, folder_path: str) -> Iterable[str]:
        for name in os.listdir(folder_path):
            if name.endswith(".txt"):
                yield name
            else:
                log.debug("InvertedIndex: skip non-txt %s", name)

    def _join_path(self, folder: str, name: str) -> str:
        return os.path.join(folder, name)

    def _tokens_for_file(self, file_path: str, stopwords_file: str) -> list[str]:
        return self._runner.run(file_path, stopwords_file)

    def _add_tokens(self, filename: str, tokens: list[str]) -> None:
        for word in tokens:
            self.index[word][filename] += 1


    def get_files_for_word(self, word: str) -> Dict[str, int]:
        return self.index.get(word, {})

    def vocabulary(self) -> List[str]:
        return sorted(self.index.keys())

    def documents(self) -> List[str]:
        docs = set()
        for postings in self.index.values():
            docs.update(postings.keys())
        return sorted(docs)
