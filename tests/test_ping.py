"""The ping tool and extension register without starting a model."""

import asyncio

from holix_test_agent.extension import get_agent_extension
from holix_test_agent.tool import FrameworkPingTool


def test_holix_root_is_the_sibling_checkout() -> None:
    from holix_test_agent.holix_path import holix_root

    root = holix_root()
    assert root is not None
    assert (root / "core" / "tools" / "base.py").is_file()


def test_ping_returns_pong() -> None:
    tool = FrameworkPingTool()
    assert asyncio.run(tool.execute(text="привет")) == "pong: привет"
    assert asyncio.run(tool.execute()) == "pong"


def test_run_script_reads_profile_and_task() -> None:
    from run import parse_args

    assert parse_args([]) == ("default", "вызови framework_ping с текстом привет")
    assert parse_args(["--profile", "work", "привет"]) == ("work", "привет")


def test_extension_registers_the_tool_and_command() -> None:
    class Registry:
        def __init__(self) -> None:
            self.tools = []

        def register(self, tool) -> None:
            self.tools.append(tool)

    extension = get_agent_extension()
    registry = Registry()
    extension.register_tools(registry, agent=None)
    commands: list = []
    extension.register_slash_commands(commands)
    assert registry.tools[0].name == "framework_ping"
    assert commands[0].command == "/ping"
    assert "framework_ping" in extension.augment_system_prompt("default")
