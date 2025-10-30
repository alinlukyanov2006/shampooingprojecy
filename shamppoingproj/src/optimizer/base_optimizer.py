from abc import ABC, abstractmethod
from typing import Dict

class BaseOptimizer(ABC):
    @abstractmethod
    def compute_tfidf(self) -> Dict[str, Dict[str, float]]: ...
