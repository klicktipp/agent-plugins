---
name: "deliverability-check"
description: "Read-only diagnosis of a KlickTipp account's deliverability — inbox placement, bounce and spam complaint rates and whether they are a problem, spam-folder issues, sending again after a pause, and what to fix first; for account health checks."
---

# KlickTipp deliverability check

Give the customer an evidence-based diagnosis of the **selected account**: facts, risks, next steps and limits. This skill reads and explains; every change or send belongs to the specialist skill named below. Inbox placement of future emails can never be promised.

## Read

Read only what the question needs; for a general account check read all of it. Keep the same `accountId` on every call.

1. `validate-account-sending-readiness` — report its blocking findings first. It covers technical readiness only, not a complete setup.
2. `list-sender-domains`, then `get-sender-domain` and `get-sender-domain-dns-setup` for the domains the usable or default sender addresses use; note for each whether it is DKIM-only (shared mail servers) or not (own KlickTipp mail server). If no domain is the default, the sender in the delivery configuration of the last sent newsletter (`get-newsletter`) shows which route is in use; if the account uses both routes, judge by the sender planned for the send in question. Interpret record status as `dns-setup` defines it, including stored versus live results; always give the date of the stored check. Judge DNS only from these results; do not run your own lookups.
3. `search-sender-addresses` and `search-signatures` — which sender identity is usable. Judge a signature's readiness as `signatures` defines it.
4. `search-opt-in-processes` — which processes are single opt-in and which is the default.
5. `get-account-settings` — account blocklist and the passive-contacts setting, as exposed by the tool.
6. `get-account-statistics`; recent newsletters via `search-newsletters` (status sent) and `get-campaign-statistics`; automation emails: read only active automations that have started contacts (with many, the five with the most started contacts that contain emails), read each for its email IDs, then `get-automation-email-statistics`, and name in the answer how many automations and emails were read; `search-unsubscription-feedback`. Compute and label every rate exactly as `dashboard` defines it. For newsletters, show hard bounces, soft bounces, spam bounces and spam complaints as separate counts. Automation email statistics give one bounce total over the email's whole lifetime; say so instead of splitting or dating them. Compare volumes over time: long pauses and sudden jumps matter.
7. For a question about one sent newsletter (fewer sent than estimated, bounces), read its delivery status with `get-newsletter` and its statistics. If the customer means "the last one" and it shows nothing unusual, ask which send they mean. For a named draft, let `newsletter` check it. For a split test, ask which variant.

Report counts, never individual contacts. For one contact's bounce or complaint history, hand to `contacts`.

## Judge

Before stating any rule, threshold or cause, read `references/deliverability-rules.md`. State only what it or the account data supports. The numbers asked for most, in short:

- Complaint rate per send: warning in the newsletter overview above 0.1 %; KlickTipp limit below 0.2 %; large providers expect below 0.3 %. Spam bounces do not count toward it.
- Soft and spam bounces block an address for 14 days; a complaint unsubscribes it.
- New domain on the shared servers: increase step by step over several days. New own KlickTipp mail server (domain not DKIM-only): warm up over about 30 days, about 300 emails on day 1, at most 1.25 times the previous day. After a pause: no fixed plan; no spike against the recent sending volume, increase gradually towards the planned send.
- Contacts without opens or clicks for more than six months: reactivate first (advice); sending does not exclude them automatically.

- A pattern in the data is a likely cause, not a proven one. Name it as a hypothesis together with the alternatives the reference lists.
- Recommendations about inactive contacts, DMARC policy or list hygiene are advice. Explain the benefit once; the customer decides.

## Report

Answer in the customer's language and form of address; choose the format that fits the question. Keep it short: blockers and the first next step come first, details follow only when they change what the customer should do or when asked. Make sure the answer:

- says early whether the account can send right now;
- keeps what the tools returned apart from your assessment, and ties each risk to a rule in the reference;
- gives the most important next steps, each with who acts and which skill takes over;
- names what the check could not see, such as live DNS, bounce reasons, external blocklists, or placement at a mailbox provider;
- explains a technical term or a recommendation in one plain sentence when the customer is not a technician: what it means, where it is changed, what to check first;
- does not promise inbox placement.

State an impact only with a number behind it; without one, say what is unknown instead of estimating ("many contacts", "most emails").

Put every rate in context: how many emails it is based on and which period it covers. Draw conclusions from the volume actually sent, and say so when the base is too small to be meaningful, for example test sends to a handful of recipients.

## Hand over, never run unasked

| Action | Owner |
|---|---|
| DNS edits, requesting a new DNS check | `dns-setup` |
| Creating a sender address or signature | `account-setup`, `signatures` |
| Test send, publishing or checking one newsletter | `newsletter` |
| Excluding inactive contacts from a send | `newsletter`; building the segment: `tags` |
| Reactivation campaign, warm-up with wait steps | `automation` |
| Consent scope of a sign-up | `opt-in` |
| Switching an opt-in process mode | `opt-in` |
| Passive-contacts setting, account blocklist, other account settings | `account-setup` |

Do not offer or run `send-email-for-gmail-placement-preview`, even when the customer asks for a placement test. It checks one published automation or notification email (never a newsletter) in one seed inbox at Gmail, which says little about placement elsewhere. Explain this and use the signals in the account data instead.

## Stop

- If the account cannot be read (authentication, account selection, MCP access), explain the returned reason and hand to `account-setup`.
- If a tool returns an error, report what was returned instead of guessing.
- If statuses contradict each other (for example a domain "checked but not verified" while its records show no check date, or readiness reports a blocker although newsletters went out recently), do not repeat both. For a signature blocker, check the delivery configuration of the last sent newsletter with `get-newsletter`: a newsletter can set its sender explicitly while the signatures fall back to an unusable account address (see the reference). State the stored result once with its date, say the status is unclear, and name the step that would clarify it. Do not tell the customer they cannot send when recent sends went out.

## Done

The customer knows whether the account can send, what to fix first and what remains unknown; every fact traces to a tool result or the reference, and nothing was changed or sent without approval.
