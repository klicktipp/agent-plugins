---
name: account-cleanup
description: Produces a read-only cleanup analysis of a KlickTipp account in four groups — orphaned tags, technical or campaign-relevant tags, likely duplicate contacts and inactive contacts — with clear criteria, dependencies and a prioritised recommendation, then carries out only single confirmed steps such as deleting an orphaned manual tag, marking inactive contacts with a tag or setting up the passive-contacts setting. Use when someone wants to clean up, tidy or declutter their KlickTipp account, asks which tags can go, how many inactive contacts or duplicates they have, or what to remove, even if they only say "clean up my account and show me what can go".
---

# KlickTipp account cleanup

The analysis changes nothing. It sorts the account into four groups, each with a stated criterion,
and ends with a recommendation. Every change afterwards is a separate step the customer confirms
for named objects, after a preview.

```
read tags + settings + duplicates + newsletters → four groups → report → confirmed single steps
```

## Ground rules

1. Read first, change nothing during the analysis.
2. A name decides nothing. Classify a tag by `get-tag` (`type`, `contactCount`, `usedBy`, `isTestContactTag`), never by how it is called.
3. A confirmation is a yes to an exact list the customer has seen. The report's list of orphaned tags (name, ID, 0 contacts, deleting is permanent) is that preview: "delete all orphaned tags" confirms exactly that list. Anything not shown that way — an unsure tag, a tag outside the report — gets its own preview first.
4. Not opening is no reason to delete a contact. Deleting removes the contact's history, including subscription, consent and unsubscribe records, and the customer may have retention duties. Recommend marking, re-engaging or excluding from sends. Deleting or unsubscribing contacts is the customer's decision and not a step of this skill.
5. Duplicates are merged or rejected in the app only.
6. Keep what the account could not tell you apart from what it did: say what was not read and why.
7. Report counts. Name individual contacts only when the customer asks for them.

## Order

```
- [ ] 1 Account and settings
- [ ] 2 Tag inventory
- [ ] 3 Duplicates
- [ ] 4 Inactive contacts
- [ ] 5 Report in four groups
- [ ] 6 Offer confirmed steps
```

### 1 Account and settings

Resolve the `accountId` once and pass it everywhere. Read `get-account-settings`: `passiveContactTag`,
`passiveContactAfterMonths` and `previewSubscriberMarkerTag` are needed in steps 2 and 4.

### 2 Tag inventory

List manual tags with `search-tags` (`type: "tag"`, `limit: 200`), then `get-tag` for
every one, several calls at a time. Read all of them before reporting; a tag that was not read goes
into no bucket. `search-tags` returns at most the 200 newest tags and cannot page further: when
`totalCount` is above 200, tell the customer before reading that the older tags — often the orphaned
ones — stay unread, offer to add tags by name fragments they give (`query`), and report
"X of `totalCount` read". Sort each manual tag into exactly one bucket:

| Bucket | Criterion | Group |
|---|---|---|
| Orphaned | `contactCount` 0 **and** `usedBy` empty, and none of the protected tags below | orphaned tags |
| Unused, still on contacts | `contactCount` > 0 and `usedBy` empty | orphaned tags, marked **unsure** |
| In use | `usedBy` not empty | technical / campaign-relevant |
| Protected | test-contact tag (`isTestContactTag`), the passive-contact tag, the preview marker tag, any tag another tag subscribes or unsubscribes (`subscribesToTagIds`, `unsubscribesFromTagIds`) | technical / campaign-relevant |

Tags KlickTipp sets itself (any `type` other than `tag`: sent, opened, clicked, form, payment …) are
technical by definition; count them, do not inventory them one by one.

For **unsure** tags say why: KlickTipp cannot see whether an external tool (API, n8n, Make, Zapier, a
shop) still sets the tag, and a tag may document something worth keeping, such as a purchase, a
consent or an unsubscribe reason. Ask before offering to delete them.

Near-identical names (`_1`, `Passiv` / `Passiv_1`) are a hint for the customer, not a merge. There is
no merge tool; merging means re-tagging contacts and changing every reference.

### 3 Duplicates

`search-duplicate-contacts` with the default `status: "open"`, following `nextCursor`. Count pairs and
contacts, not entries. Give the detection reason and confidence. The
customer merges or rejects each pair in the app; recommend "reject" where the pair is clearly two
people (for example test addresses from one browser).

### 4 Inactive contacts

Keep unreachable contacts (hard bounce, unsubscribed, never confirmed) apart from inactive ones:
they receive nothing anyway and are not a cleanup target of this skill.

**Passive-contact tag set** (`passiveContactTag` not empty): this is KlickTipp's own inactivity marker.
Report its name, the months, and its `contactCount` from `get-tag`. Inactive contacts are already
marked; no further tagging is needed. Name the limits: automatic opens by mail apps (such as Apple
Mail Privacy Protection) make some inactive contacts look active, and contacts subscribed less than
the set months ago are judged from their sign-up date.

**Not set:** say so, and offer to set it up (step 6). Contacts on tags that look like an inactivity
marker are no current count: nobody can tell from the account who set them or when.
For a list today, offer an approximation and say its cost first: read sent newsletters of the same
period (`search-newsletters`, status sent); if none were sent, say an approximation is not possible.
Otherwise read the contacts of each newsletter's `campaign-sent`, `campaign-opened` and
`campaign-clicked` tag (`search-contacts` takes one `tagId`, all pages); contacts that were sent to
but never opened or clicked are likely inactive. Call it an approximation and name the limits above,
plus: automation emails are not counted, and the sign-up date cannot be read, so contacts who joined
late look inactive.

### 5 Report

Four headed groups in this order: orphaned tags, technical / campaign-relevant tags, likely duplicates,
inactive contacts. Per group: the criterion in one line, the count, the objects (tags with name and
ID), unsure cases marked; for orphaned tags add that deleting them is permanent. Then a prioritised recommendation (safest first: orphaned tags with no
contacts; then inactive handling; duplicates in the app; unsure tags last) and what could not be read.

### 6 Offer confirmed steps

Offer only these. Each needs its own confirmation for named objects after the preview shown.

| Step | Preview before | Tool, then read back |
|---|---|---|
| Delete orphaned manual tags | exactly the tags to be deleted: name, ID, 0 contacts, no `usedBy`, how many, gone for good; unsure tags never in it | `delete-manual-tag` per confirmed tag; `search-tags` to verify; report refusals with their dependencies |
| Mark inactive contacts (approximation only) | new manual tag name (default `Cleanup \| Inactive`), number of contacts, that the new tag starts nothing because nothing uses it | `create-manual-tag`, then `tag-contacts` (up to 500 contacts per call) without `confirm` as preview, with `confirm: true` after the yes |
| Set up the passive-contact setting | tag, months (default 6), effect: a nightly job tags matching contacts, which can start automations that tag triggers | `update-account-settings`, then `get-account-settings` |

**Passive-contact tag requirements.** The setting accepts only a manual **universal** tag
(`multiValue: false`), and the tools cannot create one (see `tags`). So: find universal manual tags with `search-tags` (`type: "tag"`, `multiValue: false`) and
propose one whose name fits; use it only when the customer picks it. Otherwise ask the customer to
create a manual tag in the app and set it to universal there, then read it back with `get-tag`
(`multiValue: false`) before the update. Check its `usedBy`: whatever uses it will start for every
contact the nightly job tags.

Not offered here: deleting or unsubscribing contacts (ground rule 4; a single named contact →
`contacts`). Route to the app: merging or rejecting duplicates, renaming or merging tags.

## Known behaviour worth telling the user

- The passive-contact tag appears only after the next nightly run, not right after setting it up.
- Counts come from `get-tag` (`contactCount`); `search-contacts` gives no total.

## Boundaries

Single tags, their assignment and meaning → `tags`. Single contacts, deleting or unsubscribing one,
duplicates of one contact, pending double opt-in contacts → `contacts`. Unused custom fields →
`custom-fields`. Excluding inactive contacts from a send → `newsletter`. A
re-engagement campaign → `automation`. Bounce and spam diagnosis → `deliverability-check`. Account
statistics → `dashboard`.
