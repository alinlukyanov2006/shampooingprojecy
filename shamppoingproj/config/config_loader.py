from __future__ import annotations
import os
from create_logs.logger import Logger

log = Logger.get(__name__)

_DEFAULT_CONFIG = {
    "reader": {
        "default_encoding": "utf-8",
        "detect_by_extension": True,
        "types": {
            "txt":  {"type": "text"},
            "md":   {"type": "text"},
            "json": {"type": "json", "join_separator": " "},
            "csv":  {"type": "csv", "delimiter": ",", "join_separator": " "},
            "html": {"type": "html", "strip_tags": True},
        },
    }
}

def _load_yaml(path: str) -> dict:
    """Attempt to load YAML if PyYAML is installed; otherwise return {}."""
    try:
        import yaml  # type: ignore
    except Exception:
        log.warning("Config: PyYAML not installed; using defaults.")
        return {}

    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except FileNotFoundError:
        log.warning("Config: %s not found; using defaults.", path)
        return {}
    except Exception as e:
        log.error("Config: failed to load %s: %s; using defaults.", path, e)
        return {}

def load_config() -> dict:
    path = os.path.join("config", "config.yaml")
    data = _load_yaml(path)

    # shallow-merge with defaults
    cfg = _DEFAULT_CONFIG.copy()
    if isinstance(data, dict):
        reader_defaults = _DEFAULT_CONFIG["reader"]
        reader_user = data.get("reader", {})

        merged_reader = {**reader_defaults, **reader_user}

        # merge nested 'types'
        types_defaults = reader_defaults.get("types", {}).copy()
        types_user = reader_user.get("types", {}) if isinstance(reader_user, dict) else {}
        types_defaults.update(types_user)
        merged_reader["types"] = types_defaults

        cfg["reader"] = merged_reader

    return cfg

def get_reader_config() -> dict:
    return load_config().get("reader", _DEFAULT_CONFIG["reader"])
