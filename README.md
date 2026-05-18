# ux-ui-skills

A standalone, distributable set of UX/UI agent skills for AI coding assistants. It targets two failure modes that plague AI-generated interfaces: *slop* — generic, template-default, framework-boilerplate UI that looks like every other AI-built screen — and *fiction* — UI ungrounded in the project's real design system, full of invented CSS class names, hallucinated design tokens, and components that don't exist. These skills carry the *method* for producing world-class UI (Linear/Notion/Vercel tier) in any codebase, not the answers for any one project. Each skill tells the agent how to look, what to ask, and what evidence to demand before touching a pixel; the project-specific answers — your tokens, your components, your interaction vocabulary — are scaffolded by the bootstrap skill and filled in once, then cited by every other skill from that point forward.

## Bootstrap into a project

```bash
python /Users/taylorwinfield/Sites/ux-ui-skills/bin/bootstrap.py <target-repo>

# Auto-detect design context gaps and scaffold only what is missing:
python /Users/taylorwinfield/Sites/ux-ui-skills/bin/bootstrap.py --detect <target-repo>
```

The bootstrap scaffolds missing design-context files idempotently and never overwrites existing ones.

## The 10 skills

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

Dog-fooded against the Brewing Trade codebase as its v1 acceptance test.
