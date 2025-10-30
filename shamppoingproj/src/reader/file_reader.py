from __future__ import annotations
import os
import re
import csv
import json
from typing import Any
from src.reader.reader import Reader
from config.config_loader import get_reader_config
from create_logs.logger import Logger

log = Logger.get(__name__)

class FileReader(Reader):

    def __init__(self) -> None:
        cfg = get_reader_config()
        self._encoding: str = cfg.get("default_encoding", "utf-8")
        self._detect_by_ext: bool = bool(cfg.get("detect_by_extension", True))
        self._types_map: dict[str, dict] = dict(cfg.get("types", {}))


    def read(self, file_path: str, file_type: str | None = None) -> str:  # type: ignore[override]
        kind = (file_type or self._infer_type_by_ext(file_path) or "text").lower()

        if kind == "text":
            return self._read_text(file_path)
        if kind == "json":
            return self._read_json(file_path)
        if kind == "csv":
            return self._read_csv(file_path)
        if kind == "html":
            return self._read_html(file_path)

        log.warning("FileReader: unknown type '%s' for %s; using text fallback.", kind, file_path)
        return self._read_text(file_path)


    def _infer_type_by_ext(self, file_path: str) -> str | None:
        if not self._detect_by_ext:
            return None
        ext = os.path.splitext(file_path)[1].lower().lstrip(".")
        meta = self._types_map.get(ext)
        return meta.get("type") if isinstance(meta, dict) else None

    def _read_text(self, file_path: str) -> str:
        with open(file_path, "r", encoding=self._encoding, errors="ignore") as f:
            return f.read()

    def _read_json(self, file_path: str) -> str:
        sep = self._types_map.get("json", {}).get("join_separator", " ")
        try:
            with open(file_path, "r", encoding=self._encoding, errors="ignore") as f:
                data = json.load(f)
            flat_values = self._flatten_json_values(data)
            return sep.join(flat_values)
        except Exception as e:
            log.error("FileReader(JSON): %s -> %s; falling back to text", file_path, e)
            return self._read_text(file_path)

    def _flatten_json_values(self, data: Any) -> list[str]:
        out: list[str] = []
        if isinstance(data, dict):
            for v in data.values():
                out.extend(self._flatten_json_values(v))
        elif isinstance(data, list):
            for v in data:
                out.extend(self._flatten_json_values(v))
        else:
            if data is None:
                return out
            out.append(str(data))
        return out

    def _read_csv(self, file_path: str) -> str:
        cfg = self._types_map.get("csv", {})
        delimiter = (cfg.get("delimiter") or ",")
        sep = (cfg.get("join_separator") or " ")
        try:
            chunks: list[str] = []
            with open(file_path, "r", encoding=self._encoding, errors="ignore", newline="") as f:
                reader = csv.reader(f, delimiter=delimiter)
                for row in reader:
                    chunks.append(sep.join(cell for cell in row if cell is not None))
            return sep.join(chunks)
        except Exception as e:
            log.error("FileReader(CSV): %s -> %s; falling back to text", file_path, e)
            return self._read_text(file_path)

    def _read_html(self, file_path: str) -> str:
        try:
            raw = self._read_text(file_path)
            text = re.sub(r"<[^>]+>", " ", raw)  # להסיר תגיות
            text = re.sub(r"\s+", " ", text).strip()
            return text
        except Exception as e:
            log.error("FileReader(HTML): %s -> %s; falling back to text", file_path, e)
            return self._read_text(file_path)
