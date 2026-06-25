"""CLI entry point for the Jarvis autonomous agent.

Usage:
    python jarvis.py activate voice

The ``activate voice`` command starts the autonomous loop using the
VoiceInterface for input and output. It falls back to a simple console
prompt if a microphone is not available.
"""

import argparse
from ai_agent.loop import AutonomousLoop
from ai_agent.voice import VoiceInterface

def voice_input_provider():
    """Capture spoken input via VoiceInterface.listen().
    If listening fails, fall back to a text prompt.
    """
    try:
        return VoiceInterface.listen()
    except Exception:
        return input("You (voice fallback): ")

def main():
    parser = argparse.ArgumentParser(prog="jarvis", description="Jarvis autonomous AI agent CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    activate_parser = subparsers.add_parser("activate", help="Activate a mode")
    activate_parser.add_argument("mode", choices=["voice"], help="Mode to activate")

    args = parser.parse_args()

    if args.command == "activate" and args.mode == "voice":
        loop = AutonomousLoop(input_provider=voice_input_provider)
        # Override loop's voice attribute so tests/other code can monkey‑patch if needed
        loop.voice = VoiceInterface
        loop.run()

if __name__ == "__main__":
    main()
