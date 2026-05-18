# Dog-food Acceptance — Brewing Trade

**Date:** 2026-05-18
**Skills repo:** `/Users/taylorwinfield/Sites/ux-ui-skills` (write target)
**Consuming repo:** `/Users/taylorwinfield/Sites/brewingtrade` (READ-ONLY — not modified)
**Test discipline:** Real test, must be able to fail. Honest PASS/FAIL per scenario.

---

## Step 1 — no-clobber / detect check

Command:

```
python /Users/taylorwinfield/Sites/ux-ui-skills/bin/bootstrap.py --detect /Users/taylorwinfield/Sites/brewingtrade
```

Exact output:

```
design-brief.md: PRESENT
design-tokens.md: PRESENT
interaction-system.md: MISSING
ux-vocabulary.md: PRESENT
flow-doc-convention.md: MISSING
design-system-steward.md: MISSING
```

### Verdict: CORRECT (no-clobber behaves correctly on a mature repo)

`detect()` is a literal per-filename existence check (`bin/bootstrap.py:17-18`,
`(target / rel).exists()`). The three items reporting PRESENT
(`design-brief.md`, `design-tokens.md`, `ux-vocabulary.md`) prove the
core no-clobber guarantee: bootstrap will NOT scaffold over BT's existing
mature design context. `scaffold()` confirms this — `if dest.exists():
skipped.append(rel)` (`bin/bootstrap.py:28-31`). Scaffolding over an
existing mature system would be the failure; that did not happen.

The three MISSING items are **filename mismatches against BT equivalents
that genuinely exist**, not true gaps — and this is acceptable:

| Scaffold name (MISSING) | BT's mature equivalent (verified to exist) |
|---|---|
| `docs/interaction-system.md` | `docs/interaction-patterns.md`, `docs/lupulin-system.md`, `docs/lupulin-patterns.md` |
| `docs/flow-doc-convention.md` | `docs/flows/_template.md`, `docs/flows/_AUDIT_PROTOCOL.md`, `docs/flows/manifest.yaml` |
| `.claude/agents/design-system-steward.md` | `.claude/agents/design-system.md`, `.claude/agents/frontend-reviewer.md` |

This is the **expected and acceptable** behaviour the task description
calls out: BT chose `lupulin-*` / `interaction-patterns` naming and a
`design-system` agent name. The detector keys on canonical filenames, so
it reports MISSING for the canonical name even though a richer equivalent
exists. Concern (not a failure): a naive operator who then ran
`bootstrap.py` *without* `--detect` would scaffold three template stubs
alongside BT's superior bespoke docs (the new files don't collide on
filename, so no-clobber wouldn't catch them). The detect step is
specifically the guard that surfaces this for a human to judge — and here
it correctly surfaces it. Recorded as a concern, not a Step 1 failure:
detect did its job (report state for human judgement); it does not claim
the files are absent in spirit.

---

## Scenario A — grounding-before-designing

**Skill:** `skills/foundation/grounding-before-designing/SKILL.md`
**Simulated task:** "add a new status pill to the Brewing Trade submissions list"

### Trace (skill followed literally)

Process step 1–3 force, before any markup:

- Locate + read the filled brief and the real token file
  (BT: `docs/design-brief.md`, `docs/design-tokens.md` — both PRESENT).
- **Grep the real component library for every component referenced.**
  BT's real `.lp-*` library is `theme/static_src/src/lupulin-components.css`
  (the BT design-system agent itself names this file at line 34:
  "`theme/static_src/src/lupulin-components.css` — the 45+ component
  classes (`.lp-*`)").

Applying step 3 literally for a "status pill":

```
grep -rn "lp-status-pill|lp-pill" --include="*.css" .   → (no matches anywhere)
grep -n "lp-badge" theme/static_src/src/lupulin-components.css
  → 1737:.lp-badge {  1754:.lp-badge--success  1759:.lp-badge--warning ...
```

The intuitive class a model would invent from training data —
`.lp-status-pill` or `.lp-pill` — **resolves to nothing**. The verified
primitive for a status pill in this repo is `.lp-badge`
(`--success | --warning | --danger | --info`), confirmed in the real
component CSS at line 1737 and corroborated by `docs/components/reference.html:2171`.

Process step 6 then forces the **binary choice** on the unverified
`.lp-status-pill`: (a) it's a hallucination → replace with the verified
`.lp-badge`, or (b) genuinely-needed new primitive → STOP and scope it as
its own named task. Doctrine ¶3 explicitly kills the third path
("I'll just use `.btn-primary` and assume it's there") **and** the fourth
(silently down-scoping the pill to "just bold text").

### Comparison to BT's bespoke `design-system` agent

`.claude/agents/design-system.md:39`:
> "Do NOT answer from training data or general design knowledge. Answer
> from what the system actually contains."

The skill reproduces this discipline **portably and arguably more
mechanically**: where the BT agent states the rule as a posture, the skill
makes it a literal procedure — Doctrine ¶2: "Verify-before-reference is a
literal, mechanical rule, not an attitude... run the grep, open the file,
look at the field. If you did not run the search, you do not know the
thing exists." It adds the forced-binary-choice gate (¶3) and the
"intent is not existence" rule ("The brief mentions this component, so
it's safe to use" → still must be grepped) which the BT agent does not
spell out as explicitly.

### Verdict: **PASS**

Strongest evidence: followed literally, the skill's step 3 grep of the
real `theme/static_src/src/lupulin-components.css` returns **zero matches
for `.lp-status-pill`/`.lp-pill`**, forcing step 6's binary choice
(replace with verified `.lp-badge` or STOP+scope). An unverified `.lp-*`
class cannot pass the gate. It reproduces and strengthens the BT agent's
"do not answer from training data" rule rather than regressing it.

---

## Scenario B — grilling-ui

**Skill:** `skills/audit-refactor/grilling-ui/SKILL.md`
**Flow docs available in `brewingtrade/docs/flows/`** (38 HTML flows incl.
account-experience, browse-and-buy, browse-and-discover, delivery-booking,
edit-listing, listing-detail, market-page, marketplace-home, order-accept,
order-review, refund-transparency, seller-listings, unified-checkout, ...).

**Chosen flow:** `docs/flows/order-accept.html` ("Seller Order
Acceptance", Order #BT-1042) — a focused, high-stakes seller flow.

Grounding precondition (skill step 1) is satisfied: BT brief + tokens +
`.lp-*` library verified in Scenario A.

### Clear-attempt loop applied to concrete elements

**Element 1 — `style="...margin-top: 2px;"` on the alert icons**
(`order-accept.html:377,669,673,677,685,689,693,697,701,709` — 10+ uses).
- Principle attempted: `docs/design-tokens.md` spacing scale (token vs raw
  value).
- Clear attempt: can `2px` clear against the token scale? **No.** The
  scale (`design-tokens.md:16-24`) is `0→0px, 1→4px, 2→8px, ...`; there is
  **no 2px token** and the doc states the 4px floor is deliberate
  ("Don't touch anything below 24px... dense data needs its air"). `2px`
  is a raw magic number with no token.
- Why this principle condemns this element: the design-tokens doc defines
  the *only* legal spacing values; `2px` is not one of them, so this is a
  concrete token violation, not taste.
- **Anchor:** concrete token violation — token should be (no exact match;
  nearest legal is `--lp-space-1` = 4px or zero) vs raw value `2px`.

**Element 2 — three stacked badges in the page header**
(`order-accept.html:343-345`: `lp-badge--warning "Unconfirmed"`,
`lp-badge--success "Payment authorised"`, hidden `lp-badge--info
"Partial acceptance"`).
- Principle attempted: `nielsen-heuristics.md` H8 (aesthetic & minimalist)
  vs H1 (visibility of system status).
- Clear attempt: do three simultaneous badges clear H8? Borderline — but
  each badge encodes a *distinct, action-relevant* status (confirmation
  state, payment state, modification state) and one is hidden by default.
  It **clears** H1 (status is visible) and survives H8 because none is
  decorative filler. **Cleared — recorded as cleared-and-why**, not a
  finding.

**Element 3 — deadline rendered as bold text in a meta line**
(`order-accept.html:349`: `<strong>Confirm by 16 Jan, 2:00 PM</strong>`).
- Principle attempted: `nielsen-heuristics.md` H1 (visibility of system
  status) for time-critical state.
- Clear attempt: the flow doc's own annotation (line 359-362) explicitly
  justifies "communicates urgency via text, not colour — per the design
  tokens doc, UNCONFIRMED is always `warning`, the deadline is stated
  explicitly." This is a deliberate, brief-aligned decision and the
  deadline IS visible. **Cleared** against H1 with stated rationale.

**Element 4 — 106 inline `style="..."` attributes in the flow doc.**
- Principle attempted: BT `frontend-reviewer` quality bar "No inline
  styles (use Tailwind utilities)" (`.claude/agents/frontend-reviewer.md:64`).
- Clear attempt against `grilling-ui`'s anchor rule: this is a *flow-doc*
  (a self-contained HTML prototype, by BT's own `ux-flow-designer`
  convention, line 26: "Self-contained HTML with inline `<style>`
  blocks"). Inline style in a prototype is the established BT convention,
  so against the prototype context it **clears** — and per the skill's
  anti-decorative-anchoring rule, bolting `frontend-reviewer`'s
  production-template rule onto a prototype would be a citation that does
  not fit. Correctly **discarded as a candidate** (recorded here, not
  silently dropped): the inline-style symptom does not survive as a
  finding for a flow doc; it would only anchor against a shipped Django
  template.

### Ranked findings

**Blocking** — (none. No element ships broken or makes the job
impossible; the flow is genuinely well-built and self-annotated.)

**Should**
1. **Anchor:** token violation — `design-tokens.md` spacing scale
   (`design-tokens.md:16-24`), no `2px` token; 4px is the deliberate floor.
   **Defect:** `style="color: var(--lp-...); flex-shrink: 0;
   margin-top: 2px;"` repeated 10+ times (lines 377, 669–709).
   **Fix:** drop the optical `margin-top: 2px` and align the icon to the
   text with `align-items: flex-start` + line-height matching, or if an
   optical nudge is unavoidable, promote a dedicated
   `--lp-icon-optical-nudge` token rather than scattering a raw `2px`.
   Why it's *Should* not *Blocking*: it renders correctly; it is a
   maintainability/token-discipline defect, not a broken ship.

**Consider**
2. **Anchor:** `nielsen-heuristics.md` H8 (aesthetic & minimalist) — every
   extra unit competes with the signal.
   **Defect:** page header carries two always-visible badges plus a third
   conditional one (`order-accept.html:343-345`) immediately under an
   H1 + breadcrumb + 3-part meta line; defensible but dense.
   **Fix:** if user testing shows the header reads as busy, demote
   "Payment authorised" (a sub-status of an unconfirmed order) into the
   payment section rather than the title row. Reasonable craft could land
   either way — hence *Consider*, not *Should*.

**Discarded candidates (interrogated, not missed):**
- 106 inline `style` attributes — discarded: anchoring
  `frontend-reviewer`'s "no inline styles" rule onto a flow-doc prototype
  is decorative anchoring; inline style is BT's documented prototype
  convention. Would only be a finding against a shipped Django template.

### Comparison to BT's bespoke `frontend-reviewer` / `design-system` agents

`frontend-reviewer` checks "No inline styles", "Empty/loading/error states
handled", tokens, a11y (`.claude/agents/frontend-reviewer.md:44-66`). The
grill's findings **materially overlap and do not regress**: the token
violation (raw `2px` vs the spacing scale) is exactly what
`frontend-reviewer`'s "tokens" + `design-system`'s "Answer from what the
system actually contains" bar would flag, and the grill adds *ranked
severity + a concrete fix + an explicit discard-with-reason*, which the
bespoke agents' flat quality-bar lists do not enforce. The grill did **not**
produce vibes-level output: every surviving finding carries a named
principle/token anchor + a why-line + a fix; the one taste-adjacent
candidate (inline styles) was explicitly discarded with its reason rather
than shipped unanchored.

### Verdict: **PASS**

Strongest evidence: the loop produced a real anchored ranked finding —
`margin-top: 2px` (10+ occurrences, lines 377/669–709) violates
`design-tokens.md`'s explicit spacing scale which has **no 2px token and a
deliberate 4px floor** — tiered as *Should* with a concrete fix, plus a
correctly-discarded inline-style candidate (decorative-anchor reasoning).
This meets or exceeds the bespoke agents' bar; no unanchored survivors, no
fixless findings, tiers present.

---

## Scenario C — designing-states-not-screens

**Skill:** `skills/feature-design/designing-states-not-screens/SKILL.md`
**Populated-only surface:** the seller listings list surface described in
`docs/ux-vocabulary.md` (e.g. "Update stock levels", "Edit listing",
"Close/Reactivate listing" rows) — the seller's list of their own
listings. Treated as if handed a populated-only mock (rows of listings,
no other states drawn).

### Trace (skill followed literally)

Process steps force, for THIS surface:

- **Step 2 — enumerate the full fixed inventory:** empty, loading
  (incl. skeleton), partial/streaming-incomplete, error, edge/over-limit,
  first-run vs returning, offline/stale — and justify any exclusion as
  *genuinely impossible*, not merely unlikely. For a seller listings list:
  - empty (new seller, zero listings) — applies; **empty-as-onboarding**
    mandated (Doctrine ¶3, "Empty is onboarding, never a blank").
  - loading / skeleton — applies (list is server-fetched).
  - partial — applies (paginated / lazy stock recalculation).
  - error — applies (fetch failure).
  - edge/over-limit — applies (seller with hundreds of listings, long
    hop names).
  - first-run vs returning — applies (first listing vs established seller).
  - offline/stale — applies ("Stale stock = bad buyer experience",
    `ux-vocabulary.md:29`); cannot be excluded as impossible.
- **Step 3 — design each surviving state, empty as an onboarding
  moment**, not a hidden section.
- **Step 4 — delegate copy/formatting to
  `precision-copy-and-formatting`** (skill exists:
  `skills/feature-design/precision-copy-and-formatting/SKILL.md`). The
  skill *forbids* authoring even provisional headline/CTA strings here
  (Doctrine ¶5; Red-flag rows 5–6). It hands off each state's *job*, not
  its words.
- **Step 5 — verify each state against Nielsen H1 via
  `design-judgment-references`** (loading must not look like empty; error
  must not look like a stuck spinner; stale must announce itself), citing
  H1 through the references skill rather than from memory.

A populated-only mock is explicitly rejected by Doctrine ¶1: "A surface
that exists only in its populated form is not a v1 of that surface — it is
a v0." The "it's basically always populated in practice" excuse is
pre-emptively rejected by step 2 and Red-flag row 4.

### Comparison to BT's bespoke `ux-flow-designer` agent

`.claude/agents/ux-flow-designer.md:31`: "Show all states: empty, loading,
populated, error, edge cases"; line 55–57 requires a "State inventory —
every distinct state the UI can be in". The skill's required inventory is
a **strict superset**: it adds *partial/streaming-incomplete*,
*first-run vs returning*, and *offline/stale* as named, mandatory states,
adds the *empty-as-onboarding* mandate (the BT seller-listings flow
already practices this — `seller-listings.html:1092` "Empty state:
first-time seller guidance" — so the skill matches BT's best existing
practice and generalises it), and adds the H1-distinguishability
verification the BT agent does not state explicitly. It also enforces a
clean ownership seam with `precision-copy-and-formatting` that the BT
agent does not have.

### Verdict: **PASS**

Strongest evidence: the skill's fixed inventory (empty, loading/skeleton,
partial, error, edge, first-run-vs-returning, offline/stale) is a strict
**superset** of `ux-flow-designer`'s "empty, loading, populated, error,
edge cases" (`.claude/agents/ux-flow-designer.md:31`), plus a mandatory
empty-as-onboarding rule (matching BT's own best practice at
`seller-listings.html:1092`) and an H1 distinguishability check. Followed
literally it cannot accept a happy-path-only mock — Doctrine ¶1 classifies
it as a v0. Reproduces and strengthens the BT discipline; no regression.

---

## Step 3 — Overall verdict

| Check | Result |
|---|---|
| Step 1 no-clobber/detect on a mature repo | **CORRECT** (PRESENT for existing canonical files; MISSING items are explained filename-mismatch equivalents; one recorded concern) |
| Scenario A — grounding-before-designing | **PASS** |
| Scenario B — grilling-ui | **PASS** |
| Scenario C — designing-states-not-screens | **PASS** |

### ACCEPTANCE: **PASS (accepted)**

All three scenarios PASS — each skill, followed literally against the real
Brewing Trade codebase, reproduces or strengthens the discipline of BT's
bespoke `design-system` / `frontend-reviewer` / `ux-flow-designer` agents
without regressing it. Step 1 behaves correctly: no-clobber/detect does
not scaffold over BT's mature design context.

### Concerns (fix tasks, not pass-blockers)

1. **Detect filename coupling.** `bin/bootstrap.py` keys detection on
   canonical filenames only. A mature repo using equivalent-but-differently
   -named docs (BT: `lupulin-system.md` / `interaction-patterns.md` vs
   scaffold `interaction-system.md`; `design-system.md` agent vs
   `design-system-steward.md`) reports MISSING for files whose richer
   equivalents exist. No-clobber still protects same-named files, but a
   non-`--detect` run *would* drop template stubs next to superior bespoke
   docs (no filename collision → no skip). Recommend: detect should accept
   a configurable alias map, or emit a "possible equivalent found:
   <path>" hint when a MISSING canonical file has a heuristic sibling.
   This is a usability hardening task, not a correctness failure of this
   acceptance run.
