---
name: "dns-setup"
description: "Use for KlickTipp sending-domain setup and DNS verification — which DKIM, DMARC, SPF, CNAME, TXT, MX and A records KlickTipp needs, what each one does, how to enter them correctly at whatever DNS host manages the domain, and requesting the DNS check in KlickTipp. Also use when a sending domain stays unverified, a record is reported missing or invalid, or the user asks what to enter for their domain."
---

# KlickTipp DNS setup

Help the user publish and verify the DNS records KlickTipp requires for a sending domain. Read the records from KlickTipp, explain what each one is for, help the user enter them at their DNS host, and verify them in KlickTipp. The user makes the change in their host's own DNS settings. KlickTipp's current record table, not the examples below, determines what to publish.

## Before you start

1. Identify the sending domain and obtain its current DNS record table from `get-sender-domain-dns-setup`. If KlickTipp tools are unavailable, ask the user to copy the record table from KlickTipp; do not infer values from the examples in this skill. Never ask for credentials.
2. Identify who hosts the authoritative DNS zone. With shell access, inspect the domain's NS records (for example, `dig +short NS example.com`); otherwise use an available DNS lookup tool or ask the user where they manage DNS. Nameservers can differ from the registrar, and nameservers alone may not identify the account the user can edit. Confirm the editable zone before proceeding.
3. Do not install or recommend tools, command-line clients or server connections for the DNS host. Host menus change often, so do not describe click paths or name menu items of a particular host either; say only that the record goes into the domain's DNS settings at the host. If the user cannot find the DNS settings, tell them to look in their host's own help for "DNS records" or "DNS settings" for the domain.
4. If the user needs the optional KlickTipp mailserver service for this domain, also offer the KlickTipp-assisted mailserver setup form as a choice alongside managing DNS themselves. Use this route only when the service is available to the account and domain; `dkimOnly` alone does not establish eligibility. If availability is not exposed by a KlickTipp tool, ask the user to confirm it in their KlickTipp domain settings rather than assume it. Prefer a domain-specific setup link returned by KlickTipp. If none is returned, link to `https://www.klicktipp.com/mailserver-domain-einrichten?mailserver_domain=DOMAIN_NAME`, replacing `DOMAIN_NAME` with the selected domain from KlickTipp, URL-encoded. Do not put hoster credentials in URL parameters; the user logs in and enters them directly in the form, and the agent does not collect or submit them. This requests assisted mailserver setup, not generic DNS setup, and does not replace the remaining DNS steps.
5. Guide the user record by record with the exact host, type, value, TTL, and priority from KlickTipp, and say what each record does. Have them inspect existing entries first and confirm the proposed changes before saving. Ask them to report back with non-secret record details or the verification result.

## Sources

KlickTipp documentation:

- [Create a sending address: Standard, Premium and Deluxe](https://www.klicktipp.com/de/support/wissensdatenbank/versandadresse-anlegen/)
- [Configure an Enterprise/Whitelabel domain and mail server](https://www.klicktipp.com/de/support/wissensdatenbank/whitelabel-versand-domains-und-logo-upload/)
- [Configure DMARC](https://www.klicktipp.com/de/support/wissensdatenbank/dmarc-fuer-bessere-e-mail-zustellung-einrichten/)
- [SPF guidance](https://www.klicktipp.com/de/support/wissensdatenbank/spf-definition-in-klicktipp/)

The articles explain the product workflow. The authoritative names and values for one domain come from its current KlickTipp DNS record table (via `get-sender-domain-dns-setup` when available), not examples from an article or this skill.

## Record sets

### Standard sender domain

Standard, Premium and Deluxe accounts normally create a `dkimOnly` domain. The MCP output should contain:

- Click-host `CNAME`, usually `www<number>.<domain>`.
- Two DKIM `CNAME` records at `ktdkim1._domainkey.<domain>` and `ktdkim2._domainkey.<domain>`.
- DMARC `TXT` at `_dmarc.<domain>`.

This is the three-CNAME-plus-DMARC setup described by the knowledge base. A separate SPF `TXT` is not normally needed unless the MCP output explicitly includes one.

### Enterprise/Whitelabel mail server

Full Whitelabel configuration can add these records when the domain's mail-server data contains them:

- Whitelabel alias `CNAME`.
- SPF `TXT` for the bounce/MX host.
- `MX` records for configured sending hosts.
- `A` records for configured sending hosts or bounce host.
- Informational landing-page `CNAME` records when linked landing pages exist.

The exact list is data-driven. Enterprise access only unlocks mail-server configuration; it does not prove that a domain already has the full record set. Trust `dkimOnly`, `optional`, `informational`, and the records returned by the tool.

### What each record does

Explain records in these terms; the user needs to know why, not only what:

- **DKIM `CNAME` (`ktdkim1`, `ktdkim2`)**: points to KlickTipp's signing keys, so mailbox providers can verify the signature KlickTipp adds for this domain. For KlickTipp mail this is what passes DMARC, so both are needed.
- **DMARC `TXT` (`_dmarc`)**: tells mailbox providers what to do with mail of this domain that passes neither aligned DKIM nor aligned SPF, and, with `rua`, where to send reports. It applies to all mail of the domain, not only KlickTipp's.
- **Click-host `CNAME` (`www<number>`)**: links and images in the emails use the user's own domain instead of a shared KlickTipp domain.
- **SPF `TXT`**: lists the servers allowed to send for that host. One SPF record per name.
- **`MX` and `A` (Enterprise mail server)**: identify the sending and bounce hosts of the KlickTipp mail server; publish them only when KlickTipp lists them.

## Interpret MCP output

- `expectedTypes` lists accepted record types. Use the first type for a new record unless an existing accepted alternative should be preserved.
- `expectedValues` lists accepted alternatives, not values that must all be created. For a new record, use the first value for the selected type. Preserve an existing value when the tool already reports it valid.
- `expectedTtl` is the requested TTL. A provider may enforce another supported TTL.
- `expectedPriority` applies to records such as `MX`.
- `optional: true` means absence does not block the domain in its current lifecycle state.
- `informational: true` means the record is checked and displayed but excluded from sending-domain validity.
- `status` and `actual*` describe the last persisted check. `get-sender-domain-dns-setup` does not perform live DNS resolution.
- `checkedAt` later than `lastDnsCheckRequestedAt` shows that the saved result is newer than the last requested check; it does not reveal whether a scheduler, manual action or another mechanism triggered it. Report the timestamp and mark the cause as unknown.
- A valid existing DMARC policy can differ from the suggested value. Never create a second DMARC policy merely to match the suggestion.

## Workflow

1. If KlickTipp tools are available, use `list-sender-domains` before adding anything. Use `create-sender-domain` only when the user asked to add a new KlickTipp sending domain. Obtain its exact record table from `get-sender-domain-dns-setup`; otherwise use the table the user provides from KlickTipp. After every initial read or refresh, show every returned record, including valid and unchanged records, with host, expected types and values exactly as returned, TTL, priority, optional or informational status, stored validation status and known actual value. Do not present missing optional or informational records as blockers or required changes.
2. Have the user check the existing records at every requested host before proposing changes; with a DNS lookup tool, read them yourself. Check the full record set where a change could affect other values.
3. Explain the minimal create/update operations, one record at a time, check them against "Common mistakes at any DNS host" below, and have the user confirm the values before they save them.
4. Guide only the changes in KlickTipp's record table. Do not suggest altering nameservers, web records, MX records, or mail routing unless KlickTipp's record table calls for them.
5. Verify against public DNS when a lookup tool is available (for example, `dig +short <TYPE> <host>`). Otherwise ask the user to check in KlickTipp or a public DNS lookup page. Do not treat a saved provider entry as proof that it has propagated.
6. When KlickTipp tools are available, use `request-sender-domain-dns-check` after propagation is visible. The check is asynchronous and has a 60-second cooldown; during the cooldown the tool returns the stored request with `cooldownActive: true` instead of queueing another check. Poll `get-sender-domain` and `get-sender-domain-dns-setup` until the stored check result changes. Without these tools, guide the user through KlickTipp's verification page. Report propagation as pending rather than creating duplicates.

Safety rules:

- Never ask the user for a password, API token, or recovery code of their DNS host, in chat or anywhere else. They log in to their host themselves.
- Stop when a requested CNAME name already has another record type; a CNAME cannot coexist with it. Clarify before anything is deleted.
- When `_dmarc` already exists, keep the existing policy if it is valid; never add a second DMARC record.
- Never let a second `v=spf1` record appear at one name. Show one merged value; the user replaces the existing record with it.

## Common mistakes at any DNS host

Check these before the user saves, whatever the host:

- **Name field.** Many hosts append the domain to the name themselves. Entering `_dmarc.example.com` there creates `_dmarc.example.com.example.com`. Ask whether the form shows the domain after the name field; if it does, enter only the part before it (`_dmarc`, `ktdkim1._domainkey`, `www1`).
- **CNAME target.** Copy the target exactly. If a lookup afterwards shows the target with the user's own domain appended (`….klicktipp.com.example.com`), the host treated it as relative: re-enter it with a trailing dot.
- **Subdomain first.** Some hosts only accept a CNAME or TXT at `www<number>` or `_dmarc` after that subdomain has been created; then create it first, without other records.
- **Proxy or CDN switches.** Some hosts offer to route a record through their proxy or CDN. Leave that off for KlickTipp records: a proxied CNAME answers with the proxy's addresses instead of the KlickTipp target, so KlickTipp's check cannot find it.
- **TXT values.** Enter the value without extra quotes unless the form asks for them.
- **TTL.** Use KlickTipp's TTL if the host lets you choose; a host minimum above it is fine.
- **Propagation.** A saved record can take minutes to hours to become visible. Do not add it again while waiting; check with a lookup and then request the check in KlickTipp.
