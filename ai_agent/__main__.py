"""Entry point for the autonomous AI agent.

Running ``python -m ai_agent`` will start the persistent loop.
"""

from .loop import AutonomousLoop

if __name__ == "__main__":
    loop = AutonomousLoop()
    loop.run()
