"""One tool that proves the package is loaded."""

from __future__ import annotations

from holix_test_agent.holix_path import ensure_holix_importable

ensure_holix_importable()
from core.tools.base import BaseTool  # noqa: E402


class FrameworkPingTool(BaseTool):
    """Return a fixed pong so a turn can show the tool ran."""

    def __init__(self) -> None:
        super().__init__()
        self.name = "framework_ping"
        self.description = (
            "Проверка фреймворка Holix. Возвращает pong и переданный текст."
        )
        self.risk_level = "no"
        self.parameters = {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "Текст, который нужно вернуть после pong.",
                }
            },
            "required": ["text"],
        }

    async def execute(self, text: str = "", **kwargs: object) -> str:
        del kwargs
        body = str(text or "").strip()
        if not body:
            return "pong"
        return f"pong: {body}"
