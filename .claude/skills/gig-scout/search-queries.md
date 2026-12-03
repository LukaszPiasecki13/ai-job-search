# Gig Scout - queries

Used by `/gigs` step 3 (problem hunting) and as keyword reference for `tools/gig_scan.py`. Use WebSearch (standard) with the current month in the query; drop results without a visible date inside the last 14 days.

## Offer-side queries (clients who already posted a gig)

```
"looking for a freelance" Python FastAPI developer remote
"need a developer" Python API integration small project
"freelance" "AI agent" developer MCP OR LangGraph OR "Claude" remote Europe
"contract" "part-time" backend engineer Python "10-20 hours"
site:news.ycombinator.com "Who is hiring" contract freelance Python remote
site:upwork.com/freelance-jobs "FastAPI" "AI agent"
site:contra.com opportunities Python backend
site:weworkremotely.com contract Python
site:useme.com/pl/jobs Python API
zlecenie Python API integracja freelance zdalnie
szukam programisty Python do projektu AI krótkoterminowo
```

## Problem hunting (people describing a pain the candidate can fix)

Target phrasing, one query per line. Add `site:reddit.com`, `site:news.ycombinator.com`, `site:indiehackers.com`, `site:dev.to` or `site:linkedin.com/posts` as separate runs; search engines index few Reddit posts, so also list the subreddits for a manual look.

```
"anyone know a developer" automate OR integration OR script Python
"our script keeps breaking" OR "legacy script" Python need help
"I have an MVP" "need a backend" developer
"proof of concept" LLM OR RAG "looking for someone" freelance
"half-built" OR "inherited codebase" Python FastAPI help
"n8n" OR "Make.com" workflow too slow need developer API
"code review" OR "architecture review" freelance startup Python
"fractional CTO" OR "technical advisor" Python AI startup Europe
potrzebuję programisty Python automatyzacja procesów firma
szukam kogoś do integracji API i automatyzacji, mała firma
```

Subreddits to scan manually (new posts, sort by new): r/forhire ([HIRING] posts; automated access is blocked, so use a browser), r/hiring, r/PythonJobs, r/n8n, r/automation, r/SaaS (posts like "need a technical co-founder / dev"), r/Entrepreneur and r/smallbusiness (owners with manual processes), r/LocalLLaMA and r/LangChain (people stuck on agent/RAG builds), r/sysadmin (script/integration pain). Verify a subreddit exists and allows job/help posts before relying on it; Polish subreddits were not verified. Read each subreddit's rules first; many ban self-promotion.

## Fit check for a problem post

Keep it if all hold: (1) the problem is software the candidate has built before (Python backend, API integration, data automation, LLM/agent workflow, architecture review), (2) it can be scoped to days or a few weeks, (3) the poster is reachable and plausibly able to pay (company, funded startup, or a stated budget), (4) no German/US-hours requirement, (5) no red flags: unpaid trial, "equity only", tiny fixed price for large scope, request to work outside the platform on the first contact when the platform has escrow.

## Relevance keywords used by `tools/gig_scan.py`

Positive: python, fastapi, django, backend, api, ai agent(s), agentic, llm, rag, mcp, langchain, langgraph, openai, claude, genai, automation, architect(ure), tech lead, consultant, angular, react, typescript, terraform, gcp, azure, b2b, freelance, contract, part-time.
Negative: wordpress, shopify, php, laravel, ruby/rails, mobile (ios/android/flutter/kotlin/swift), game engines, web3/crypto/solidity, design/video/copywriting/SEO, data entry, junior/intern, unpaid.
Edit the dictionaries at the top of `tools/gig_scan.py` to retune.
