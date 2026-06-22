"""AI Coding Assistants Directory — curated registry.

A catalog of AI coding tools: terminal/CLI agents, IDE plugins, AI-native IDEs,
autonomous agents, autocomplete engines, and code-review bots. Entries are public
products/projects catalogued with links — no third-party code is vendored here.

Each entry records: name, vendor, category, where it runs (editors/CLI), whether
it is model-agnostic (lets you bring your own model/key), whether it is
open-source, whether it has a free tier, license, and a link. Specs reflect
public info at time of writing — verify against the source. Curation is
best-effort and community-correctable via PRs; uncertain fields are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    cli_agent = "cli_agent"
    ide_plugin = "ide_plugin"
    ai_ide = "ai_ide"
    autonomous = "autonomous"
    autocomplete = "autocomplete"
    code_review = "code_review"

    @property
    def label(self) -> str:
        return {
            "cli_agent": "Terminal / CLI Agents",
            "ide_plugin": "IDE / Editor Plugins",
            "ai_ide": "AI-Native IDEs",
            "autonomous": "Autonomous / Background Agents",
            "autocomplete": "Autocomplete Engines",
            "code_review": "Code Review Bots",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    vendor: str
    category: Category
    editors: str               # where it runs, e.g. "CLI", "VS Code, JetBrains"
    license: str               # "proprietary" for closed tools
    model_agnostic: bool = False   # lets you bring your own model / API key
    open_source: bool = False
    free_tier: bool = False
    repo: str = ""
    homepage: str = ""
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public AI coding tools (links only; no code vendored).
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Terminal / CLI agents ---
    Tool("Claude Code", "Anthropic", Category.cli_agent, "CLI, VS Code, JetBrains", "proprietary",
         free_tier=False, homepage="https://docs.anthropic.com/en/docs/claude-code",
         note="Agentic coding in the terminal and IDEs (Claude models).",
         tags=("agentic", "terminal")),
    Tool("OpenAI Codex CLI", "OpenAI", Category.cli_agent, "CLI", "Apache-2.0",
         open_source=True, repo="https://github.com/openai/codex",
         note="Open-source terminal coding agent.", tags=("agentic", "open-source")),
    Tool("Gemini CLI", "Google", Category.cli_agent, "CLI", "Apache-2.0",
         open_source=True, free_tier=True, repo="https://github.com/google-gemini/gemini-cli",
         note="Open-source terminal agent with a generous free tier (Gemini).",
         tags=("agentic", "free")),
    Tool("Aider", "Paul Gauthier (community)", Category.cli_agent, "CLI", "Apache-2.0",
         model_agnostic=True, open_source=True, repo="https://github.com/Aider-AI/aider",
         note="Pair-programming in the terminal; works with many models; git-aware.",
         tags=("git", "byo-model")),
    Tool("Goose", "Block", Category.cli_agent, "CLI, desktop", "Apache-2.0",
         model_agnostic=True, open_source=True, repo="https://github.com/block/goose",
         note="Extensible open agent with MCP support; bring your own LLM.",
         tags=("mcp", "byo-model")),
    Tool("gptme", "Erik Bjäreholt (community)", Category.cli_agent, "CLI", "MIT",
         model_agnostic=True, open_source=True, repo="https://github.com/gptme/gptme",
         note="Terminal agent with tools (shell, files, browser).", tags=("tools",)),
    Tool("Qodo Command", "Qodo", Category.cli_agent, "CLI", "proprietary",
         free_tier=True, homepage="https://www.qodo.ai",
         note="CLI agent in the Qodo (formerly CodiumAI) suite.", tags=("agents",)),

    # --- IDE / editor plugins ---
    Tool("Cline", "Cline (community)", Category.ide_plugin, "VS Code", "Apache-2.0",
         model_agnostic=True, open_source=True, free_tier=True,
         repo="https://github.com/cline/cline",
         note="Autonomous coding agent in VS Code; bring your own API key.",
         tags=("agentic", "byo-model", "mcp")),
    Tool("Roo Code", "Roo (community)", Category.ide_plugin, "VS Code", "Apache-2.0",
         model_agnostic=True, open_source=True, free_tier=True,
         repo="https://github.com/RooCodeInc/Roo-Code",
         note="Cline fork with multi-mode agents; BYO model.", tags=("agentic", "byo-model")),
    Tool("Continue", "Continue", Category.ide_plugin, "VS Code, JetBrains", "Apache-2.0",
         model_agnostic=True, open_source=True, free_tier=True,
         repo="https://github.com/continuedev/continue",
         note="Open-source autopilot; configure any model/provider.",
         tags=("byo-model", "open-source")),
    Tool("Cody", "Sourcegraph", Category.ide_plugin, "VS Code, JetBrains", "Apache-2.0",
         open_source=True, free_tier=True, repo="https://github.com/sourcegraph/cody",
         note="Codebase-aware assistant with strong context.", tags=("context", "search")),
    Tool("GitHub Copilot", "GitHub / Microsoft", Category.ide_plugin, "VS Code, JetBrains, Neovim, ...", "proprietary",
         free_tier=True, homepage="https://github.com/features/copilot",
         note="Most widely-used assistant; chat + agent mode + autocomplete.",
         tags=("autocomplete", "chat", "agent")),
    Tool("Amazon Q Developer", "AWS", Category.ide_plugin, "VS Code, JetBrains, CLI", "proprietary",
         free_tier=True, homepage="https://aws.amazon.com/q/developer",
         note="Assistant + agent with AWS integration; free tier available.",
         tags=("aws", "agent")),
    Tool("JetBrains AI Assistant / Junie", "JetBrains", Category.ide_plugin, "JetBrains IDEs", "proprietary",
         free_tier=True, homepage="https://www.jetbrains.com/ai",
         note="In-IDE assistant (AI Assistant) + agent (Junie).", tags=("jetbrains",)),
    Tool("Gemini Code Assist", "Google", Category.ide_plugin, "VS Code, JetBrains, Cloud", "proprietary",
         free_tier=True, homepage="https://cloud.google.com/products/gemini/code-assist",
         note="Google's assistant with a free individual tier.", tags=("google", "free")),
    Tool("Augment Code", "Augment", Category.ide_plugin, "VS Code, JetBrains, Vim", "proprietary",
         homepage="https://www.augmentcode.com",
         note="Context engine tuned for large codebases.", tags=("context", "large-repo")),
    Tool("Refact.ai", "Refact", Category.ide_plugin, "VS Code, JetBrains", "BSD-3-Clause",
         model_agnostic=True, open_source=True, free_tier=True,
         repo="https://github.com/smallcloudai/refact",
         note="Open-source, self-hostable assistant + agent.", tags=("self-host", "open-source")),
    Tool("Twinny", "rjmacarthy (community)", Category.ide_plugin, "VS Code", "MIT",
         model_agnostic=True, open_source=True, free_tier=True,
         repo="https://github.com/twinnydotdev/twinny",
         note="Free, private, local-first VS Code assistant (Ollama/llama.cpp).",
         tags=("local", "private")),

    # --- AI-native IDEs ---
    Tool("Cursor", "Anysphere", Category.ai_ide, "Standalone (VS Code fork)", "proprietary",
         free_tier=True, homepage="https://cursor.com",
         note="Popular AI-first editor; agent, tab autocomplete, codebase chat.",
         tags=("editor", "agent")),
    Tool("Windsurf", "Windsurf (Codeium)", Category.ai_ide, "Standalone (VS Code fork)", "proprietary",
         free_tier=True, homepage="https://windsurf.com",
         note="AI IDE with the Cascade agent flow.", tags=("editor", "cascade")),
    Tool("Zed", "Zed Industries", Category.ai_ide, "Standalone", "GPL-3.0 / AGPL (app)",
         model_agnostic=True, open_source=True, free_tier=True,
         repo="https://github.com/zed-industries/zed",
         note="Fast open-source editor with built-in AI (agent + assistant).",
         tags=("fast", "open-source", "rust")),
    Tool("Trae", "ByteDance", Category.ai_ide, "Standalone (VS Code fork)", "proprietary",
         free_tier=True, homepage="https://www.trae.ai",
         note="AI IDE with agent + builder mode.", tags=("editor",)),
    Tool("PearAI", "PearAI (community)", Category.ai_ide, "Standalone (VS Code fork)", "Apache-2.0 / mixed",
         open_source=True, free_tier=True, repo="https://github.com/trypear/pearai-app",
         note="Open-source AI editor aggregating several tools.", tags=("open-source",)),

    # --- Autonomous / background agents ---
    Tool("Devin", "Cognition", Category.autonomous, "Cloud / Slack", "proprietary",
         homepage="https://devin.ai",
         note="Autonomous software engineer for end-to-end tasks.", tags=("autonomous", "cloud")),
    Tool("OpenHands", "All Hands AI", Category.autonomous, "Web, CLI, Docker", "MIT",
         model_agnostic=True, open_source=True, free_tier=True,
         repo="https://github.com/All-Hands-AI/OpenHands",
         note="Open platform for autonomous dev agents (formerly OpenDevin).",
         tags=("open-source", "autonomous")),
    Tool("Sweep", "Sweep", Category.autonomous, "GitHub / JetBrains", "proprietary",
         free_tier=True, homepage="https://sweep.dev",
         note="Turns issues/PRs into code changes.", tags=("github", "issues")),
    Tool("GitHub Copilot Coding Agent", "GitHub", Category.autonomous, "GitHub", "proprietary",
         homepage="https://github.com/features/copilot",
         note="Assign issues to a background agent that opens PRs.", tags=("github", "background")),
    Tool("Replit Agent", "Replit", Category.autonomous, "Replit (web)", "proprietary",
         free_tier=True, homepage="https://replit.com/ai",
         note="Build and deploy apps from a prompt in the browser.", tags=("web", "deploy")),

    # --- Autocomplete engines ---
    Tool("Codeium", "Windsurf (Codeium)", Category.autocomplete, "VS Code, JetBrains, Neovim, ...", "proprietary",
         free_tier=True, homepage="https://codeium.com",
         note="Free autocomplete + chat across many editors.", tags=("free", "autocomplete")),
    Tool("Tabnine", "Tabnine", Category.autocomplete, "VS Code, JetBrains, ...", "proprietary",
         free_tier=True, homepage="https://www.tabnine.com",
         note="Privacy-focused completion; self-hosting options.", tags=("privacy", "enterprise")),
    Tool("Supermaven", "Supermaven (Cursor)", Category.autocomplete, "VS Code, JetBrains, Neovim", "proprietary",
         free_tier=True, homepage="https://supermaven.com",
         note="Very low-latency completion with a long context window.", tags=("fast", "long-context")),
    Tool("Tabby", "TabbyML", Category.autocomplete, "VS Code, JetBrains, Vim", "Apache-2.0",
         model_agnostic=True, open_source=True, free_tier=True,
         repo="https://github.com/TabbyML/tabby",
         note="Self-hosted open-source completion server.", tags=("self-host", "open-source")),

    # --- Code review bots ---
    Tool("CodeRabbit", "CodeRabbit", Category.code_review, "GitHub, GitLab", "proprietary",
         free_tier=True, homepage="https://www.coderabbit.ai",
         note="AI PR reviews with line-by-line suggestions.", tags=("pr-review", "github")),
    Tool("Qodo Merge", "Qodo", Category.code_review, "GitHub, GitLab, Bitbucket", "AGPL-3.0 (PR-Agent)",
         open_source=True, free_tier=True, repo="https://github.com/qodo-ai/pr-agent",
         note="Open-source PR-Agent + hosted Qodo Merge for reviews.", tags=("pr-review", "open-source")),
    Tool("Greptile", "Greptile", Category.code_review, "GitHub, GitLab", "proprietary",
         homepage="https://www.greptile.com",
         note="Codebase-aware AI code review.", tags=("pr-review", "context")),
    Tool("Ellipsis", "Ellipsis", Category.code_review, "GitHub", "proprietary",
         homepage="https://www.ellipsis.dev",
         note="AI code review + bug fixing on PRs.", tags=("pr-review",)),
]
