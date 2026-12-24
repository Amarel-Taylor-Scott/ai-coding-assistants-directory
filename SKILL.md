---
name: ai-coding-assistants-directory
description: Pure-stdlib CLI and machine-readable directory of AI coding assistants (CLI agents, IDE plugins, AI-native IDEs, autonomous agents, autocomplete engines, and code review bots).
---

# ai-coding-assistants-directory Skill

Use `ai-coding-assistants-directory` to query, filter (open-source, free tier, model-agnostic), and export structured metadata for public AI coding tools and terminal agents.

## Core Commands

```bash
pip install -e .
code-dir list --open-source --free
code-dir search mcp
code-dir export --format json > coding-assistants.json
python3 main.py generate
```

## Calibration and Multi-Silo Org Brain Integration

- Connect any MCP-capable coding assistant in this directory to a shared Multi-Silo Org Brain using [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) (`v0.8.0`) with continuous `0-100` analog confidence calibration (`70%` default usable confidence floor).
- [Teleion Labs](https://teleionlabs.com/): Your Org Brain is a combined graph and vector database that supercharges your bots and agents.
