# Search Queries for Job Scraper

<!-- SETUP: Customize these queries based on your skills, target roles, and location -->

## Installed portal CLIs (primary for `/scrape`)

`/scrape` discovers every portal skill under `.agents/skills/*/SKILL.md` and runs its CLI first. None ship with AI Job Search: copy the ones for your market from [community-portals](https://github.com/ai-job-search-dev/community-portals) (e.g. `linkedin-search`, `freehire-search` under `portals/global/`), or build one with `/add-portal`. You do **not** need a matching `site:` line below for those CLIs to run.

The `site:` query templates in this file are the **WebSearch fallback** — for portals without a CLI, company career pages, or when a CLI fails.

**Language scope:** write every query category in every language listed in your CLAUDE.md Languages table (typically 1-2, sometimes more). A posting requiring a language you have *not* declared, as a job condition, is excluded before scoring; a posting requiring a *higher level* than you declared in a language you *do* work in is flagged for your own judgment, not excluded — see `04-job-evaluation.md`'s Language Gate, the single source of truth for this rule. Translate each category's keywords rather than machine-translating word-for-word (e.g. "Frontend Developer" -> "Desarrollador Frontend", not a literal word-for-word translation) if you work in more than one language.

## Search Sites

Primary (your market's job boards - scaffold one with `/add-portal`):
- **pracuj.pl** - Poland's largest general job board
- **justjoin.it** - IT job board (salary ranges, remote filter)
- **nofluffjobs.com** - IT job board (salary ranges, remote filter)
- **bulldogjob.pl** - IT job board
- **linkedin.com/jobs** - LinkedIn job listings (filter: Poland, Remote; also Kraków); also covered by the community `linkedin-search` CLI once installed
- **pl.indeed.com** - Indeed Poland

Secondary (company career pages via Google):
- Direct Google searches with `site:` filters for known target companies (none specified yet; open to any sector)

## Query Categories

Queries are grouped by priority. Write **each category in every language from your Languages table** (Polish and English; French is A1 and not used for search). Remote work is the default: add `remote` / `zdalnie` to every query.

Each priority has two kinds of block. **Plain terms** blocks are what the portal CLIs consume: one term per line, one CLI call per term, no `OR`, no `site:` prefix, and no location (the CLI's location flag, or the city in `--query` where that portal's SKILL.md says so, carries it). Quote a multi-word phrase only if the portal's `Query syntax:` line says quoting is honoured. **WebSearch-only** blocks are Google syntax (`site:`, quotes, `OR`) for the fallback path and are never passed to a CLI.

**Organize by function, not job title.** The same underlying work carries different titles across companies and markets. Name each priority category after the function it covers and list several plausible job titles as query variants.

### Priority 1: Backend / Full-stack Engineering (Python)

These match your strongest and most desired career direction.

#### Plain terms (portal CLIs)

```
Python Developer
Backend Developer
Backend Engineer
Full-stack Developer
Python FastAPI
Programista Python
```

#### WebSearch-only (`site:` fallback)

```
site:justjoin.it "Python" remote
site:nofluffjobs.com "Backend" Python remote
site:pracuj.pl "Programista Python" praca zdalna
site:linkedin.com/jobs "Python Developer" Poland remote
```

### Priority 2: AI Engineering / Agentic Software Delivery

These match your domain expertise in GenAI and AI agents.

#### Plain terms (portal CLIs)

```
AI Engineer
GenAI Engineer
LLM Engineer
AI Agent Developer
inżynier AI
```

#### WebSearch-only (`site:` fallback)

```
site:justjoin.it "AI Engineer" remote
site:nofluffjobs.com "GenAI" OR "LLM" remote
site:linkedin.com/jobs "AI Engineer" Poland remote
site:pracuj.pl "AI Engineer" praca zdalna
```

### Priority 3: Tech Lead / Architect / Technical PM

Leadership and architecture roles building on your technical ownership at Deloitte.

#### Plain terms (portal CLIs)

```
Tech Lead
Technical Lead Python
Solution Architect
Software Architect
Technical Project Manager
Technical Product Owner
Architekt oprogramowania
```

#### WebSearch-only (`site:` fallback)

```
site:justjoin.it "Tech Lead" OR "Architect" Python remote
site:nofluffjobs.com "Solution Architect" remote
site:linkedin.com/jobs "Technical Project Manager" Poland remote
site:pracuj.pl "Tech Lead" OR "Architekt" praca zdalna
```

### Priority 4: Broader Software Engineering / Contract

Wider net, including B2B and occasional freelance contracts.

#### Plain terms (portal CLIs)

```
Software Engineer
Senior Software Engineer
Python contractor
Freelance Python developer
Business Analyst IT
```

#### WebSearch-only (`site:` fallback)

```
site:linkedin.com/jobs "Software Engineer" Poland remote B2B
site:justjoin.it "Software Engineer" remote B2B
site:nofluffjobs.com "Python" remote B2B
```

## Location Filter

Remote work is required. When evaluating results, apply:
- Fully remote (Poland, or EU/worldwide remote that allows employment or B2B from Poland): ideal
- Hybrid in Kraków with occasional office presence (up to 1-2 times per month): acceptable
- Hybrid in Kraków with 1 office day per week: borderline, flag for the user
- Hybrid with more than 1 office day per week, or on-site: too far (deal-breaker)

## Language Filter

Your working languages and levels are in CLAUDE.md's Languages table. When filtering scraped results, apply `04-job-evaluation.md`'s Language Gate: a posting requiring a language you haven't declared at all is excluded; a posting requiring a higher level than you declared in a language you do work in is not excluded, flag it clearly instead (see `job-scraper/SKILL.md`'s Step 3 "Quick Fit Assessment" for how the flag surfaces in `/scrape` output). Postings simply *written* in a language you don't work in, that don't require it on the job, are fine.

## Date Filter

Only include jobs posted within the last 14 days, matching `/scrape` Step 1b.3: use a supported recency filter or filter the returned publication dates client-side. A future application deadline does not bypass this discovery window; `/rank` handles deadline expiry and urgency separately after discovery. If a posting date cannot be determined, include it but flag as "date unknown".

## Adapting Queries

If the user specifies a focus area, select queries from the matching category and also generate 2-3 custom queries for that focus. For example:
- "/scrape [focus_area]" -> relevant category queries + custom focus-specific queries
