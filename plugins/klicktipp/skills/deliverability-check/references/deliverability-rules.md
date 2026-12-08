# Deliverability rules for KlickTipp accounts

Read before stating any rule, threshold or cause. Rules are KlickTipp product behaviour or policy unless marked as advice or as a mailbox-provider requirement.

Contents: Sender identity and DNS · Complaints · Bounces · Reading bounce patterns · List quality · Volume and warm-up · Content and sender name · Timing · Common misconceptions · Limits of this check

## Sender identity and DNS

- A sender address on a freemail domain (Gmail, Outlook and similar) cannot be used. The customer needs their own domain.
- A sender without valid DKIM has limited deliverability; the account marks it accordingly.
- An email or signature without a sender address of its own sends from the account address — the address the KlickTipp account is registered with, not the first sender address; the same applies to the reply-to address. If the account address is a freemail address (often left from the purchase), every such signature is unusable and readiness reports a blocker, even while newsletters that set their sender explicitly still go out. Name this as the cause; the fix is an own-domain sender in each signature (`signatures`) or an own-domain account address (`account-setup`).
- Which records are required, valid or duplicated is judged by `dns-setup`.
- If required records are missing or broken (for example after a domain move, an expired domain or manual edits), KlickTipp can deactivate the sending domain. Emails then wait and are not sent. Treat this as a blocker.
- DMARC is a single TXT entry at `_dmarc.<domain>`, set where the domain's DNS is managed (the domain or DNS provider, not KlickTipp). There is one entry per domain: change the existing one, never add a second. It tells mailbox providers what to do with mail that claims to come from the domain but passes neither SPF nor DKIM for it:
  - `p=none`: deliver it anyway and only report it. Not an error, and providers accept it as the minimum, but anyone can still send in the domain's name.
  - `p=quarantine`: such mail goes to the spam folder.
  - `p=reject`: such mail is refused. The goal: only the customer can send in the domain's name, which protects brand and domain. That protection weighs more than a few emails that fail on the way.
- Reaching `reject` safely, step by step:
  1. Keep `p=none` and add a report address (`rua=mailto:…`); this changes nothing about delivery. Mailbox providers then send daily reports as XML files that are hard to read by hand; a DMARC analysis service (for example DMARC Manager or Valimail) receives them and shows which services send with the domain, which emails fail and why.
  2. Fix every own service that fails: each one that sends with the domain (own mailbox, billing, webinar or booking tools, KlickTipp) needs SPF and DKIM for it. Failing mail from sources the customer does not know is usually someone sending in the domain's name: exactly what DMARC is meant to stop.
  3. Switch to `quarantine` and keep reading the reports.
  4. Switch to `reject` once the reports show no own service failing.

  Stay at each level until every own sending path is clean. How long that takes depends on how often the other services send: watch at least one full cycle of the rarest one, for example a monthly or quarterly invoice run. Leave out finer DMARC options such as `pct` or `sp`; they are for experts.
- Mail that fails after tightening is not broken by DMARC: it shows a service that was never set up correctly, a blind spot that needs fixing anyway. Domains used for years with many tools hold the most such blind spots, so they benefit most from the reports first.
- With several domains, go one domain at a time. An existing `quarantine` or `reject` is never lowered to the value the setup suggests.
- Recommend this path once, without pressure, and say briefly in the same answer in plain words what the levels do, where the entry is changed and why the reports come first, so the customer can decide without fear of the change. The customer decides; the DNS change, including the report address, goes through `dns-setup`.
- Advice: the sending domain should have a reachable website over https with a complete imprint, be registered for at least 30 days and match the brand in the emails.

## Complaints

The complaint rate is `spamComplaintCount / sentCount` as `dashboard` defines it. Spam bounces do not count toward it.

- **Newsletter warning:** the overview of a sent newsletter shows a warning when its complaint rate is above 0.1 %.
- **KlickTipp limit:** the anti-spam policy requires the complaint rate to stay below 0.2 %. Considerable or repeated excess can lead to account suspension.
- **Mailbox-provider requirement:** large providers expect less than 0.3 %. KlickTipp's limit is stricter; name both separately.
- A complaint (the recipient reports the email as spam) unsubscribes the contact permanently. Complaints and unsubscribes therefore overlap in statistics; do not add them up.
- Compute the rate per send. Account statistics give daily complaint counts but no matching sent total, so there is no honest account-wide rate. An automation email's complaints cover its whole lifetime; a high value there cannot be dated — name it and suggest checking that email.

## Bounces

- **Hard bounce:** the address is excluded from all future sends. A hard bounce (typically a mailbox that does not exist or is no longer active) also puts the address on a KlickTipp-wide block list: no KlickTipp account can send to that address or sign it up again. Soft and spam bounces do not go on that list.
- **Soft bounce:** the address is blocked for 14 days, then released automatically. A full mailbox that soft-bounces in more than one KlickTipp account is blocked for other accounts too, for the same 14 days: a contact can then show a soft bounce although this account's own email never bounced. It is not unsubscribed and is released with the block.
- **Spam bounce** (the provider rejects the email as spam, sometimes called an automatic complaint): the address is blocked for 14 days and is not unsubscribed.
- A soft bounce is released by a regular background check once the 14 days are over. A spam bounce is reset only when the next email to that address is processed after the 14 days; until then the account's bounce categories still count it, even weeks later.
- Contacts with an active soft or spam bounce are counted in audience estimates but skipped at sending. This explains why "sent" can be lower than the estimate.
- Resetting bounces does not help: a dead or blocked address bounces again on the next send.

## Reading bounce patterns

Bounce codes and reasons are not visible through the tools. The customer sees bounce categories over time in the sending statistics (see Limits of this check); KlickTipp support can look up single bounce codes. State patterns as likely causes and always name the alternatives: a provider outage or a temporary KlickTipp infrastructure issue.

| Pattern in the account data | Likely cause |
|---|---|
| Bounce rate of a send (hard + soft, as `dashboard` defines it) around 8–10 % or more, or concentrated at one provider | Old or unconfirmed list |
| High share of spam bounces in a send, even with few complaints and a normal bounce rate | Providers reject the sender as spam: volume jump, old list or reputation |
| Many hard bounces soon after sign-up, or contacts at disposable-mail domains | Single opt-in without confirmation, or bot sign-ups |
| Large send after a long pause, or a sudden volume jump | Missing warm-up; reputation damage at providers |
| Rising complaints or many unsubscribe reasons about consent | Contacts did not expect the emails |
| Sender domain or address changed right after problems | Moving away from a damaged reputation; does not fix it |

## List quality

- Only addresses with documented consent. Never bought lists or addresses from public sources. Whether contacts consented is assessed by `opt-in`; never call single opt-in contacts unconsented.
- Single opt-in is a deliverability risk; double opt-in is the safer default.
- Advice: contacts without opens or clicks for more than six months should not receive promotional newsletters or new campaigns. Address them with a reactivation campaign first. The customer decides.
- Sending does not skip inactive contacts automatically. The passive-contacts setting tags contacts only when a tag is selected in it: the nightly run then tags every contact without an open or click in the chosen period (one to six months), including contacts who received no email at all. Without a selected tag, nobody is marked. Excluding that tag from a send is the customer's choice.

## Volume and warm-up

- Send at a steady volume. Avoid pauses of several weeks and jumps such as 100 emails one day and 10,000 the next.
- The sending route decides how to warm up. `list-sender-domains` shows it per domain: a DKIM-only domain sends over KlickTipp's shared mail servers; a domain that is not DKIM-only (full whitelabel domain) sends over the customer's own KlickTipp mail server with its own IP.
- New sending domain on the shared mail servers: increase the volume step by step over several days instead of sending to the whole list at once.
- New own KlickTipp mail server: providers do not know its new IP yet, so it needs a warm-up of about 30 days: roughly 300 emails on day 1, then at most 1.25 times the previous day. After the warm-up, keep sending regularly and avoid pauses of several weeks; this route carries the customer's own sending reputation.
- After a pause, on either route, there is no fixed plan. What is safe depends on how long the pause was, how much is to be sent and what the account sent before it: compare the planned volume with the sends of the recent past (step 6) and avoid a spike against them. The further the planned send is above that recent volume, the more gradually increase towards it. Do not apply the 30-day plan of a new mail server to a pause as a fixed rule.
- Without account data, say that it depends on the sending route and, after a pause, on the recent sending volume.
- Wait steps in an automation can pace the increase (`automation`). A launch date is no reason to skip it. If bounces rise, do not increase the volume further, or reduce it.

## Content and sender name

- No disguised words (dots between letters, digits instead of letters), no hidden text, no more than two consecutive blank lines.
- Links as link text, not bare URLs to external domains.
- Subject: no fake "Re:" or "Fwd:", no emojis or symbols that imitate seals. Writing about payments, accounts or security is fine; a subject that pretends to be such a notice from another company or a system (for example "Your account has been locked") reads as phishing.
- Sender name: no emojis (Gmail is known to reject them), no "IMPORTANT"-style shouting, no other brand or person than the sender, no fake dialogue.
- Signature readiness is judged by `signatures`.
- A dead or misspelled copy (BCC) address causes bounces and delays.

## Timing

Delivery can take up to 72 hours when providers delay it. A missing "received" status minutes after sending is not yet a failure.

## Common misconceptions

Correct these when the customer raises them:

- "An external blocklist is the cause" — usually the list is: old contacts or no consent.
- "A new domain or a second domain fixes it" — providers recognise this; reputation follows the behaviour.
- "Warming services help" — providers detect them; they cost reputation.
- "The content is fine, so the list must be too" — volume after a long pause to an old list outweighs content.

## Limits of this check

Name what was not visible: live DNS, bounce codes, external blocklist status, domain age, the website and imprint, and placement at any mailbox provider. No check can predict inbox placement.

The sending statistics in the app (Tools → Analytics Reports → Versandstatistik) show the delivery rate, delivery by email type, delivery events over time and bounce categories, filterable by sender domain. The tools cannot read them. Point the customer there to check bounce categories and the sending volume of recent weeks across all email types, for example before a large send after a pause. Subaccount and agency logins to the account show them too.
