# ALSHA-Core

A local AI-powered diagnostic tool for Arch Linux. ALSHA-Core integrates with system logs to identify critical errors and provides structured, step-by-step remediation procedures using local LLMs.

## Features

- **Security Analysis:** Evaluates shell commands for potential system risks using a custom scoring system.
- **Log Diagnostics:** Parses system logs via `journalctl` to identify recent critical failures.
- **Local Inference:** Utilizes `llama-cpp-python` for private, offline error analysis.
- **Structured Output:** Enforces JSON schemas to provide consistent, actionable recovery steps.
- **Persistent History:** Maintains a local log of all analyzed errors and suggested fixes.

## Prerequisites

- Python 3.10+
- Access to `journalctl` (systemd)
- A GGUF-formatted model (e.g., Qwen 2.5 1.5B)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/aMark-Dev/alsha-core.git
   cd alsha-core
   ```
2. Setup virtual environment:

   ```Bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```Bash
   pip install llama-cpp-python typer rich
   ```
---

## Usage

- Analyze Command Safety
    ```Bash
    python main.py analyze "rm -rf /"
    ```

- Fetch and Diagnose System Errors
   ``` Bash
    python main.py fetch-error
    ```
- View History
    ```Bash
    python main.py view-history --limit 10
    ```

## Architecture
- **main.py:** CLI implementation using Typer.

- **core.py:** Logic for log fetching, safety analysis, and data persistence.

- **conf.py:** Configuration for the LLM loader.
