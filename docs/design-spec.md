# World-Class UX/UI Agent Skills — Design Spec

**Status:** shipped 2026-05-18 — standalone repo built at `/Users/taylorwinfield/Sites/ux-ui-skills` (its own git repo, 24 commits). All 10 skills authored and lint-passing; bootstrap scaffolder + structural linter TDD'd (13 tests). Brewing Trade dog-food acceptance **PASSED** (all 3 scenarios; see the skills repo's `docs/dogfood-acceptance.md`). One follow-up logged below.
**Last decision:** 2026-05-18
**Origin:** Resumes the 2026-05-04 UX/UI Agent Skills Curriculum session (`0c8f0daf-…`, continued `aefb870e-…`). All structural decisions below were locked on 2026-05-04; this spec re-derives the skill catalogue (never recorded) and consolidates everything Task 5/6 of the original 9-task plan was meant to produce.
**Related:** `docs/design-brief.md` · `docs/lupulin-system.md` · `docs/ux-vocabulary.md` · `.claude/agents/design-system.md` · `.claude/agents/ux-flow-designer.md` · `.claude/agents/ui-builder.md` · the flow-doc-first convention in `CLAUDE.md` · reference foundation: Nielsen 10 heuristics, Atlassian Design System, Linear Method, Rauno Freiberg craft essays, Brad Frost Atomic Design.

---

## The hard thing (read this first)

AI agents producing UI fail in two specific, repeatable ways:

1. **Slop** — generic, template-looking, framework-default output. Centered everything, no hierarchy, lorem ipsum, no empty/error/loading states, hover-only interactions, "exciting opportunities" copy. Competent-but-anonymous. The thing that makes an interface look AI-generated.
2. **Fiction** — UI decisions ungrounded in reality. Invented CSS classes, hallucinated design tokens, components that don't exist, patterns the design system never defined, demo data that doesn't match production shapes. Brewing Trade has eaten this exact bug class repeatedly — see `docs/postmortems/2026-04-25` invented-tokens, hallucinated `.lp-*` classes, the missing-factory-script class.

The hard realisation: **Brewing Trade already solved both — but the solution is project-locked.** It lives in a design brief, a Lupulin system doc, three bespoke agents, and a flow-doc-first process convention that exists nowhere else. Every consulting client Taylor works with starts from zero and re-eats the same bugs.

So this is not "teach an agent design." It is: **extract the discipline Brewing Trade learned the hard way into a standalone, bootstrappable skill set that any repo can adopt, and that dog-foods back onto Brewing Trade itself.** The skills don't carry Brewing Trade's *answers* (its tokens, its brief) — they carry the *method* for producing and grounding those answers anywhere.

If a skill encodes a Brewing-Trade-specific value rather than a portable method, that's a spec bug. Catch it in self-review.

---

## Who & why

**Primary consumer:** Brewing Trade itself — live, dog-fooded. The skill set must reproduce the quality bar the bespoke agents currently hold, or it has regressed.

**Secondary consumer:** Taylor's other consulting engagements. A fresh repo runs the bootstrap skill, answers the design-brief interview, and gets the same discipline with that project's brand, tokens, and constraints — not Brewing Trade's.

**Not in scope (locked 2026-05-04, Option C ruled too ambitious):** upstream user research / interviews, JTBD discovery facilitation, downstream usability testing. These are human-shaped, not agent-executable. The lifecycle covered is **mid**: from flow-doc thinking through to an implementation-ready spec, plus deep audit of existing UI (Option D, two-pronged; Option B lifecycle band per prompt P7736).

---

## Structural decisions (locked 2026-05-04 — recorded here, not reopened)

| Decision | Choice | Source |
|---|---|---|
| Format model | Matt Pocock `skills/engineering` SKILL.md shape: tight frontmatter (`name`, `description`), doctrine, process, red-flag table | obs #1463, #1467 |
| Deployment | Standalone, distributable; **bootstrap step** scaffolds its dependencies into the consuming repo (B+C) | obs #1471, #1472 |
| Lifecycle band | Mid — flow-doc → spec/implementation-ready + audit. Not full lifecycle | obs #1473, P7736 |
| Structure | Two-pronged: **feature-design track** (create) + **audit/refactor track** (grill) — Option D | obs #1473 |
| Guardrails | Two named categories: **anti-slop** and **anti-fictitious** | obs #1465, #1466 |
| Critique quality bar | Matt Pocock "grill-with-docs" depth — deeply interrogative, never surface-level | obs #1475, #1476 |
| Quality target | Linear / Notion tier | obs #1463 |

### Decisions resolved 2026-05-18 (Taylor)

| Open question | Resolution |
|---|---|
| Package home | **Standalone repo from day 1.** Not `brewingtrade/.claude/skills/`, not a superpowers plugin. Distributable independent of any consuming project; Brewing Trade is its first *consumer*, not its host. |
| v1 scope | **Both validation gaps pulled into v1.** `precision-copy-and-formatting` and `visual-hierarchy-and-type` are v1 skills, not v1.1. Catalogue is now **10 skills**. |

---

## Architecture: the v1 skill catalogue

Ten skills. Still sharp and non-overlapping — Pocock's philosophy is focused skills, not a sprawling taxonomy. Each is one SKILL.md. Grouped by the two prongs plus the foundation that both stand on.

```
foundation/
  bootstrapping-design-context     ← the bootstrap. Scaffolds the rest.
  grounding-before-designing       ← anti-fictitious core (data/component level)
  design-judgment-references       ← anti-fictitious core (judgment level); doctrine the others cite

feature-design track (create)/
  flow-doc-first                   ← process spine: artifact before production UI
  designing-states-not-screens     ← the #1 slop→craft differentiator
  visual-hierarchy-and-type        ← positive typographic/hierarchy craft (Vercel/Linear)
  interaction-craft                ← the Linear/Notion/Vercel-tier motion+behavior layer
  precision-copy-and-formatting    ← microcopy, money/number/date, destructive confirm (Stripe)

audit-refactor track (grill)/
  grilling-ui                      ← Pocock grill-with-docs DNA, applied to UI
  anti-slop-audit                  ← the named anti-slop guardrail, as an executable checklist
```

### 1. `bootstrapping-design-context` (foundation)
The Pocock repo-scaffold pattern. On first run in a repo, detects what design context exists and scaffolds what's missing **without clobbering**: a `design-brief.md` (product bible — interview-driven, not templated boilerplate), a `design-tokens.md`, an interaction/system doc, a `ux-vocabulary.md` (action/state/surface inventory), the flow-doc convention, and a design-system-steward agent stub. This is the portability mechanism — it carries the *structure* of grounding, the consuming project supplies the *content*. Idempotent; re-runnable as the project's design context matures.

### 2. `grounding-before-designing` (foundation, anti-fictitious — data/component level)
Hard gate before any UI is produced. The agent MUST read the brief, tokens, real component inventory, and production data shapes first. No designing from training data or first principles. Every component referenced must be grepped against the real component library; every token against the real token file; every data shape against real population rates. Unknown class = either a hallucination to fix or a new primitive that must be explicitly scoped. Generalises the `design-system` agent's "Do NOT answer from training data" rule and Brewing Trade's `business-context.md` grounding into a portable gate.

### 3. `design-judgment-references` (foundation, anti-fictitious — judgment level)
A doctrine skill (not a process skill) the others cite, so quality judgments are anchored to named, real methodology rather than vibes. Embeds: Nielsen's 10 heuristics (with the H4/H6/H8 slop-correlation note), Atlassian systems-thinking + accessibility-as-foundational, Linear Method (quality-as-recovered-craft, "write issues not user stories"), Rauno craft (motion communicates intent, invisible details, polish through constraint), Atomic Design (atoms→pages, non-linear). When `grilling-ui` flags something, the finding cites a principle here — not an opinion.

### 4. `flow-doc-first` (feature-design track — process spine)
Never produce production UI without a reviewable artifact first. Order is non-negotiable: brainstorm → flow doc (real styles, real-shape content, **all** states) → human reviews it rendered → only then spec → plan → implementation. Generalises Brewing Trade's hard-won convention (born from the 2026-04-25 home-card incident where production UI shipped unseen). The skill enforces the gate; the bootstrap skill installs the convention into the consuming repo.

### 5. `designing-states-not-screens` (feature-design track)
The single biggest slop→craft differentiator. World-class UI designs every state, not the happy path: empty, loading, partial, error, edge, over-limit, first-run, returning, offline. Empty state is treated as onboarding (the Notion lesson), not a blank. Maps directly to Nielsen H1 and the `ux-vocabulary` "show all states" discipline. A design that only shows the populated state is incomplete by definition here. This skill owns the *existence and design* of every state; the *copy and formatting* inside error/empty states is owned by `precision-copy-and-formatting` (skill 8).

### 6. `visual-hierarchy-and-type` (feature-design track)
The positive typographic-craft skill — not just the negative check inside `anti-slop-audit`. Type scale and why it's chosen, weight/size/colour as hierarchy signals, optical alignment, spacing rhythm on the scale, density control (the Notion lesson), contrast discipline (the Vercel/dark-mode lesson). Pulled into v1 per the 2026-05-18 decision. The thing that makes a screen *read* in the right order before the user consciously parses it — and the most common silent slop tell when absent.

### 7. `interaction-craft` (feature-design track)
The Linear/Notion/Vercel-tier motion+behavior layer. Motion communicates intent, never decoration (Rauno). Perceived performance over raw performance. Optimistic vs pessimistic UI chosen deliberately. Focus management, keyboard paths, restraint (Vercel/Geist motion discipline). This is the layer that separates "passes the heuristics" from "feels category-defining."

### 8. `precision-copy-and-formatting` (feature-design track)
The Stripe lesson, pulled into v1 per the 2026-05-18 decision. Documentation-grade microcopy (no marketing-speak, no "exciting opportunities"); error messages that teach, on the `[What's wrong]. [What to do].` structure Brewing Trade already proved; money/number/date/quantity formatting precision (locale-aware, the djmoney-postmortem class of bug generalised); destructive-action confirmation proportional to blast radius. Owns text and formatting wherever it appears; `designing-states-not-screens` (skill 5) owns which states exist, this skill owns what they *say*.

### 9. `grilling-ui` (audit-refactor track — the grill prong)
Matt Pocock grill-with-docs DNA, pointed at existing UI / flow docs / templates. Deeply interrogative, never surface-level — "really gets in there" (the locked quality bar). Produces a ranked findings report: **Blocking / Should / Consider**, each finding tied to a specific cited principle (`design-judgment-references`) or a concrete brief/token violation, each with the fix. No vague "could be cleaner" — every finding is anchored and actionable.

### 10. `anti-slop-audit` (audit-refactor track — the named guardrail)
The anti-slop guardrail as an executable checklist invoked by `grilling-ui` and runnable standalone: framework-default look, no visual hierarchy, centered-everything, lorem ipsum / unrealistic data, missing empty/error states, hover-only interactions, off-scale spacing, invented tokens/classes, marketing-speak copy, no loading affordance, inconsistent interaction across surfaces. Cross-references Nielsen H4/H6/H8.

---

## Validation against Linear / Stripe / Notion / Vercel

This is the catalogue check that S1376/S1377 began on 2026-05-04 and never recorded.

| Source | Lesson | Covered by | Verdict |
|---|---|---|---|
| **Linear** | Quality as recovered craft; opinionated defaults; speed as a feature; "write issues not user stories" | `design-judgment-references`, `interaction-craft` (perceived perf) | ✅ covered |
| **Notion** | Empty state as onboarding; consistency of interaction across surfaces; density control | `designing-states-not-screens`, `anti-slop-audit` (consistency) | ✅ covered |
| **Vercel** | Motion restraint; contrast/dark-mode discipline; first-impression polish | `interaction-craft` | ✅ covered |
| **Stripe** | Documentation-grade microcopy; money/number/date formatting precision; dangerous-action confirmation; error messages that teach | `precision-copy-and-formatting` (skill 8, pulled into v1) | ✅ covered |
| **Vercel/Linear** (typographic) | Visual hierarchy & type as craft | `visual-hierarchy-and-type` (skill 6, pulled into v1) | ✅ covered |

**Both gaps closed in v1 (2026-05-18 decision).** Validation originally surfaced these as v1.1 candidates under Option-C-don't-bloat discipline; Taylor chose to pull both into v1. The catalogue is now fully aligned with all four reference products with no known coverage gaps. This is a deliberate scope expansion from the 2026-05-04 minimum, not scope creep — it is bounded (two named skills, both with existing Brewing Trade raw material to generalise from) and closes the catalogue rather than opening it further.

---

## Skill gates (how the skills compose)

- `bootstrapping-design-context` runs **once per repo**, first. Everything else hard-fails with a clear message if the design context it scaffolds is absent.
- `grounding-before-designing` is a **precondition** of both `flow-doc-first` and `grilling-ui`. You cannot design or grill without having grounded.
- `flow-doc-first` **blocks** production implementation until the flow-doc review gate passes.
- `grilling-ui` **must** cite `design-judgment-references`; a finding with no anchored principle is itself a process failure the skill rejects.
- `anti-slop-audit` is callable standalone (cheap pre-PR check) or as a sub-routine of `grilling-ui` (deep audit).

---

## Deployment & bootstrap

**Standalone repo from day 1** (2026-05-18 decision). Its own git repository, distributable independent of any consuming project. Brewing Trade is its first *consumer*, not its host — the skill set is `git clone`'d / installed into Brewing Trade (and later consulting repos), never developed inside `brewingtrade/.claude/`. The bootstrap skill is the install experience — clean, idempotent, interview-driven for the brief, detection-based for everything else. Dog-fooding requirement: installing into Brewing Trade and running the bootstrap must reproduce (not regress) the discipline the `design-system` / `ux-flow-designer` / `ui-builder` agents currently enforce. That is the v1 acceptance test. Repo name TBD as the first implementation-plan task.

---

## Self-review (Task 7)

- **Placeholder scan:** none. Every skill has a concrete responsibility and a named source lesson.
- **Brewing-Trade-lock check (the spec's own hard rule):** skills 2, 4, 8 are the risk. Re-read — each carries *method* (grep components against the real library; artifact-before-production; the slop checklist) not Brewing Trade's *answers* (its `.lp-*` classes, its brief content). Passes, but `bootstrapping-design-context` must be implemented interview-driven, not by copying Brewing Trade's `design-brief.md` — flag this as the #1 implementation risk.
- **Contradiction check:** lifecycle is "mid / not full" yet `flow-doc-first` reaches into "plan → implementation." Resolved: the skill *gates* the handoff to implementation, it does not *do* implementation (that's `ui-builder`'s job, out of scope). Wording in skill 4 made explicit.
- **Overlap check:** `grounding-before-designing` (anti-fictitious, data level) vs `design-judgment-references` (anti-fictitious, judgment level) — distinct axes, intentionally split, documented. `anti-slop-audit` vs `grilling-ui` — one is a checklist, the other the interrogation that may invoke it. No redundancy.
- **Scope creep check:** validation found 2 gaps; Taylor chose to pull both into v1 (2026-05-18). Bounded and catalogue-closing, not open-ended — re-validated against all four reference products with zero remaining gaps. The Option-C rejection still holds (no upstream research / usability-testing skills added); this expansion is within the locked mid-lifecycle band.
- **Open questions:** resolved 2026-05-18. Package home → standalone repo from day 1. v1 scope → 10 skills. No open questions remain blocking Task 9.

---

## Next (gated on approval)

Task 8: your final go on this updated spec. Task 9 (only if approved): invoke `writing-plans` to break the 10 skills into an implementation plan. Plan task 1 = create the standalone repo (name TBD). Then build `bootstrapping-design-context` first, install into Brewing Trade, and dog-food the whole set against it as the v1 acceptance test.

---

## Audit log

- **2026-05-18 — shipped.** Plan `docs/superpowers/plans/2026-05-18-ux-ui-skills-repo.md` executed end-to-end via subagent-driven development (implementer + spec/quality review per task, fix-loops on every Important/Critical finding). Standalone repo `ux-ui-skills` created (MIT, 24 commits). Delivered: TDD'd stdlib bootstrap scaffolder (idempotent, no-clobber, clean missing-template error) + structural linter (enforces frontmatter/section-order/anti-placeholder; 13 tests); 6 interview-driven templates (zero borrowed project content — the #1 risk, independently anti-invention-audited); all 10 SKILL.md skills across foundation / feature-design / audit-refactor, each falsifier-first with ACCEPTANCE.md, all lint-passing; 5 accuracy-verified reference distillations (Nielsen/Atlassian/Linear/Rauno/Atomic). Notable review catches fixed: down-scope escape hatch in `grounding-before-designing`; job-vs-words copy-ownership seam re-cut and verified consistent bidirectionally between `designing-states-not-screens` ↔ `precision-copy-and-formatting`; `grilling-ui` anchoring hardened from presence-test to fit-test + grill operationalised as a clear-attempt loop; `anti-slop-audit` framework-default tell re-anchored H4→H8. Brewing Trade dog-food acceptance PASSED all 3 scenarios (grounding / grilling / states) — skills reproduce or strengthen the bespoke `design-system` / `ux-flow-designer` / `frontend-reviewer` agents without regression.
- **Follow-up (not a v1 blocker):** `bin/bootstrap.py --detect` is filename-coupled — it reports a canonical doc MISSING when a mature consumer has a richer differently-named equivalent (e.g. Brewing Trade's `lupulin-system.md` vs the scaffold's `interaction-system.md`). No-clobber still protects same-named files, but a naive non-`--detect` run could drop a redundant stub beside a superior bespoke doc. Recommended hardening: an alias/equivalent map or a "possible equivalent found, skipping" hint before scaffolding. Tracked in the skills repo's `docs/dogfood-acceptance.md`.
