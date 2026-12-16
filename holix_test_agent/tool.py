"""One tool that proves the package is loaded."""

from __future__ import annotations

from core.framework import BaseTool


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
