"""Find the Holix checkout. The package ``core`` lives there, not in this repo."""

from __future__ import annotations

import os
import sys
from pathlib import Path

_REPO = Path(__file__).resolve().parents[1]


def holix_root() -> Path | None:
    """Directory that contains the top-level package ``core``."""
    env = os.environ.get("HOLIX_ROOT", "").strip()
    if env:
        return Path(env).expanduser().resolve()
    sibling = _REPO.parent / "Holix"
    if (sibling / "core" / "__init__.py").is_file():
        return sibling.resolve()
    return None


def ensure_holix_importable() -> Path:
    """Put the Holix checkout on ``sys.path`` so ``import core`` works."""
    root = holix_root()
    if root is None or not (root / "core" / "tools" / "base.py").is_file():
        raise ImportError(
            "Пакет core лежит в репозитории Holix, не рядом с этим агентом. "
            "Положите Holix в соседний каталог или задайте HOLIX_ROOT."
        )
    entry = str(root)
    if entry not in sys.path:
        sys.path.insert(0, entry)
    return root
