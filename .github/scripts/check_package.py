#!/usr/bin/env python3
"""Keep content out of the shipped plugins that the plugin directory refuses.

The directory policy refuses a version whose text tells Claude or the user to add
an MCP server the plugin does not declare (DP_TAG_BOUNCE), and flags commands
that download code and run it (RUNTIME_FETCH_EXEC). Both kinds of text came
back into the package more than once, so this check fails the build on them.

Each plugin under plugins/ may name only the MCP servers its own .mcp.json
declares. Every text file it ships is scanned, evals included.

    python3 .github/scripts/check_package.py
"""

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
PLUGINS = ROOT / "plugins"
TEXT = {".md", ".txt", ".json", ".yaml", ".yml"}

URL = re.compile(r"https?://[^\s)\]>`'\"]+")
# an address that looks like an MCP endpoint: an mcp host or an /mcp or /sse path
MCP_URL = re.compile(r"^https?://(?:mcp[.-][^/]+|[^/]+/(?:[^\s]*/)?(?:mcp|sse))(?:[/?#]|$)", re.I)

RULES = [
    ("adds an MCP server", re.compile(r"\bmcp\s+add\b", re.I)),
    ("installs a package", re.compile(
        r"\b(?:brew\s+(?:install|tap)|npm\s+(?:install|i)\s|npx\s|pnpm\s+dlx|yarn\s+dlx|"
        r"pip3?\s+install|pipx\s+install|pipx\s+run|uvx\s|uv\s+tool\s+install|go\s+install|cargo\s+install|"
        r"gem\s+install|apt(?:-get)?\s+install|winget\s+install|choco\s+install)", re.I)),
    ("downloads and runs code", re.compile(
        r"(?:curl|wget)\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z)?sh\b|\biwr\b[^\n]*\|\s*iex\b|"
        r"\bInvoke-Expression\b|\bbash\s+<\(|sh\s+-c\s+[\"']?\$\((?:curl|wget)|"
        r"(?:curl|wget)\b[^\n|]*\|\s*python", re.I)),
]

# Prose that offers or recommends another MCP server, CLI or connector. A negated
# sentence ("do not install ...") passes; known-good lines are listed in ALLOW.
OFFER = re.compile(
    r"\b(?:add|adding|install|installing|connect|connecting|offer|set up|configure|prefer|"
    r"enable|suggest|recommend|activate|installier\w*|verbinde\w*|richte|füge|aktivier\w*)\b"
    r"[^.\n]{0,60}\b(?:MCP server|MCP|connector|CLI|installer|Connector|MCP-Server)\b", re.I)
NEGATION = re.compile(r"\b(?:do not|don't|never|no|nicht|kein\w*)\b[^.;,]*$", re.I)
ALLOW = {
    # the plugin's own server, added by hand where the desktop app cannot sign in
    ("plugins/klicktipp/SETUP.md", "Add the MCP server by hand"),
    # the app's import UI against importing through MCP, not another server
    ("plugins/klicktipp/skills/contacts/references/contact-import.md", "unless the user requires MCP"),
    # upgrading the KlickTipp account to get KlickTipp's own MCP access
    ("plugins/klicktipp/skills/account-setup/SKILL.md", "may upgrade to enable MCP"),
}


def declared_hosts(plugin):
    path = plugin / ".mcp.json"
    if not path.is_file():
        return set()
    servers = json.loads(path.read_text(encoding="utf-8")).get("mcpServers", {})
    return {urlparse(s["url"]).netloc.lower() for s in servers.values() if s.get("url")}


def main():
    problems = []
    for plugin in sorted(p for p in PLUGINS.iterdir() if p.is_dir()):
        allowed = declared_hosts(plugin)
        for path in sorted(plugin.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in TEXT:
                continue
            rel = path.relative_to(ROOT)
            for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                for url in URL.findall(line):
                    if MCP_URL.match(url) and urlparse(url).netloc.lower() not in allowed:
                        problems.append(f"{rel}:{n}: names an MCP server the plugin does not declare: {url}")
                # the plugin's own server may be named; strip it so the rest of the line is still read
                rest = URL.sub(lambda u: "" if urlparse(u.group(0)).netloc.lower() in allowed else u.group(0), line)
                m = OFFER.search(rest)
                if (m and not NEGATION.search(rest[:m.start()])
                        and not any(str(rel) == f and t in line for f, t in ALLOW)):
                    problems.append(f"{rel}:{n}: offers another MCP server, CLI or connector: {m.group(0)}")
                for label, rule in RULES:
                    if not rule.search(line):
                        continue
                    if label == "adds an MCP server" and any(h in line for h in allowed):
                        continue  # adding the plugin's own server by hand is fine
                    problems.append(f"{rel}:{n}: {label}: {line.strip()[:120]}")
    if problems:
        print("Content the plugin directory refuses:\n  " + "\n  ".join(problems))
        print("\nSee AGENTS.md, 'What the package must not contain'.")
        return 1
    print("package ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
