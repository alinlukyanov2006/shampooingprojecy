from abc import ABC, abstractmethod

class BaseRun(ABC):
    @abstractmethod
    def run(self, source, stopwords_file: str = "stopwords.txt") -> list[str]:
        pass
