"""Agent extension entry point."""

from __future__ import annotations

from core.framework import AgentExtensionBase, SlashCommandSpec

from holix_test_agent.tool import FrameworkPingTool


class TestAgentExtension(AgentExtensionBase):
    name = "test-agent"
    version = "0.1.0"
    requires_holix = ">=1.1.24"
    permissions = frozenset({"tools"})

    def register_tools(self, registry, agent) -> None:
        del agent
        registry.register(FrameworkPingTool())

    def register_slash_commands(self, commands: list) -> None:
        commands.append(
            SlashCommandSpec(
                command="/ping", description="Проверить тестового агента Holix"
            )
        )

    def augment_system_prompt(self, profile: str) -> str:
        del profile
        return (
            "Установлен тестовый агент Holix. "
            "Инструмент framework_ping возвращает pong и текст. "
            "Вызывай его, когда просят проверить фреймворк или сказать pong."
        )


def get_agent_extension() -> TestAgentExtension:
    return TestAgentExtension()
