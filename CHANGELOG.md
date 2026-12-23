# Changelog

One entry per released version. Both manifests — `.claude-plugin/plugin.json` and
`.codex-plugin/plugin.json` — carry the same version, and every version is a tag in this
repository.

The production plugin takes changes from the internal staging plugin where applicable.
This repository has its own version tags; each published version has its own entry here.

## 0.37.1 — 2026-12-18

- **`account-cleanup` lists the account's own custom fields** (MCAEM-242). A new step reads the
  field definitions (`search-custom-fields`, `onlyWritable: true`, following `nextCursor`) and all
  webhooks (`search-webhooks`). A webhook whose `settings.fields` contain `CustomField<ID>` sends
  that field; one with `sendingMode: "all"` sends every field. That is the only use the read tools
  show: neither the number of contacts with a value nor use in forms, emails or automations can be
  read. The report therefore marks every field's filling, and every other use, as unknown, never
  calls a field unused or empty, and puts no field on a delete list or in the recommendation. It
  gives the number of fields by type, the fields a webhook sends and near-identical names; the full
  list on request. Changing or deleting a named field stays with `custom-fields`.
- **Passive-contact setup asks twice** (MCAEM-587). In acceptance testing the agent created the
  universal tag without asking and changed the setting in the same turn. `tags` now makes it two
  confirmed steps: the new tag (name, universal, unused) first, then the setting with old and new
  tag, months and what the tag starts. Asking for the setup, or a yes to the tag, does not approve
  the setting. The `account-cleanup` row for this step says the same.
- **Deleting tags always takes a list and a separate yes** (MCAEM-242). "Delete all tags with 0
  contacts" was read as the confirmation, so orphaned tags were deleted without a question.
  `account-cleanup` and `tags` now show every tag concerned first and delete only after a yes in a
  later message. Tags whose name or description points to an external tool, a purchase, a consent
  or an unsubscribe reason never go on the `account-cleanup` list, and that skill no longer offers
  to delete contacts. An answer that names only some of the listed tags for deletion is the yes for
  exactly those, and one that excepts some is the yes for the other tags the question proposed to
  delete, never for a tag the agent advised against; a tag that was not on the list needs an updated
  list and a new question.
- **`tags` names assigning, removing and deleting in its description**, so that a short "delete tag
  X" loads the skill.

## 0.37.0 — 2026-12-02

- **`email` references point at files that exist.** Six links in `references/authoring.md`,
  `existing-html.md` and `styling.md` read `references/blocks.md`, `references/html-authoring.md`,
  `references/document-skeleton.json` and `references/simple-schema/`. The files sit next to them,
  so the links resolved to `email/references/references/…`; they now name the sibling directly.
- **Two count limits dropped, the brevity they asked for kept.** The HTML output note in
  `email/SKILL.md` is "a short note" instead of "at most two sentences"; the exploratory brief in
  `newsletter/SKILL.md` stays "one short question" without "at most four parts".
- **The content-replacement failure is told in the present tense** (`email/SKILL.md`,
  `references/content-replacement.md`). Rule and failure pattern are unchanged.
- All from a prompt audit of the seventeen skills. The pinned date in
  `references/adding-blocks.md` stays: the retired tool names there keep an agent from inventing them.

- **New skill `account-cleanup`: a read-only cleanup analysis of the whole account** (MCAEM-242).
  It sorts the account into four groups — orphaned tags, technical or campaign-relevant tags,
  likely duplicate contacts and inactive contacts — each with its criterion, and ends with a
  prioritised recommendation. A tag is classified by `get-tag` (contacts, `usedBy`, test-contact
  and passive-contact role), never by its name; tags still on contacts but used by nothing are
  marked unsure, because an external tool may still set them. Inactive contacts come from the
  account's passive-contacts setting; where none is set, the skill offers to set it up and says
  that look-alike tags are no current count. Not opening is never a reason to delete a contact.
  Afterwards it carries out only single confirmed steps: deleting an orphaned manual tag, marking
  inactive contacts with a new tag, and setting up the passive-contacts setting as `tags`
  describes it. The tag inventory follows `search-tags` pages, so accounts with more than 200
  manual tags are read in full.
- **`tags`, `contacts`: an account-wide cleanup routes to `account-cleanup`.** The passive-contact
  tag itself stays with `tags`.

## 0.36.7 — 2026-12-10

- **`tags` offers a universal tag for the passive-contact setting** (MCAEM-522).
  - `create-manual-tag` creates a universal tag with `multiValue: false` since MCAEM-420. The
    skill no longer says the tools cannot create one; it sets `false` only when the user asks
    for a universal tag or a setting requires one, keeps the default otherwise, and reads the
    type back. Without `multiValue` in the schema it says a universal tag cannot be created here.
  - New section on the tag for inactive contacts: KlickTipp's own setting
    (`passiveContactTag`, 1–6 months) comes before building an automation; how the nightly run
    tags and untags; that tagging starts automations on that tag. If the chosen tag is
    multidimensional, the skill says so and offers a new universal tag; the old tag stays
    unchanged and is never described as converted. Changing the setting needs approval and a
    read-back.
  - `tags/references/tools.md` lists `multiValue` and the account-settings tools.
- `automation` routes tagging after months without opens or clicks to the passive-contact
  setting in `tags`; a live test showed "mark inactive contacts automatically" loading `automation`
  and building a flow.
- `deliverability-check` routes the passive-contact tag to `tags`; `newsletter` no longer says
  there is no built-in inactive tag.
- New eval case `tags/04-passiv-tag-ungeeignet`; tag `105` "Inaktiv alt" (multidimensional)
  and a passive-contact section in `evals/mocks/world.md`; `get-account-settings` and
  `update-account-settings` in `evals/tags/tools.txt`. Mocks regenerated.

## 0.36.6 — 2026-12-02

- **Template imports keep linked templates on the same fields and repair the plain text of
  imported emails** (MCAEM-241, Masterclass birthday and anniversary templates).
  - When one template fills a field another reads (DaZu sets "Kunde seit", JubZu sends on its
    anniversary), the `automation` skill imports both and maps the shared tag and fields to
    the same objects.
  - Before copying a tag or field, the skill looks for an existing one under another name
    ("Käufer", "Bestandskunden") and asks. For a template that writes today's date, it asks
    where existing contacts get their real value and says it has to be imported first.
  - After an import it reads every classic email's plain text and, where it still names a
    field ID of the template, has it regenerated from the HTML; it says which emails it fixed.
    The template reference now states that the default for unlisted objects is the
    same-named object, not always a copy.
- Two new automation eval cases (08, 09) and a birthday and anniversary section in
  `evals/mocks/world.md`; `get-email-editor-rich-text-content` and
  `replace-email-editor-rich-text-content` are now in `evals/automation/tools.txt`, so the
  suite mocks them. Mocks regenerated.

## 0.36.5 — 2026-11-26

- **Resubmission after the directory review rejected 0.32.2 for a tool annotation** (MCAEM-234).
  OpenAI asked for `destructiveHint: true` on `update-automation-gender-detection-action`,
  because the update overwrites stored settings. The annotations come from the KlickTipp
  server, not from this package: the server now marks that tool and 37 more with the same
  pattern as destructive — every `update-automation-*-action`, the `configure-*` delivery,
  trigger and split-test tools, the `update-email-editor-*-style` tools,
  `update-saved-email-template`, `move-automation-action` and `move-email-editor-block`.
  Additive writes (`create-*`, `add-*`, `copy-*`) stay non-destructive. A server-side test
  now fails for any overwriting tool that is not marked destructive.
- **`newsletter/references/tools.md`: a split test found by `search-newsletters` names its
  variants.** The search result now carries `splitTestVariants` with each variant's `emailId`
  and `editorUrl`; before, a split test had neither an email ID nor a content link there, and
  an agent searched the same name again and again (54 times in one run) looking for one.

## 0.36.4 — 2026-11-25

- **No command in the plugin downloads code and runs it.** The directory's policy review
  flagged two shipped documents for showing an install-time command that fetches code and
  executes it right away — what runs then is not part of the reviewed plugin.
  - `README.md` has no `Install` section any more. It printed the marketplace and install
    commands; rewording them into a pointer to the install guide still matched the check,
    so installing is described only in the repository's own README and in `SETUP.md` — the
    opening paragraph points at the latter for the one interactive sign-in.
  - `evals/README.md` describes the two mock generators instead of printing their command
    lines: `build-mocks.py` regenerates the per-case mocks from the three source files and
    runs in check mode in CI, and `refresh-tools.py` writes the saved tool catalogue. Both
    still live in `tools/` at the repository root, because the plugin directory ships no
    executable code.
  - No skill, manifest or mock changed, so plugin behaviour is unchanged.

## 0.36.2 — 2026-11-24

- **Automation template imports ask which offer situation applies before choosing a campaign**
  (MCAEM-240), also when all four offer templates are named. Linked templates reuse the same
  start tag, including imports with a prefix.
- The `automation` skill explains entry conditions and campaign limits, checks placeholder
  values and offers a test run. Its template reference documents import limits for custom-field
  placeholders, start-condition emails and shared smart links, and the 1000-character notes limit.
- Four new automation eval cases cover template selection, linked start tags and the steps
  before activation.

## 0.36.1 — 2026-11-20

- **The README says how to install and use the plugin, in both CLIs.** It carried the three
  Claude Code commands and nothing else; Codex was named in the table but never explained,
  and installing a skill on its own was documented only inside the Langdock guide.
  - `Install and use` gives Claude Code and Codex a block each —
    `codex plugin marketplace add`, `codex plugin add klicktipp@klicktipp`, then
    `codex mcp login` with the name `codex mcp list` prints. Both command sets were checked
    against the installed CLIs rather than written from memory.
  - `Using it` says there is nothing to invoke and shows three prompts, with the two
    boundaries that always hold: no dispatch and no activation without a person confirming.
  - `Installing the skills` covers the three ways — with the plugin, as the per-skill zip a
    release attaches under a `releases/latest/download/` link, or copied by hand into
    `~/.claude/skills/`. A skill installed by hand carries no MCP server, and the section
    says so.
- The plugin archive is unchanged from 0.36.0: the root README is not part of it.

## 0.36.0 — 2026-11-20

- **A Cursor manifest, so the plugin installs in a third host.** `.cursor-plugin/plugin.json`
  sits beside the Claude and Codex manifests and carries the same version, description,
  keywords and listing fields. All three point at the one `.mcp.json` and the one `skills/`
  directory, so Cursor gets the same server and the same seventeen skills rather than a
  copy that would drift.
  - `.github/scripts/check_manifests.py` compares all three instead of two, on version,
    description, keywords, homepage, repository, license and the skills declaration, and
    checks that the manifest's logo file exists. Claude and Cursor carry the listing fields
    flat while Codex carries them in its `interface` block; both shapes are compared against
    the Claude manifest.
  - `release.yml` checks the tag against all three manifests, not just two. Before this, a
    Cursor manifest out of step with the tag would have passed that gate.
- **The eval suite mocks every tool.** Each case's MCP mock served only its own group's
  tools, 1 to 61 of them, so a skill reaching for anything else hit nothing. Every case now
  serves the union of the saved catalogue and every `tools.txt`, 185 tools.
  - `build-mocks.py` no longer aborts when a `tools.txt` names a tool the published
    catalogue lacks — it mocks it and says so. Two are in that state, `send-newsletter` and
    `update-automation-email`; both exist on the server, where the catalogue lags it.
  - Measured on the twelve `core` cases: mean Δ +0.39 against +0.29, 11 of 12 passed against
    9. The cost is wall time, 15 minutes against 2, because 185 schemata enter every turn.
    Scores from before the change are not directly comparable.
- **`AGENTS.md`** records the rules the repository runs on — the three manifests, why the
  plugin directory ships no executable code, how to run the eval suite, and the release path.

## 0.35.0 — 2026-11-19

- **A newsletter from an existing source, with a subject split test.** Takes in the staging plugin's
  MR !8 (MCAEM-238), so an article, web page, pasted text or file becomes a newsletter without the
  detour over hand-written HTML.
  - The `email` skill keeps copy from a source to that source's facts, numbers and quotes, and says so
    when only a summary was available. A whole body goes in as one editor document; the row-plus-add
    path is for a single added block. **Do not write HTML to import it** — neither the source's nor
    your own: the import splits such layouts into extra columns and empty spacers.
  - The preview checklist also names demo logos and images left from a template, and footer or
    unsubscribe text that disappears against its row.
  - `email/references/authoring.md`: images from a source page are uploaded to the account's own
    library, only with the user's consent and never through a third-party service; an SVG-only logo
    is asked for as a raster file or set as text.
  - The `newsletter` skill proposes the source as the call-to-action target, asks for two subject
    lines whether to test them or pick one — a split test is decided at creation, so `splittest`
    loads before `create-newsletter-draft` — and runs `validate-newsletter-readiness` per variant
    plus a per-recipient `preview-personalized-newsletter` before a test send; the audience comes
    from `get-newsletter`.
  - `newsletter/references/tools.md` and the `splittest` skill name what the readiness check leaves
    unchecked and that it selects a variant by `messageId` like the test send does.

## 0.34.0 — 2026-11-19

- **The `automation` skill builds SmartEnrichment.** The `website_enrichment` action had no tool
  and the skill said so; the server now releases it together with the cost check (MCAEM-4,
  MCAEM-11), so the skill drops that note and walks a controlled setup instead.
  - New reference `references/enrichment.md`: add-on and price first, the source chosen from what
    the user has (business email → website, LinkedIn or YouTube URL field), AI field descriptions
    that leave a field empty instead of writing a placeholder, the overwrite mode, a decision that
    tags contacts whose enrichment came back empty, and one pilot contact whose fields are read back
    per field before the start condition is widened with the total price named.
  - `references/actions.md` lists the action with `source` and `field_ids`, and the operation tools
    `estimate-automation-website-enrichment-cost` and `get-account-credit-balance`.
  - The plugin README lists the action and both cost tools.

## 0.33.3 — 2026-11-13

- **`assets/logo.png` is now the official KlickTipp favicon.** The icon was a white cursor and
  white waves on a filled orange tile; it is now the brand's own mark — orange waves, a dark blue
  cursor — rendered at 512×512 from `KlickTipp-Favicon-colored-945px.svg` with a transparent
  background. The path is unchanged, so the Codex manifest's `composerIcon` and `logo` keep
  pointing at it. The SVG stays out of the repository: SVG is not among the image formats a
  plugin may carry.

## 0.33.2 — 2026-11-12

- **Contact CSV import through MCP.** The server releases eight import tools (MCAEM-172): the
  CSV goes from an upload window into KlickTipp without passing through the chat, is validated
  like an import in the app, and contacts are created only by `import-contacts` after the user
  approves the opt-in process, warning rows and tags. Install this version together with the
  server release that publishes the tools.
  - The `contacts` skill's import reference walks the workflow again instead of handing the
    import over to the app: upload, preview, mapping the user confirms, preparation, validation,
    approval, import and the read-back of a sample. It names the limits (40 MiB, 160,000 rows,
    five open uploads, 24 hours) and the refusal of a file that is not UTF-8.
  - The plugin README lists the import tools.

## 0.33.1 — 2026-11-12

- **New tool `validate-newsletter-readiness`.** One read-only call checks whether a newsletter
  email is ready for a test send or activation: the draft content, what publishing would refuse
  (unsubscribe and signature tags, link syntax, spam threshold, subject), the open test-send and
  activation requirements, and the account's sending readiness. It changes, publishes and sends
  nothing. Install this version together with the server release that publishes the tool.
  - The `newsletter` skill uses it before a test send or activation: each part is reported in its
    own words, a part that did not run is named instead of reported clean, and the preview review
    stays, because `ready` covers nothing listed in `notChecked`.
  - The newsletter tool notes and the plugin README list the tool.

## 0.33.0 — 2026-11-12

Three tools were renamed on the server because the OpenAI marketplace scan found their names
inconsistent with what they do. Install this version together with the server release that
carries the new names; against an older server the skills name tools it does not list yet.

- **`prepare-newsletter-dispatch` is now `send-newsletter`.** Since DEV-11027 the tool sends or
  schedules the newsletter once the person confirms the recipient estimate in the client's own
  dialog; "prepare" understated that. The approval rules in the `newsletter` skill are unchanged.
  - `SETUP.md` and the newsletter tool notes still said the tool never sends and returns a
    confirmation URL. Both now describe the dialog, the refusal that leaves a draft and the
    schedule page for clients without the dialog.
  - The eval world's mock answer follows the real refusal (`newsletter_send_not_confirmed` with
    `remediation: schedule_in_app`) instead of a confirmation in the KlickTipp app; every case's
    `_server.md` is regenerated from it.
- **`update-automation-email-draft` is now `update-automation-email`, and
  `update-notification-email-draft` is now `update-notification-email`.** Both also change emails
  that active automations use, so "draft" was wrong. The `automation`, `provenexpert-reviews` and
  `webinaris-webinar` references and the eval tool lists use the new names.

## 0.32.1 — 2026-11-12

- **The eval suite's `_tools.json` no longer ships with the plugin.** 0.32.0 cut it to the 183
  mocked tools so the directory could read it; read, it was held for a different reason. The file
  is a word-for-word mirror of the server's tool list, and 133 of its parameter descriptions say
  "omit for the account the access token works in" — which the directory reads as the plugin
  handling a credential. That is the same text that left the skills' `contracts.md` files in
  0.29.17, so it leaves the repository the same way. Nothing in the plugin reads a credential.
  - The suite runs without the file: a mocked tool carries the permissive placeholder schema.
  - `tools/refresh-tools.py` writes it on demand for a local run, with output schemas again
    (467 KiB, under the 1 MiB `claude plugin eval` caps per mock file), and `evals/.gitignore`
    keeps it out of the repository.
  - `tools/build-mocks.py` checks the names in each `tools.txt` against it when it is there and
    says that it could not when it is not.
- **`dns-setup` no longer points at a third-party package that reads KAS credentials.** The
  ALL-INKL reference offered `npx -y mcp-all-inkl`, a community MCP server fetched at run time
  and fed `KAS_LOGIN` and `KAS_PASSWORD` from the user's local configuration — not the host's
  own vendor, and KAS access reaches well beyond DNS. The reference now uses a connected
  ALL-INKL integration or the portal.

## 0.32.0 — 2026-11-12

Everything the plugin directory held 0.31.1 for. The directory accepts files, frontmatter keys
and credential handling outside its allowed set only from Verified organizations, and this one
is not verified, so each hold is cleared rather than argued.

- **The plugin ships no executable scripts any more.** `build-mocks.py` and `refresh-tools.py`
  moved to `tools/` at the repository root, outside the plugin folder; they still read and write
  the suite in `plugins/klicktipp/evals/`, and `evals/README.md` names the new paths.
- **`assets/logo.svg` is now `assets/logo.png`.** SVG is not among the image formats a plugin may
  carry; the Codex manifest's `composerIcon` and `logo` point at the 512×512 PNG rendered from
  the same mark.
- **The eval suite's `_tools.json` is readable again.** It held all 361 production tools with
  their output schemas, 892 KiB, more than the directory would inspect. It now holds the 183
  tools the groups actually mock, without output schemas, at 233 KiB. `refresh-tools.py` filters
  by the union of every `<group>/tools.txt`, fails when a `tools.txt` names a tool the catalogue
  no longer has, and takes `--with-output-schema` for a local run.
- **No skill frontmatter outside `name` and `description`.** The `prerequisites` key of
  `webinaris-webinar` and `provenexpert-reviews` is now the first line of each skill's body, where
  it is also read by the agent.
- **`dns-setup` no longer reads an IONOS API key from the environment.** The IONOS reference had
  two `curl` examples passing `$IONOS_API_KEY`; Hosting DNS now goes through IONOS' own hosted MCP
  server or the portal, Cloud DNS through the CLI's own interactive login, and the reference says
  outright that no key is read from the user's machine or asked for in chat.

## 0.31.1 — 2026-11-11

- **`deliverability-check` no longer offers the Gmail placement test for a newsletter.**
  `send-email-for-gmail-placement-preview` accepts published automation and notification emails
  only, whatever its description calls a campaign. The skill now proposes only those as
  candidates, says up front that a newsletter cannot be checked this way, and offers an
  automation email from the same sending domain or a test send through `newsletter` instead.

## 0.31.0 — 2026-11-11

- **Three new skills, taken over from the internal staging plugin.**
  - `company-context` confirms which company or brand a piece of customer-facing copy is for,
    where its facts come from, and keeps a reusable company snapshot apart from one task's
    overrides. The skills that write copy run its gate before new or rewritten text.
  - `signatures` finds, inspects, creates, copies and updates the account's reusable email
    signatures — content, sender profile, selection tags and business-card data — and says
    whether a signature is ready to carry a send at all.
  - `deliverability-check` reads an account and explains its deliverability: sending readiness,
    domain records, sender identity, opt-in processes, bounces, complaints and unsubscribes, and
    what to fix first. It changes and sends nothing.
- **The existing skills follow the same staging revision.** `account-setup` now orders the setup
  as domain, company context, signature, opt-in, contacts and reports an explicit
  `setup_complete` / `setup_complete_activation_pending` / `setup_blocked` result; `automation`,
  `contacts`, `custom-fields`, `dashboard`, `dns-setup`, `email`, `newsletter`, `opt-in`,
  `splittest` and `tags` carry the matching revisions, including the `company-context` gate before
  new customer-facing copy and a user confirmation before a destructive split-test variant
  removal.
- `account-setup` routes WordPress lead capture to a `manage-klicktipp-forms` skill, which this
  plugin does not ship; that path is reported as blocked instead of substituted.

## 0.30.0 — 2026-11-06

- **`provenexpert-reviews`, a new skill.** It sets up a KlickTipp review campaign for ProvenExpert
  through the native integration: personalised survey link after a purchase, a reminder until the
  contact has rated, a thank-you mail for 4 or 5 stars and an improvement mail for any other
  rating, plus an optional branch with Google review mails for Gmail/Googlemail contacts. The skill
  connects ProvenExpert as a marketing tool, has a survey synced, checks its smart tags, imports
  the ProvenExpert campaign template and wires it to those smart tags. The template link is the
  production template of the test phase.

## 0.29.17 — 2026-11-04

- **No more text that reads like a credential handed to a server.** With 0.29.16 the Claude
  directory still held the plugin under `MCP_FORWARDS_CREDENTIAL_ENV`, anchored on
  `plugin.json` without naming a file. Nothing in the plugin reads a credential; this release
  removes every remaining passage that describes one:
  - The eight remaining word-for-word mirrors of the server's tool list
    (`skills/*/references/contracts.md` in contacts, custom-fields, dashboard, email, newsletter,
    opt-in, splittest and tags) are gone, as the automation one was in 0.29.5. They repeated
    "the account the access token works in" dozens of times. The skills point at the server's
    own tool list, which every client receives at connect time.
  - `SETUP.md` no longer describes how the client stores, refreshes and sends the OAuth token
    to the KlickTipp server; it says the user signs in once in the browser.
  - `webinaris-webinar` no longer has the agent drive the Webinaris dialog that takes the
    KlickTipp login; connecting the KlickTipp plugin in Webinaris is the user's own step.
  - The IONOS reference and the README no longer talk about API keys or credentials of
    connected services.

## 0.29.16 — 2026-11-04

- **The DNS skill no longer runs provider CLIs.** The Claude directory still held the plugin under
  `MCP_FORWARDS_CREDENTIAL_ENV` ("reads a credential and could send it to a server") after 0.29.6.
  The remaining readers were the CLI routes in `dns-setup`: `hcloud` (Hetzner), `gddy auth login`
  (GoDaddy) and `ionosctl config login` (IONOS Cloud) each use a token stored on the user's machine.
  Those sections are gone. Hetzner, GoDaddy and IONOS Cloud now use an already-connected integration
  or the provider's website; the skill no longer offers to install CLIs or API clients and states
  that it never reads provider credentials from the environment or local files.

## 0.29.15 — 2026-11-02

- **The mailserver setup form in `dns-setup` links without the language path**
  (`https://www.klicktipp.com/mailserver-domain-einrichten`); the site redirects it to its
  language version and keeps the `mailserver_domain` parameter. The knowledge-base articles keep
  `/de/`, because they answer 404 without it.

## 0.29.14 — 2026-11-02

- **Company links without the language path.** Author and marketplace owner point at
  https://www.klicktipp.com, privacy policy and terms at `/datenschutzerklarung/` and
  `/nutzungsbedingungen/` on the same host, in both manifests, both READMEs and the license. The
  site redirects each to its language version.

## 0.29.13 — 2026-11-02

- **The terms of service point at [www.klicktipp.com/de/nutzungsbedingungen/](https://www.klicktipp.com/de/nutzungsbedingungen/)**
  instead of www.klick-tipp.com/agb: new `termsOfServiceUrl` in the Claude manifest,
  `termsOfServiceURL` in the Codex manifest, both READMEs and the license.

## 0.29.12 — 2026-11-02

- **The Claude manifest names its support page** in `supportUrl`:
  [www.klicktipp.com/support/](https://www.klicktipp.com/support/).

## 0.29.11 — 2026-11-02

- **The Claude manifest names its documentation** in `documentationUrl`:
  [developers.klicktipp.com/guides/mcp-server-plugins](https://developers.klicktipp.com/guides/mcp-server-plugins).
  `homepage` stays at developers.klicktipp.com/mcp-tools.

## 0.29.10 — 2026-11-02

- **The privacy policy points at [www.klicktipp.com/de/datenschutzerklarung/](https://www.klicktipp.com/de/datenschutzerklarung/)**
  instead of www.klick-tipp.com/datenschutz — `privacyPolicyUrl` in the Claude manifest,
  `privacyPolicyURL` in the Codex manifest, both READMEs and the license. The tag `0.29.9` was
  pushed by mistake onto the 0.29.8 commit and is not a release of its own.

## 0.29.8 — 2026-11-02

- **The author and marketplace owner link to [www.klicktipp.com/de/](https://www.klicktipp.com/de/)**
  instead of www.klick-tipp.com, in both manifests and the marketplace. Privacy policy and terms
  keep their addresses.

## 0.29.7 — 2026-11-02

- **Import Policy notice before direct subscription.** Before the first `upsert-subscribed-contact`
  call in a conversation, the `contacts` skill has the agent say that the contact is subscribed
  immediately and without double opt-in, and link the
  [KlickTipp Import Policy](https://www.klicktipp.com/import-policy/), the same notice the app's
  *Add contact* dialog shows. The link comes as ordinary chat text before any choices or the
  client's permission prompt, because some clients treat picking a choice as confirmation. It is
  shown once per conversation; after that the client's own permission setting decides.

## 0.29.6 — 2026-11-02

- **The DNS skill no longer handles provider logins.** With 0.29.5 the Claude directory still held
  the plugin under "reads a credential and could send it to a server", now without naming a file.
  The ALL-INKL reference was the last place that did: it set up a third-party `npx` MCP server with
  `KAS_LOGIN`/`KAS_PASSWORD` from local configuration and pointed at the KAS SOAP API and libraries.
  Those sections are gone; ALL-INKL uses an already-connected integration or the KAS website. The
  safety rule in `dns-setup` no longer tells the agent to have credentials set in environment
  variables — provider access goes through the provider's own integration or CLI login.

## 0.29.5 — 2026-11-02

- **The automation skill no longer ships its own copy of the tool contracts.** After 0.29.4 the
  Claude directory still held new versions over `skills/automation/references/contracts.md`, now
  as a credential read from the user's machine and forwarded to the MCP server. Nothing in the
  plugin reads one — the server sits behind OAuth — but the file was a word-for-word mirror of the
  server's `tools/list`, which every client receives at connect time anyway. It is gone; the skill
  points at the server's own tool list instead. `actions.md` and `templates.md` stay unchanged.

## 0.29.4 — 2026-10-30

- **Two automation tool descriptions no longer read like credential handling.** After 0.29.3 the
  Claude directory still held new versions over `skills/automation/references/contracts.md`
  alone. That file was the only one with the phrases "without connection secrets"
  (`search-automation-editor-references`) and "sends the contact's data to a configured webhook"
  (`add-automation-outbound-action`); they now read "returns only IDs and names" and "hands the
  contact's data to the selected outbound". The tools behave as before: the reference search
  returns only `id` and `name`.

## 0.29.3 — 2026-10-29

- **The IONOS DNS reference no longer reads an API key from the environment.** Hosting DNS goes
  through a connected official IONOS Hosting DNS MCP, where the user enters the key, or through
  the IONOS portal; the `curl` examples with `$IONOS_API_KEY` are gone. The Claude directory held
  new versions for manual review over them.
- **The setup guides for other hosts moved to the repository root.** `SETUP_OPENCODE.md`,
  `SETUP_OPENCLAW.md` and `SETUP_LANGDOCK.md` are no longer part of the plugin: they clone this
  repository and copy the skills, which the plugin directory flags as code fetched at install
  time. The plugin links to them on GitHub.
- **The Claude manifest names the privacy policy** in `privacyPolicyUrl`, the same address the
  Codex manifest already carried.

## 0.29.2 — 2026-10-26

- **`webinaris-webinar` imports from the official template account.** The template link points to
  the campaign template "Webinaris | Webinar Erinnerungskampagne" in KlickTipp's template account
  instead of a demo account. The emails carry readable markers `[[Webinar Datum]]` and
  `[[Webinar Uhrzeit]]` in the text and the template's field placeholders with the field name as
  link title on buttons; the skill replaces both with the new fields after the import, because the
  import remaps subjects only. New steps: pass the prefix without a trailing space (the import adds
  one) and check the sender of every imported email.
- **Campaign corrections in the template.** A contact who confirms the opt-in only after the
  webinar ended keeps the result tags Webinaris set and gets the thank-you or missed-you mail; the
  result check also ends when the date field is empty.
- **Clearer guidance.** The skill explains the activation notes in the wording customers see
  ("Diese Aktion sendet E-Mails in einer Schleife …", about 600, possible paths, not loops), counts
  the mails one recipient gets within 24 hours and warns from six on, states that only the first
  rebooking in a run is confirmed at once, and lists the rules to tell the user (only Webinaris
  sets "Angemeldet", no manual changes to the date field or result tags, one prefix per webinar).

## 0.29.1 — 2026-10-26

- **One documentation address.** The plugin's homepage in both manifests and the documentation
  links in the READMEs point at [developers.klicktipp.com/mcp-tools](https://developers.klicktipp.com/mcp-tools);
  the links to the separate guide pages for the MCP server and the plugins are gone.

## 0.29.0 — 2026-10-26

- **`webinaris-webinar`, a skill of its own.** It sets up one KlickTipp campaign per Webinaris
  auto-webinar — confirmation, reminders, a live mail for whoever is not in the room, thank-you or
  missed-you with the recording, rebooking — by importing the Webinaris campaign template, adapting
  placeholders, reminder times and the live check to the account, and guiding the user through the
  Webinaris settings that have to match: the tag minutes, room closing, no start delay, and
  interface calls for the latest registration only. The campaign stays paused until the user
  activates it; a smoke test with plus-addresses follows. Webinaris has no MCP server, so its
  settings are either guided screen by screen or, with the browser extension, applied after one
  confirmed list. The skill is in English. `automation` hands Webinaris auto-webinars to it; whoever
  installs skills manually adds `webinaris-webinar` to their collection.

## 0.28.0 — 2026-10-16

- **`account-setup`, a skill of its own.** It takes a new or half-set-up account from what already
  exists to the smallest usable setup for the customer's goal: account settings and
  `validate-account-sending-readiness`, sender domain and address, signature, opt-in process and
  existing contacts, then a first safe newsletter test — handing each part to `dns-setup`,
  `opt-in`, `contacts`, `newsletter` or `email`. Whoever installs skills manually adds
  `account-setup` to their collection.
- **Contact lists from CSV or Excel.** `contacts` reads the new `references/contact-import.md`
  before it classifies an export or recommends an import path: consent and DOI evidence,
  unsubscribes, complaints and bounces kept as suppression, inactive and invalid rows, duplicates,
  and the limit that `upsert-subscribed-contact` adds one contact, not a list. The reference is in
  English.
- **`contacts` covers the contact tools released since 0.27:** `update-contact-email`,
  `delete-contact`, `get-contact-history`, `add-contact-history-note` and
  `search-duplicate-contacts`. `tags` and `dashboard` point at the contact history for who set a tag.
  `search-contacts` filters by `tagId`, a manual or smart tag, and by the `none` channel; the
  skills no longer name the retired `manualTagId`.
- **`automation` can delete, preview and look closer.** `delete-automation-draft`,
  `delete-automation` with `get-campaign-dependencies`, `copy-notification-email` and
  `copy-notification-sms`, `preview-personalized-email`, `check-sms-readiness`,
  `get-contact-automation-status` and `move-contact-past-automation-wait` are served and described;
  only the Facebook-audience and FullContact actions and the spam check of an automation email stay
  in KlickTipp.
- **`newsletter` follows the staging plugin.** The dispatch is confirmed in the client's own dialog —
  a client without one is refused with the schedule page, there is no confirmation URL any more.
  `preview-personalized-newsletter` checks the published email and its signature per recipient,
  `validate-account-sending-readiness` is read as proof of *a* sender path, not of this
  newsletter's, and the `WarningNoSubscriberInfoLinkInUsedSignature` publish warning is explained
  instead of silently fixed in a shared signature.
- **`dns-setup` and `email` load less up front.** `dns-setup` moves its provider notes for ALL-INKL,
  Cloudflare, GoDaddy, Hetzner, IONOS and STRATO into `references/` and reads only the one in use,
  none for a plain status check; a saved check result newer than the last requested check is
  reported with its time, its cause left open. `email` moves template selection into
  `references/template-selection.md`, read only when a catalogue design is chosen, and names
  `preview-personalized-email` for a message from an automation.
- **Every `references/contracts.md` is regenerated** from what the server publishes. The tool
  descriptions were shortened on the server since these files were last written, and several
  parameters changed; the files now say again, word for word, what the server says.
- The README no longer claims that a tool missing from the skills does not exist: calendars,
  countdowns, smart links, tagging pixels, feedback forms, contact audiences, saved email templates,
  SMS newsletters and SMS follow-ups are served without a skill yet. The Langdock guide lists the
  `account-setup` and `automation` skill archives and the dispatch dialog.

## 0.27.2 — 2026-10-09

- **The plugin and its marketplace name Klick-Tipp Limited as author and owner.** Both manifests
  and the marketplace now carry the legal entity instead of the brand name; the URL is unchanged.

## 0.27.1 — 2026-10-09

- Correct the assisted mailserver setup link to prefill the domain using `mailserver_domain` instead of `domain`. Hoster credentials are entered in the form, never included in the URL.

## 0.27.0 — 2026-10-09

- **`dashboard` follows the staging plugin and is now in English.** It starts from
  `get-account-statistics` and `get-campaign-statistics` and says which figure answers which
  question: the overview's `days` filters only the daily activity, Top 5 Tags is a three-day tagging
  trend rather than a ranking by size, and the overview's newsletter click rate is per unique
  opener. Tag holders, digital IDs, contact search rows, daily list events and recipients are kept
  apart as different units instead of being reconciled into one count, and a rate whose
  denominator is missing is shown as unavailable rather than zero.
- **It answers a number directly and builds a page only when asked.** The published contracts stay
  in `references/contracts.md`; `references/craft.md` is the staging version. The skill no longer
  carries its own guidance for automation statistics; those tools are unchanged, and their
  contracts are still in `references/contracts.md`.

## 0.26.0 — 2026-10-08

- **DNS setup has its own skill.** `dns-setup` takes the current sending-domain record table from KlickTipp, identifies the authoritative DNS provider, inspects existing records, and guides or (with approval) applies the minimum DNS changes. It distinguishes DKIM-only from Whitelabel mail-server setups, accepted alternatives from multiple required records, and stored check results from live DNS.
- Provider guidance covers ALL-INKL, IONOS Hosting and Cloud, Cloudflare, STRATO, GoDaddy and Hetzner. If eligible, the optional assisted mailserver setup form is linked on the production site; credentials remain with the user. Whoever installs skills manually adds `dns-setup` to their collection.

## 0.25.0 — 2026-10-07

- **Automations, with a skill of their own.** The production server now serves the automation
  tools: reading and validating an automation, a draft with its start action, one add and one
  update tool per action type, moving, copying and deleting actions, the editor's capabilities and
  references, the audience estimate, the activation dialog, stopping an automation and moving its
  waiting contacts, the Business Automation Masterclass templates and shared template links, and
  the emails and SMS of an automation and of its notifications with their test sends and the Gmail
  placement check. The new `automation` skill carries the order of the steps, what each action
  type does and needs in `settings`, goals instead of waits for a reaction, dated campaigns
  anchored on a date field, late entrants and empty fields, and the template import, with its
  published contracts word for word in `references/contracts.md`.
- **No tool activates an automation.** `prepare-automation-activation` validates and returns the
  activation dialog; a person starts the automation in KlickTipp. Building reaches nobody and an
  imported template arrives paused, but both leave their objects in the account.
  `stop-automation` and `move-automation-contacts` act on contacts already in a running
  automation and cannot be undone.
- **Not part of this release.** Deleting an automation or a draft, the Facebook-audience and
  FullContact actions, copying a notification email or SMS, the personalized preview and spam check
  of an automation email, and the SMS readiness check stay in KlickTipp. The skill says so where a
  step would need one of them; a refused SMS test that names `check-sms-readiness` is read with
  `get-automation-sms` instead.
- **`email`, `newsletter` and `splittest` follow the staging plugin and are now in English.** They
  take over the staging counter-test of 2026-10-07: `newsletter` keeps draft, preview, published
  content, test and dispatch apart up to the dispatch preparation and no longer asks for an
  inactive-contact exclusion on its own; `email` tells the draft from the published content, shows
  a template's own preview unchanged, judges a design by its full height before recommending it,
  and revises an overloaded template as one controlled document replacement
  (`references/template-revision.md`); `splittest` asks for test share, duration and winning
  criterion before creating one, keeps confirmed values, and describes the variant test send
  through `send-newsletter-test` with `messageId`, which no longer refuses a split test. The block
  references of `email` are one file again, `references/blocks.md`. Tools the production server
  does not serve are left out of the production texts.
- Whoever copied the skill folders by hand (opencode, OpenClaw) or uploaded them (Langdock) adds
  the new `automation` folder and replaces `email`, `newsletter` and `splittest`.

## 0.24.0 — 2026-10-06

- **Four skills in place of `crm`: `contacts`, `tags`, `custom-fields` and `opt-in`.** Each one
  is loaded for its own question instead of one skill for everything that touches a contact, and
  each carries its own `references/tools.md` and `references/contracts.md`. The account settings —
  switches, preview tag, blocklist — moved to `contacts`. Whoever copied the skill folders by hand
  (opencode, OpenClaw) or uploaded them (Langdock) removes the old `crm` folder and takes the four
  new ones.
- **What the split adds.** A pending double opt-in stays pending: nothing confirms it for the
  recipient, not an upsert, a status change or the personal link. `contacts` tells contact,
  address and `referenceId` apart, reads every write back with its own `get-contact`, and searches
  once more broadly before concluding a contact has no second address. `tags` says what decides
  whether a tag holds for an address — `multiValue` of the definition, not `referenceId: 0` — and
  that `create-manual-tag` always creates a multidimensional tag. `opt-in` says what belongs in a
  confirmation email and what a stored consent covers, and that the link is `%Link:Confirm%`.
- **One statement corrected.** `update-custom-field` does change `multiValue`, from `true` to
  `false` only, and that deletes the extra values for good; `crm` said it was refused. And
  `create-custom-field` without `multiValue` creates a field with one value per subscription.
- **The newsletter skill agrees on the brief first.** Few questions while exploring, every open
  choice in one proposal before a write, and a final review of exactly the values that will go out
  before every dispatch. A new step 4a reads back after each write, validates and previews the
  draft and publishes with the latest `contentRevision`. The signature mode is explained
  (`signatureId: 0` picks by tags, and the order of `search-signatures` is not that priority), and
  that the footer reaches the body only through `%User:Signature%` or the email's own details.
  Reach comes only from the audience, sender values are shown as saved, and a newsletter is
  "prepared" until `deliveryStatus` says otherwise.
- Retired shorthand names (`draft-create`, `variant-remove`, `email-split-test-variant-*`) replaced
  by the tool names production publishes.

## 0.23.0 — 2026-10-02

- **Placeholders that name something of the account are looked up, not built.**
  `search-email-editor-placeholders` is new in `email`: it lists the placeholders one email can
  carry, the way its editor offers them, with label and group. A marketing-tool redirect, a
  countdown, a data field or a vCard carries a numeric ID that cannot be guessed, and a generic
  placeholder written in its place looks right in the draft and resolves to something else in the
  mail. It takes a newsletter's editor URL and the editUrl of a confirmation email, because the set
  differs between them.
- **Emails from the previous HTML editor can be read and rewritten.**
  `get-email-editor-rich-text-content` and `replace-email-editor-rich-text-content` are new in
  `email`. The skill says what sets them apart from the block tools: the body is always written
  whole, bound to the revision of the read, and there is no publish step — the next send carries
  what was stored. The editorUrl they return names the email for the tools; to open it, a person
  gets `contentUrl` from `get-newsletter`.
- **A split test can be test-sent, one variant per call.** `send-newsletter-test` takes `messageId`,
  the `emailId` of a variant from `get-newsletter-split-test`, and sends exactly that variant with
  its content and subject; audience, schedule and winner selection stay untouched. `splittest` and
  `newsletter` no longer send the person to the app for this.

## 0.22.1 — 2026-10-01

- **The dashboard says which emails worked and which did not.** A new section judges every send
  against the account's own median in the period, not against industry figures, and in percentage
  points so the judgement can be checked. It says which number judges what — opens the subject and
  send time, click-to-open the content, unsubscriptions and complaints the damage — and turns the
  combination into a hypothesis, labelled as one: high opens with low click-to-open means the
  subject promises what the content does not keep. The page now opens with the three strongest and
  three weakest sends, each with subject, send time, strongest link and one sentence of hypothesis.
- **No verdict on what cannot carry one.** A send under 200 recipients is shown without a verdict,
  one younger than three days is marked as still collecting, email and SMS are compared apart, and
  a decided split test is named as the only real evidence of a cause.
- The rule against any ranking is replaced by one against a ranking without a measure and a base:
  the table stays sorted by date, the verdict has its own section.

## 0.22.0 — 2026-10-01

- **The dashboard reads the statistics, not only the dispatch state.** Seven tools are new in
  `dashboard`: `get-account-statistics` (the account's dashboard in one call — the last ten sends,
  today's fastest-growing tags, daily activity, mail providers, bounces), `get-campaign-statistics`
  (one newsletter or autoresponder, email or SMS, with every tracked link), `get-tag-statistics`
  (up to ten tags per hour, day, month or year), and for automations `get-automation-statistics`,
  `get-automation-waiting-contact-counts`, `get-automation-email-statistics` and
  `get-automation-sms-statistics`. The skill no longer computes the rates itself: they come as the
  KlickTipp dashboard computes them, in percent, and `clickRate` is over the opens — a
  click-to-open rate — while `clickRateOfRecipients` is the click rate over the sends. The skill
  says so, because labelling `clickRate` "click rate" shows a number several times too large. It
  also says what the counters are not: lifetime totals, so a period selects sends, not counts; an
  SMS has no opens; a notification email counts no sends; a missing tag period means zero.
- **The dashboard is always built, not listed.** The skill now says where: as an artifact in
  Claude, in the canvas in ChatGPT and Codex, and only as a `.html` file with its path where neither
  exists.
- **A split test reports its result.** `get-newsletter-split-test-statistics` is new in
  `splittest`: per arm opens, clicks, conversions and revenue. The winner is reported once the test
  is decided and never computed — the arm that happens to lead is not the winner.
- **The account settings are read and written.** `get-account-settings` and
  `update-account-settings` are new in `crm`. The skill carries what their descriptions leave to
  the reader: a missing setting means "not this account's to change", not "off"; only named
  settings are written, so the read state is never sent back whole; the email blacklist is
  replaced, not appended to; credentials stay in the app.
- The automation tools take an ID from the app, since no tool of the plugin lists automations; the
  skill asks for it rather than guessing.
- The contract references hold all ten word for word.
- The server publishes the ten with its next production release. Until then it answers "unknown
  tool" for them.

## 0.21.0 — 2026-09-30

- **Signatures and sender domains are written, not only picked.** Eleven tools are new in
  `newsletter`: `search-signatures`, `get-signature`, `create-signature`, `update-signature`,
  `replace-signature-content` and `configure-signature-delivery` for the signatures, and
  `list-sender-domains`, `get-sender-domain`, `get-sender-domain-dns-setup`, `create-sender-domain`
  and `request-sender-domain-dns-check` for the domains. The skill carries what their descriptions
  cannot: a signature is appended at send time, so changing it changes every future send that
  carries it; the required placeholders are refused when missing, never written out; the
  transactional version belongs to first contacts; and no tool writes DNS — the records go in at
  the domain's provider, by the person, before the check is asked for.
- **Text blocks have a look of their own.** `update-email-editor-text-style` is new in `email`:
  colour, link colour, font, size, weight, letter spacing, line height and a size for phones, plus
  paragraph and list spacing. The skill no longer says typography lives only in a block's markup —
  a `line-height` there is dropped — and the block references say which kind takes which value.
- The README no longer claims there is no tool that writes a signature.
- The contract references hold all twelve word for word.

## 0.20.1 — 2026-09-28

- **Setup guides for opencode and OpenClaw.** Both reach the same server without the plugin and
  take the same skills. Each guide carries a prompt that has the host add the MCP server and copy
  the skills itself; only the browser sign-in stays manual. opencode uses the public client
  `mcp-klicktipp-desktop`, OpenClaw the client metadata URL — neither can register dynamically.
- **Langdock takes the skills too.** Every release now publishes one ZIP per skill
  (`klicktipp-skill-<name>.zip`), ready to upload under Skills → Add Skill, with stable
  `releases/latest` links in [SETUP_LANGDOCK.md](plugins/klicktipp/SETUP_LANGDOCK.md). The guide
  also carries a prompt for Langdock's Agent Builder and names the 60-tool limit per integration.

## 0.20.0 — 2026-09-25

- **The opt-in processes are written, not only read.** Eight tools are new in `crm`:
  `create-opt-in-process` and `update-opt-in-process` for the process, and for its confirmation
  email `get-`/`update-opt-in-confirmation-email` (sender, subject, reply-to, CC/BCC, domain),
  `get-`/`update-opt-in-confirmation-email-content` (the HTML and plain text),
  `preview-opt-in-confirmation-email` and `send-opt-in-confirmation-email-test`. The skill carries
  what their descriptions cannot: write both bodies, `stored: false` means nothing was written, the
  preview shows the stored text without signature and confirmation link, and the test send turns an
  unknown address into a tagged contact. The contract reference holds all eight word for word.
- **The skill still treats the confirmation email as the record of consent.** It changes it only on
  an explicit request and says afterwards what changed.
- **`senderDomain` is usually left out.** The server checks it and derives it from the sender
  address; one is passed only when `senderDomainOptions` offers a choice.
- The server publishes the eight with its next production release. Until then it answers
  "unknown tool" for them, and the skill says what that means rather than hunting for a workaround.

## 0.17.2 — 2026-09-25

- **A template preview is shown even where no MCP App renders.** In Claude Code and Codex,
  `preview-email-editor-template` returns only `contentHtml`, and the skill had nothing for that
  case beyond offering names. Now it builds one page with all candidates, each design in its own
  `iframe srcdoc` beside its name, id and why it made the shortlist, and publishes it as an artifact
  (or writes an `.html` without artifacts). `contentHtml` — 30–70 KB per design, sometimes saved to
  a file by the host — goes into the page with `jq`, not through the conversation. The same applies
  to `preview-email-editor`.

## 0.17.1 — 2026-09-25

- **What one real catalogue search taught.** `category: "events"` returns around 300 designs, and the
  first page is almost entirely dated and regional occasions — the Super Bowl, Valentine's Day,
  Halloween, Juneteenth. What a request like "a community event" actually means sits in the tags:
  `Community`, `RSVP`, `Invitation`. So the first search is a probe: read the facets the answer
  carries back and search again with the one that matches, rather than paging through a sample.
  Categories name the occasion, tags name the purpose.
- **A template request is answered with a preview, not a grid.** Two or three candidates, each
  rendered at full height with `preview-email-editor-template`. A sentence about why one made the
  shortlist is context for a picture, not a replacement for one.

## 0.17.0 — 2026-09-24

**Ein Design lässt sich jetzt ansehen, bevor es etwas ersetzt.** `preview-email-editor-template`
rendert eines aus dem Katalog ganz, in einem eigenen Fenster, und rührt dabei nichts an.

Das schließt die Lücke zwischen den beiden Werkzeugen, die es schon gab. Die Kachel aus der Suche
ist ein auf feste Höhe beschnittenes Miniaturbild, ein Design ist eine Spalte — alles unter diesem
Schnitt, meist das meiste, bekam man bisher nur zu sehen, indem man das Design anwendete. Und das
ersetzt einen Körper ohne Undo. Hinsehen war also ein Schreibzugriff.

Gerendert wird das Dokument des Designs selbst, nicht das Katalogbild, und durch denselben
Renderer, den die E-Mail-Vorschau benutzt: was hier abgenommen wird, ist das, was
`replace-email-editor-content-from-template` schreibt. Ohne einen Host mit MCP Apps trägt die
Antwort `contentHtml`.

Die Auswahlregel im Skill ändert sich damit: erst suchen, dann die engere Auswahl ansehen, dann den
Nutzer entscheiden lassen — statt ihm Namen vorzulesen, die ein Layout nicht beschreiben.

## 0.16.1 — 2026-09-24

Datumsangaben aus den Skills entfernt. Eine Referenz, die „Stand 2026-09-24" trägt oder erklärt,
seit wann ein Baustein fehlt und wie viele Werkzeuge es „vorher" waren, erzählt dem Agenten
Geschichte statt Gegenwart — und altert bei jeder Server-Änderung, auch wenn die Aussage darunter
noch stimmt. Betroffen sind neun Dateien in allen fünf Skills; der Inhalt bleibt, nur der Zeitbezug
fällt weg.

## 0.16.0 — 2026-09-24

Die Werkzeugnamen des Servers sind umbenannt worden, und die Skills ziehen nach. Der Name beginnt
jetzt mit dem Verb und nennt die Sache so, wie der Katalog sie führt:

- `email-get` → `get-email-editor-content`
- `email-content-import` → `replace-email-editor-content-from-html`
- `email-block-style-write` → `update-email-editor-block-style`
- `email-newsletter-get` → `get-newsletter`
- `email-content-publish` → `publish-newsletter-email-content`
- `email-newsletter-send` → `prepare-newsletter-dispatch`

Der letzte ist mehr als eine Umbenennung: der Aufruf bereitet den Versand vor, die Bestätigung ist
ein zweiter Schritt, und der alte Name behauptete das Gegenteil.

Jeder Name in dieser Fassung wurde gegen den Server geprüft, nicht aus der Umbenennung übernommen.
Alte Namen funktionieren nicht weiter — eine Sitzung mit einem Skill dieser Fassung gegen einen
älteren Server findet die Werkzeuge nicht, und umgekehrt.

## 0.15.0 — 2026-09-24

Die Skills beschreiben ab hier genau die Werkzeuge, die Produktion veröffentlicht — nicht die, die
auf dem Server existieren.

- **Die Signaturen sind raus.** Sechs Verträge von `email-signature-search` bis
  `email-signature-delivery-configure` standen in den Newsletter-Verträgen, aber `SignatureTool`
  steht auf keiner Freigabeliste. Wer dem Skill folgte, rief ein Werkzeug auf, das seine Sitzung
  nicht kennt.

- **Opt-in-Prozesse anlegen und ändern ebenfalls**, zusammen mit der ganzen Familie um die
  Bestätigungsmail — lesen, schreiben, Inhalt, Testversand, Vorschau. Lesen und Löschen eines
  Prozesses bleiben dokumentiert, denn die sind freigegeben; Anlegen und Ändern sitzen in eigenen
  Klassen, die es nicht sind.

- **Der Designkatalog kam dafür dazu.** `email-template-search` liefert den Katalog, den auch der
  Vorlagen-Browser des Editors zeigt, `email-template-apply` legt eines davon in den Körper — für
  jede E-Mail, die der Editor öffnet, nicht nur für Newsletter. Mit dem Stolperer, an dem sonst
  jeder hängenbleibt: die `templateId` ist ein Wort wie `monthly-marketing-dispatch`, keine Zahl.
  Die Nummer in der Miniaturbild-URL gehört dem Bildarchiv.

- **Die eigene Referenzdatei des KI-Textes ist weg.** Der Baustein hat seit 0.14.1 kein Werkzeug
  mehr und gehört damit zu denen, die im Editor entstehen und über die Werkzeuge nur lesbar,
  verschiebbar und entfernbar sind — dieselbe Gruppe wie Countdown, Kontaktkarte und Wowing-Video,
  und dort steht er jetzt auch.

## 0.14.1 — 2026-09-22

Five places where a skill told the agent something the server does not say. Each was measured
against the server rather than taken from the review that reported it, and each made an agent act
wrongly.

- **A fresh draft is not audience-less.** It was described as inert and unable to reach anybody. It
  has no audience *filter*, and unfiltered means `all_contacts` — every active contact of the
  account, the widest audience there is rather than the narrowest. An agent reading the old wording
  skipped the audience decision because the state looked harmless. The same paragraph called
  `subject` optional; the tool requires it.

- **A missing unsubscribe link is a blocker, not a matter of taste.** It sat beside pale text as a
  finding the user might want. The check calls it an error, `publish-newsletter-email-content` refuses without
  the placeholder, and nothing is dispatched without publishing.

- **`email-ai-text-add` is gone**, so it is no longer documented as a tool. The block itself
  remains, so the AI text now sits with the countdown, the contact card and the Wowing video: made
  in the editor, readable, movable and removable through the tools.

- **The font can be set.** `update-email-editor-page-style` takes `fontFamily`, while the styling guide
  listed the font among the things that cannot be set — so an agent refused work it could do.

- **A tool count in prose** said 51 where the contract said 54. Removed rather than corrected: a
  number kept by hand in a second place is a promise to be wrong again.

## 0.14.0 — 2026-09-22

The production release caught up with what production actually serves. Several notes in this
plugin still said "arrives with the next deployment" for tools that had long since arrived, and
that is the larger half of this entry.

- **Dynamic content.** Four tools write and read what the editor calls display conditions:
  `get-email-editor-display-condition-capabilities` for the vocabulary of one account,
  `update-email-editor-display-condition` for a named condition, `configure-email-editor-row-display-condition` to bind a row to it,
  and `list-email-editor-display-conditions` to see which rows a condition governs. The binding sits as a marker
  inside the row and shows up in no other projection, so the last one is the only way to find out
  that a row is conditional at all. The full catalogue of condition kinds is a new reference,
  [display-conditions.md](plugins/klicktipp/skills/email/references/display-conditions.md).

- **`preview-email-editor`** renders the current draft, unpublished changes included, and shows it. The
  `email` skill now says plainly that "show me the preview" is this tool and not `get-email-editor-content` —
  describing an email in words is an answer to a question nobody asked.

- **`upsert-subscribed-contact`** adds a contact by hand, subscribed at once and with its field values, the
  way the Add Contact screen does. An address the account already has is updated rather than added
  twice, and `alreadyExisted` says which of the two happened.

- **Set the page style before the first block.** The text and link colour of a block are written
  into it when it is made, not inherited at send time. A block added to an email that has no other
  block of its kind used to keep the colours of whatever newsletter its start state came from, and
  a page colour set afterwards never reached it. The order is now part of the authoring guidance.

- **The personalized email block lost its two tools.** They are gone rather than held back: the
  add-on behind it is paid for separately and the work on it is deferred. The editor offers the
  block only inside an automation, so a newsletter cannot get one at all — this is the one add-on
  where pointing at the editor is not an answer.

- **Availability, corrected throughout.** The image tools, the split tests, the contact, tag and
  field tools, `cancel-newsletter-dispatch` and the subscription tools are on production and are no
  longer described as pending. What genuinely is not there: the `email-signature-*` family,
  everything that writes an opt-in process or its confirmation email, and the two deletions.

- **Contracts follow the server word for word**, as always: `search-email-editor-templates` takes category
  and collection as free text now — the enum could refuse a value the same tool had answered with
  — and `update-email-editor-page-style` writes a default link colour instead of a separate content
  background.

## 0.11.6 — 2026-09-23

- **The Codex marketplace was rejected on one word.** `policy.authentication` said `ON_FIRST_USE`;
  Codex accepts `ON_USE` or `ON_INSTALL`, and refused to add the marketplace at all. The OAuth
  sign-in happens at the first tool call, so `ON_USE` is the value that was meant.

## 0.11.5 — 2026-09-21

- **Langdock is documented.** [SETUP_LANGDOCK.md](plugins/klicktipp/SETUP_LANGDOCK.md) walks a
  workspace through connecting to the same MCP server as a remote integration. The one thing that
  trips people up is named first: dynamic client registration is closed on the KlickTipp side, so
  the manual Authorization Code + PKCE option is the route, and the empty client secret is correct
  rather than a missing value.

## 0.11.4 — 2026-09-18

- **The last two vendor mentions are gone**, at the source. `replace-email-editor-content-from-document` and
  `preview-email-editor` name the editor document as what it is — JSON — rather than by brand, and the
  contract reference follows the server word for word as it always does.

## 0.11.3 — 2026-09-18

- **The editor is named by what it is.** The bundled schema folder is `references/simple-schema/`,
  and the prose around it says editor rather than vendor. Its README keeps the source URL and the
  Apache-2.0 copyright line, which is the condition for shipping those files at all. The module
  types inside a stored document are literal values and unchanged.

## 0.11.2 — 2026-09-18

- **The skill descriptions are terse.** 2761 characters down to 1748 across the six — and they were
  4743 two versions ago. Each now leads with the job in one clause, names the words a user would
  actually say, and hands off to its neighbouring skill. This is the text that decides which skill
  is consulted, and all of it sits in context before any of them is.

## 0.11.1 — 2026-09-18

- **The skills follow Anthropic's authoring checklist now.** Every reference longer than 100 lines
  carries a table of contents, so a partial read still shows what else is in the file. The
  `prerequisites` key is gone — the format defines `name` and `description`, and `prerequisites:
  None` said nothing six times over. And the contract references stopped describing a generator that
  no longer exists.

## 0.11.0 — 2026-09-18

- **Codex finds the marketplace where it looks for it.** `.agents/plugins/marketplace.json` is the
  location Codex documents; the Claude file it accepts only as a fallback, and that fallback cannot
  carry a policy. This one says the OAuth sign-in happens at the first tool call rather than on
  install.
- **The skill descriptions are half as long** — 4743 characters down to 2761 across the six. Every
  one of them is loaded before a single skill is chosen. Nothing that routes a request was dropped;
  what went is a trigger phrased twice and enumerations repeating their own first clause. Four of
  them also stopped writing `aendern` and `Oeffnungen`.
- **A description can no longer break its own frontmatter.** Two of the six contained `": "`, which
  in an unquoted YAML scalar is a mapping and not a string.
- **Seven tools are newly documented in the contract references** — `create-opt-in-process`, the
  four opt-in confirmation-email tools, `search-email-editor-templates` and `cancel-newsletter-dispatch`. The
  references mirror what the MCP server publishes; of these only `cancel-newsletter-dispatch` is marked
  as not being on production yet.
- The GitHub Pages site is gone. The documentation is at
  [developers.klicktipp.com](https://developers.klicktipp.com/guides/mcp-server-plugins), split into
  a guide for the server and one for the plugins.

## 0.10.4 — 2026-09-18

- **The documentation moved to developers.klicktipp.com and is now two guides** — one for the MCP
  server itself, one for the plugins. Both READMEs and the `homepage` of both manifests point there.
  The tool and skill listing stays in the README, because it changes with every release while the
  guides do not, and the guides link back here for it.

## 0.10.3 — 2026-09-18

- **An orphaned README no longer ships with the `email` skill.** It was linked from nowhere, predated
  the rebuild of the skill, and still opened by describing the skill as an HTML generator — the one
  framing 0.10.0 removed. A reader who found it in the plugin would have believed it.
- **The schema catalogue stops sending a reader upstream for files that are already there.** It
  claimed only `definitions.schema.json` was mirrored; all fifteen are, and it now names the three
  that genuinely are not.

## 0.10.2 — 2026-09-18

- **The editor is named by what it is, not by its vendor.** Six places in the `email` skill called
  the stored document a "Bee-Dokument" or its CDN "Bees Ressourcen-Host"; they now read
  Editor-Dokument and "Ressourcen-Host des Editors" — the term someone reading the KlickTipp UI
  would recognise. The module types in a stored document (`mailup-bee-newsletter-modules-*`) are
  literal values and unchanged, and the vendored simple-schema files keep their upstream origin,
  which their Apache-2.0 licence requires.

## 0.10.1 — 2026-09-18

- **Two things that made the plugin directory reject the submission.** The `email` skill's
  `description` was 1198 characters against a limit of 1024 — it now keeps every trigger that is not
  covered elsewhere and drops the two that were. And the release archive held the plugin directory
  as a folder, so `.claude-plugin/plugin.json` sat one level down; it now holds the contents of that
  directory, with the manifest at the top level.

## 0.10.0 — 2026-09-18

- **Three ways into a newsletter body, and the skill says which one you are in.** The `email` skill
  described the HTML conversion as the only route, which is what sent a run through it and cost the
  dividers, the box and some images. The form the design is already in decides now: another email of
  the account is `replace-email-editor-content-from-email`, a finished editor document is `replace-email-editor-content-from-document`,
  and only markup that exists nowhere else is worth a conversion. Both new routes replace the body in
  one call and convert nothing.
- **A body is not assembled from single block calls when it is new.** The skill said both things in
  two places for the same case; the slow reading took over ten minutes. Authoring now writes the
  document and stores it in one call, and the cost of the other road is named with the measured
  number rather than left as a preference.
- **The email skill loads a third of what it did** — 50k characters down to 31k. What only applies in
  one situation moved into `references/`: styling, adding blocks, the HTML case and authoring from
  nothing. Each site keeps a pointer that names the decision, so the choice of whether to go look
  stays in the skill.
- **A split test asks for its three settings** instead of filling them in as "defaults". Test size,
  duration and winner criterion settle what share of real recipients gets a test version — the one
  thing in that flow that is not a design decision. They are asked in one question, and an own choice
  is named as one.
- **A variant already carries its content revision**, so reading one just to learn its token is a
  round trip that can go.
- **Rules the tool descriptions had to give up now live in the skills** — among them: ask before
  removing a block, and ask for the subject rather than inventing it.

## 0.9.0 — 2026-09-17

- **Thirteen contact, tag and field tools go to production** — the four tag tools, the five
  contact tools, the four custom-field tools — arriving with the next production deployment.
- **And a list of what deliberately stays behind, each with its reason** rather than as one
  bucket: the two deletions, because deleting a field takes the value out of every contact of the
  account; `subscribe-contact-via-opt-in-process`, `unsubscribe-contact` and `get-opt-in-process-redirect-url`, because a subscription
  sends the confirmation mail, can start automations and changes who really gets post; and
  everything writing an opt-in process or its confirmation email, because that is the record of
  consent.
- `enrich-contact` is now **`update-contact-values`** — it never enriched, it wrote contact fields, and it
  now reads like `update-manual-tag` and `update-custom-field`.
- **A dispatch can be taken back.** `cancel-newsletter-dispatch` exists, so `canBeCancelled` no longer
  names a state with no way out of it. It does not unsend what already left, it takes the same
  permission as handing a newsletter over, it is not on production yet — and the skill says to ask
  the person before calling it.
- **A missing unsubscribe link is a blocker, not a warning.** The publish refuses without the
  token, and nothing is sent unpublished, so the old wording sent an agent to tell people the
  dispatch would decide it. The skill names which footer placeholder blocks and which does not.

## 0.8.19 — 2026-09-17

- **The split-test tools are released.** They are in the production allowlist, so what was "not on
  production, release pending" is now "released, and there from the next production deployment on"
  — an "unknown tool" until then is the state of the deployment, not a defect. The skill also says
  what the release does *not* change: delivery configuration, test send and activation refuse a
  split test everywhere, because none of them can pick an arm.
- It also records the dead end in between, because someone will still meet it: the `splitTest`
  argument was published while the five tools were not, and a test created that way cannot be
  given its second arm from here at all — that newsletter is finished in the app.
- `email`: block alignment, and the editor's own font names rather than approximations of them.

## 0.8.16 — 2026-09-16

- **No tool adds a block only the editor can fill.** Countdown, contact card and Wowing video had
  add tools that could set an empty shell and nothing else — their content is chosen in a dialog
  of the KlickTipp editor, so what came out looked placed and rendered nothing at send time. Those
  three add tools are gone; the skills name the editor as the answer, and existing blocks of those
  kinds stay readable, movable and removable.
- **A tool called without an account works in the account the app would open** — the user's own
  where they have KlickTipp access, the one linked account where they have none, and a choice
  where there are several. The skills describe that, and the refusals a texter or a disconnected
  account gets, so the agent asks the person instead of guessing.
- **The six output schemas are published again.** A client that wants to validate an answer needs
  a machine-readable schema; deriving the shape from Markdown is not that. The references say so
  rather than claiming there is none, and stay the fuller source — a schema names fields, it does
  not explain them.
- `newsletter`: the tracking settings the screen has and the tools did not — the UTM campaign name
  through draft-update, link tracking and the KlickTipp header line through delivery-configure.
- `email`: the HTML import answer says what the conversion cost, and since the conversion is Bee's,
  only the report after it is binding.

## 0.8.14 — 2026-09-16

- **The test send takes any address now — and writes one.** It runs through the app's own test
  dialog, so the restriction to the account's own addresses is gone and the side effect is real:
  the recipient becomes a tagged contact, which can start an automation. The skill says so before
  the step rather than after it, and the published tool table follows.
- **Publish before testing.** A test send shows the published body, so an unpublished change is
  not what arrives; the skill reads the warning that says so instead of passing it over.
- `newsletter`: the sender lists are binding and the domain comes with them; and three things the
  server allows without prompting — excluding long-inactive contacts when an audience is set (with
  the limit said out loud, because tag conditions have no time axis), the imprint, and the
  transactional signature.
- `crm`: contact date fields are read the way the interface writes them — `16.09.2026`, not a
  second notation beside it. ISO 8601 still goes in on the write side, for a date that was
  computed rather than read.

## 0.8.12 — 2026-09-16

- Three add-on blocks are held back on production: **countdown**, **contact card** and
  **personalized email**. The first two add a block only the editor can finish; the personalized
  email has no fallback at all, because the editor does not offer it in its insert menu either, so
  on production it cannot be placed. The `email` skill says so where an agent actually stands when
  it reaches for one — in the tool table, in the list of add tools and in each block's own file.

## 0.8.11 — 2026-09-16

- **Corrected what production actually offers.** 0.8.3 and 0.8.10 listed the split-test tools and
  the contact, tag and field tools as if they were available; they are not released on production
  yet, and neither are the image tools nor the `email-signature-*` family. The tool table marks
  each of them, and the plugin description is back to what production does: newsletters, and
  reading the opt-in processes.
- `crm`: on production the opt-in processes are read, not written — `update-opt-in-process` and
  `delete-opt-in-process` are missing there too, so the skill points at the web interface for
  changing and deleting one instead of enumerating which writer is out this week.

## 0.8.10 — 2026-09-16

- **Every skill carries its own tool reference.** A `references/` folder per skill holds the tools
  that skill uses, the answer shapes they publish and the pitfalls they have — generated from the
  tool list rather than remembered. Tools not released on production are marked as such instead of
  by environment. (0.8.4 – 0.8.6)
- **New skill `crm`** — the contact data of the account: find, read, subscribe and unsubscribe
  contacts, set field values, manage manual tags and custom field definitions, and read the opt-in
  processes behind them. The published tool table and the plugin description follow. (0.8.6)
- Opt-in: changing and deleting a process is described, along with the redirect parameters, the
  confirmation email and the tracking pixel. (0.8.9, 0.8.10)
- `email`: the image folders and the two upload tools (the file with its form, the URL on its
  own), the page font versus the row frame, and the content check now reporting unconfigured
  add-ons. (0.8.7 – 0.8.10)
- `splittest`: the read tool, which also takes an arm's email ID, plus what a test run turned up.
  (0.8.8)
- Signatures are documented as the `email-signature-*` family with their placeholder rules, but
  they are **not released on production** — an "unknown tool" there is the pending release, not a
  defect. (0.8.5)

## 0.8.3 — 2026-09-14

- **Split tests.** `configure-newsletter-split-test` makes a newsletter a split test and says how the
  winner is found; `add-newsletter-split-test-variant`, `-update` and `-remove` manage the arms, with
  the subject line per arm. The new `splittest` skill explains what changes once a newsletter is
  one — a tool refusing with `split_test_not_supported` is almost never a defect, it is the wrong
  address. (0.7.x)
- **A newsletter's preheader** is documented, and name, subject and preheader are read out of the
  HTML before it is imported. (0.7.x)
- **New skill `dashboard`** — reads an account's numbers (reach, delivery, opens, clicks, bounces,
  unsubscribes of the last dispatches) and builds a readable dashboard from them. Read-only: it
  creates, changes and sends nothing. (0.8.0 – 0.8.2)
- **New skill `email-template-generator`** — the plain business emails that are not newsletters:
  cold outreach, support replies, follow-ups, declines. No HTML, no layout. (0.8.3)
- Upstream the plugin is built one per environment, installable by either host, and production is
  plainly `KlickTipp`. Nothing changes for this repository, which only ever ships production.
  (0.7.x)

## 0.6.3 — 2026-09-11

- **The content of an email is edited block by block.** `email-newsletter-content-edit` is gone;
  in its place a tool per block kind — `add-email-editor-paragraph`, `update-email-editor-button`,
  `add-email-editor-image-block`, `update-email-editor-row-style`, `move-email-editor-block`, `remove-email-editor-block` and the
  rest — each addressing blocks by their `uuid`. Reading is `get-email-editor-content`, importing HTML
  `replace-email-editor-content-from-html`, publishing `publish-newsletter-email-content`, and `validate-email-editor-content` reviews
  the assembled email before it goes out. (0.6.0)
- **Two skills instead of one.** `email-erstellung` is split: `email` carries the content of one
  email — what each block is, which fields it takes, how to assemble a finished email from a
  starting point and how to change an existing one — and the new `newsletter` carries the hull
  around it: draft, audience, sender and reply address, test send, dispatch confirmation. (0.6.0,
  0.6.1)
- The `email` skill ships a design brief and a parts bin rather than more templates, with the
  per-kind styles documented per block, and it says what each block *is*, not only which fields it
  has. (0.6.0)
- The skill no longer makes the agent re-read after every write, and it says what fits into one
  call. (0.6.0)
- The Codex manifest follows: its listing text describes the block tools and names both skills,
  and CI now checks that the skills declaration does not drift between the two manifests.
- Fixes: no add-on blocks nobody asked for, the content check is performed rather than merely
  offered, the image library lists rather than searches, and the block-tool corrections reached
  the files the agent actually reads. (0.6.2, 0.6.3)

## 0.5.0 — 2026-09-09

- Every environment gets its own MCP server name upstream; production keeps the unsuffixed one, so
  the tool names in this plugin stay as they are.
- `email-erstellung`: changing the words of a text block keeps the block's **stored markup**. A
  block carries most of its look inside its own `html` — the wrapper, `<p style=…>`, `<span
  style=…>` — so a bare `<p>New text</p>` would throw away font size, line height and colours. The
  skill now takes the block's own `html` as the template and replaces the words only. (0.4.5,
  0.4.6)
- `email-erstellung`: corrected what `addModule` copies. The server takes the `style` object and
  the padding from the nearest block of the same kind, but not what sits inside the `html` — that
  part is the caller's, taken from a neighbouring block rather than invented. (0.4.4)

## 0.4.3 — 2026-09-08

- `email-erstellung`: the two structure operations are described, together with the way to build a
  newsletter out of them. (0.4.2, 0.4.3)

## 0.4.1 — 2026-09-08

- `email-erstellung`: states that the personalized email is written complete, and what it costs to
  add one.

## 0.4.0 — 2026-09-08

- DEV-10830: import once, edit afterwards — no full replacement any more.
- The skill ships a professional template to generate from, with its reference files.
- The two fields a video block takes are named.
- `replaceWarnings` is described as it behaves today.

## 0.3.1 — 2026-09-08

- `email-erstellung`: what a text replacement may and may not touch.

## 0.3.0 — 2026-09-07

- `email-erstellung`: the tools hand out the stored block document, not HTML — and the skill reads
  it that way. `content` is the editable draft with its revision, `publishedContent` the active
  dispatch template.

## 0.2.7 — 2026-09-07

- Fixes.

## 0.2.6 — 2026-08-31

- The skill is named `email-erstellung` — the plugin already says KlickTipp.

## 0.2.5 — 2026-08-31

- The plugin source is named `klicktipp` rather than `kt-app`.

## 0.2.4 — 2026-08-31

- Plugin, connector and skill are named after KlickTipp, not after the tooling.

## 0.2.3 — 2026-08-28

- The login instructions are split by install path.

## 0.2.2 — 2026-08-28

- The one-time MCP login is documented, with the prefixed server name.

## 0.2.0 — 2026-08-28

- Archives are named after the tag; the icon comes from the official logo. (0.2.0, 0.2.1)

## 0.1.0 — 2026-08-28

- First public release: the KlickTipp plugin for Claude Code and Codex, as a one-plugin
  marketplace, pointing at the production MCP server (`https://mcp.klicktipp.com/mcp`).
- Scope is newsletters and opt-in processes: drafts, drag-and-drop content, audience, sender, test
  sends and the dispatch confirmation, plus reading the account's opt-in processes.
- Ships the `email-erstellung` skill with its reference files, a `SETUP.md`, and the documentation
  page published through GitHub Pages. (0.1.0 – 0.1.2)
