#!/usr/bin/env python3
"""Run the Holix test agent on one task, without the holix command.

Usage:
    python run.py вызови framework_ping с текстом привет
    python run.py --profile default что такое 2+2
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from holix_test_agent.holix_path import ensure_holix_importable  # noqa: E402

ensure_holix_importable()

DEFAULT_TASK = "вызови framework_ping с текстом привет"


def parse_args(argv: list[str]) -> tuple[str, str]:
    """Return the profile name and the task text."""
    args = list(argv)
    profile = "default"
    if args and args[0] == "--profile":
        if len(args) < 2 or not args[1].strip():
            raise SystemExit("После --profile нужно имя профиля.")
        profile = args[1].strip()
        args = args[2:]
    task = " ".join(args).strip() or DEFAULT_TASK
    return profile, task


async def run(profile: str, task: str) -> str:
    """Build the profile agent, attach the ping tool, and return the answer."""
    from core.framework import build_agent  # Holix checkout: core/framework.py

    from holix_test_agent.extension import get_agent_extension

    agent, _container = await build_agent(profile, execution_mode="react")
    try:
        get_agent_extension().register_tools(agent.tools, agent)
        return await agent.run(task, "holix-test-agent")
    finally:
        await agent.close()


def main() -> None:
    profile, task = parse_args(sys.argv[1:])
    try:
        answer = asyncio.run(run(profile, task))
    except KeyboardInterrupt:
        raise SystemExit(130) from None
    print(answer)


if __name__ == "__main__":
    main()
