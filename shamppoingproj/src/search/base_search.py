from abc import ABC, abstractmethod
from typing import List, Tuple, Optional

class BaseSearch(ABC):
    @abstractmethod
    def process_query(self, q: str) -> List[str]: ...
    @abstractmethod
    def search(self, query: str, top_k: Optional[int] = None, include_zero: bool = False) -> List[Tuple[str, float]]: ...
