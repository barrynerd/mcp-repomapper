#!/usr/bin/env python3
import sys
from pathlib import Path

# Target your local repository mapping server
SERVER_DIR = "/home/barry/tools/mcp-aider-repomapper"
if SERVER_DIR not in sys.path:
    sys.path.insert(0, SERVER_DIR)

try:
    from aider_mcp_server import get_repo_map
except ImportError as e:
    print(f"Failed to import server module: {e}")
    sys.exit(1)

# Define variables for validation
REPO_PATH = "/home/barry/projects/agenda-dist"

MODELS = [
"openrouter/anthropic/claude-3.5-sonnet",
    "openrouter/anthropic/claude-5-sonnet",
    "openrouter/google/gemini-3.1-flash-lite",
    "openrouter/google/gemini-flash-latest",
    "openrouter/openai/gpt-4o",
    "openrouter/deepseek/deepseek-chat"
    ]

BUDGETS = [512, 1024, 2048, 4096]

def run_validation():
    print(f"Evaluating repository map matrix against: {REPO_PATH}\n")
    print(f"| {'Target Model Identity':<30} | {'Budget':<6} | {'Lines':<6} | {'Char Count':<10} | {'Engine Status':<12} |")
    print(f"|{'-'*32}|{'-'*8}|{'-'*8}|{'-'*12}|{'-'*15}|")

    for model in MODELS:
        for budget in BUDGETS:
            try:
                # Execute tool call directly
                output = get_repo_map(root_dir=REPO_PATH, target_model=model, max_tokens=budget)
                
                # Catch internal strings thrown by catch blocks
                if output.startswith("Failure") or output.startswith("Error"):
                    status = "ERR_INTERNAL"
                    lines, chars = 0, 0
                elif output.startswith("Structure:"):
                    status = "EMPTY_MAP"
                    lines, chars = 0, len(output)
                else:
                    status = "SUCCESS"
                    lines = len(output.splitlines())
                    chars = len(output)
                
                print(f"| {model:<30} | {budget:<6} | {lines:<6} | {chars:<10} | {status:<12} |")
                
            except Exception as e:
                print(f"| {model:<30} | {budget:<6} | {'N/A':<6} | {'N/A':<10} | {f'CRASH: {type(e).__name__}':<12} |")

if __name__ == "__main__":
    run_validation()