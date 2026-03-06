import subprocess
from crewai.tools import tool


@tool("bash")
def bash(cmd: str) -> str:
    """Execute a shell command and return its stdout and stderr combined."""
    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True,
        timeout=30,
    )
    output = result.stdout + result.stderr
    return output if output else "(no output)"
