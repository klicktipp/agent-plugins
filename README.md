# KlickTipp agent plugins

The official KlickTipp plugin marketplace for AI coding agents. One plugin,
[`plugins/klicktipp`](plugins/klicktipp): it writes, reviews and prepares
KlickTipp email newsletters from your agent, and reads the opt-in processes of
the account, over the hosted KlickTipp MCP server.

```bash
claude plugin marketplace add klicktipp/agent-plugins
claude plugin install klicktipp@klicktipp
claude mcp login plugin:klicktipp:klicktipp
```

No API key lives in this repository. The MCP endpoint
(`https://mcp.klicktipp.com/mcp`) sits behind OAuth and you sign in once,
interactively — see [SETUP.md](plugins/klicktipp/SETUP.md). opencode, OpenClaw and
Langdock reach the same server and take the same skills without the plugin; each guide
carries a prompt that has the host set both up itself —
[opencode](SETUP_OPENCODE.md) ·
[OpenClaw](SETUP_OPENCLAW.md) ·
[Langdock](SETUP_LANGDOCK.md).

**Documentation** — [developers.klicktipp.com/mcp-tools](https://developers.klicktipp.com/mcp-tools). The tools and skills each version ships are listed below and in [the plugin's README](plugins/klicktipp/README.md), because that list moves with the releases.

| | |
|---|---|
| Plugin | `klicktipp` |
| Endpoint | `https://mcp.klicktipp.com/mcp` |
| Tools | newsletters (draft, block-by-block content, audience, sender, test send, dispatch confirmation), automations (graph, actions, templates, their emails and SMS, test sends), split tests, contacts, tags, fields, opt-in processes, images, signatures and sender domains, the statistics of sends, tags and automations, and the account settings |
| Skills | `account-setup` — from a new account to a first safe newsletter test · `email` — the content of one email, block by block · `newsletter` — draft, audience, sender, dispatch · `splittest` — A/B tests and their arms · `dns-setup` — sending-domain DNS records and verification · `contacts` — contacts, their field values, history and CSV/Excel imports, and the account settings · `tags` — manual tags and who carries them · `custom-fields` — field definitions and their placeholders · `opt-in` — opt-in processes and their confirmation email · `automation` — automations, their actions and templates · `webinaris-webinar` — a complete campaign for a Webinaris auto-webinar and the matching Webinaris settings · `provenexpert-reviews` — a ProvenExpert review campaign after a purchase, wired to the survey's smart tags · `dashboard` — the account's numbers as a readable dashboard: the account overview, sends, tags and their counts, saved reports · `company-context` — the confirmed company snapshot behind customer-facing copy · `signatures` — reusable email signatures and their sender identity · `deliverability-check` — a read-only diagnosis of the account's deliverability · `account-cleanup` — a read-only cleanup analysis of the whole account: orphaned tags, duplicates, inactive contacts · `email-template-generator` — plain business emails |
| Agents | Claude Code and the Claude directory (`.claude-plugin/`), Codex and ChatGPT (`.codex-plugin/`), Cursor (`.cursor-plugin/`) |
| Requires | a KlickTipp account |

## Install and use

### Claude Code

```bash
claude plugin marketplace add klicktipp/agent-plugins
```

```bash
claude plugin install klicktipp@klicktipp
```

```bash
claude mcp login plugin:klicktipp:klicktipp
```

The login opens a browser once per machine. Until it has happened the server answers
`401` and the tool list may come up empty — that is the run-up to the login, not a
defect. [SETUP.md](plugins/klicktipp/SETUP.md) walks an agent through it.

`claude plugin details klicktipp` lists what the installed version ships.

### Codex

The same marketplace, the same plugin, through the Codex CLI:

```bash
codex plugin marketplace add klicktipp/agent-plugins
```

```bash
codex plugin add klicktipp@klicktipp
```

Then sign in to the plugin's MCP server. `codex mcp list` prints the name Codex gave
it, and that name is what the login takes:

```bash
codex mcp login <name>
```

Codex reads [`.codex-plugin/plugin.json`](plugins/klicktipp/.codex-plugin/plugin.json)
and the marketplace entry in [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json),
and gets the same server and the same skills as Claude Code.

### Using it

There is nothing to invoke. Ask for what you want in your own words and the matching
skill loads itself:

> Show me my opt-in processes and which of them use double opt-in.

> Create a newsletter draft for my webinar list, write it, and send a test to my own
> address.

> Change the headline and the button text of my last newsletter, and leave the rest as
> it is.

Two boundaries hold whatever you ask for: **a newsletter is never dispatched and an
automation never activated without a person confirming it**, and the dispatch itself is
confirmed in KlickTipp.

## Installing the skills

With the plugin, nothing to do — all eighteen skills come with it and load themselves.
Install them on their own only for a host that takes skills as uploads, or to try one
without the plugin.

**As an upload.** Every release attaches one zip per skill, `SKILL.md` at its top. The
links are unversioned, so they always point at the newest release:

```
https://github.com/klicktipp/agent-plugins/releases/latest/download/klicktipp-skill-<name>.zip
```

`<name>` is the skill's directory name — `newsletter`, `email`, `contacts` and so on;
`ls plugins/klicktipp/skills` is the full list. [SETUP_LANGDOCK.md](SETUP_LANGDOCK.md)
carries fourteen of them as ready-made links.

**By hand, into Claude Code.** Copy a skill directory out of the repository into your
own skills folder — `~/.claude/skills/` for every project, `.claude/skills/` in a
project for that one:

```bash
git clone https://github.com/klicktipp/agent-plugins.git
```

```bash
cp -R agent-plugins/plugins/klicktipp/skills/newsletter ~/.claude/skills/
```

A skill installed this way carries no MCP server. The tools it names only answer once
the plugin is installed and signed in, or the server is added by hand.

**Other hosts.** opencode, OpenClaw and Langdock set up the server and the skills from
a prompt in their own guides, linked at the top of this README.

## Layout

```
.claude-plugin/marketplace.json     the marketplace this repository is, for Claude Code
.agents/plugins/marketplace.json    the same, where Codex looks for it
CHANGELOG.md                        one entry per released version, and the release notes
tools/                              the eval suite's generator scripts, outside the plugin
SETUP_OPENCODE.md                   the same server and skills in opencode, set up by prompt
SETUP_OPENCLAW.md                   the same in OpenClaw
SETUP_LANGDOCK.md                   the same from a Langdock workspace — these three stay out of
                                    the plugin, which ships only what its own hosts use
plugins/klicktipp/
├── .claude-plugin/plugin.json      manifest for Claude
├── .codex-plugin/plugin.json       manifest for Codex/ChatGPT, kept at the same version
├── .cursor-plugin/plugin.json      manifest for Cursor, kept at the same version
├── .mcp.json                       the MCP server — all three manifests read this one file
├── assets/logo.png
├── skills/                        shipped with the plugin: account-setup, email, newsletter, splittest, dns-setup,
│                                   automation, contacts, tags, custom-fields, opt-in, dashboard,
│                                   company-context, signatures, deliverability-check,
│                                   email-template-generator, webinaris-webinar, provenexpert-reviews,
│                                   account-cleanup
├── evals/                          the behaviour suite: `claude plugin eval` cases, graders and
│                                   MCP mocks for the newsletter flow — see evals/README.md
│                                   (its two generator scripts live in tools/ at the root,
│                                   because a plugin ships no executable scripts)
├── SETUP.md                        walks the agent through the one-time OAuth login
└── README.md
```

Both manifests are validated on every push by
[`.github/workflows/validate.yml`](.github/workflows/validate.yml): `claude
plugin validate` plus the invariants it does not cover — that the three manifests
stay at the same version and carry the fields a public listing needs, and that
the published plugin points nowhere but production.

## Releasing

A pushed version tag publishes the release — nothing else to do:

```bash
git tag 0.5.1 && git push origin 0.5.1
```

[`.github/workflows/release.yml`](.github/workflows/release.yml) checks that the
tag equals the version in all three manifests, revalidates the plugin, takes the
release notes from the tag's [`CHANGELOG.md`](CHANGELOG.md) section, and attaches
`klicktipp-<tag>.zip` — the contents of the plugin directory, with
`.claude-plugin/plugin.json` at the top level, which is where the plugin
directory looks for it. A tag without a changelog section, or one that disagrees
with the manifests, fails the run and publishes nothing.

## Where this comes from

This repository publishes the production plugin with its own version tags.
Relevant changes from KlickTipp's internal staging plugin are adapted here for
the production endpoint. For changes to the plugin, open an issue or write to
support@klick-tipp.com.

## Licence

Proprietary — see [LICENSE](LICENSE). Use of the KlickTipp service through this
plugin is governed by the KlickTipp
[terms](https://www.klicktipp.com/nutzungsbedingungen/) and
[privacy policy](https://www.klicktipp.com/datenschutzerklarung/).
