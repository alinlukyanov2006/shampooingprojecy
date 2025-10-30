from src.filter.filter import Filter


class PunctuationFilter(Filter):
    def filtering(self, text: str) -> str:
        text = text.translate(str.maketrans('', '', ',.!?"'))
        return text

