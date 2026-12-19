---
name: opportunity-verifier
description: Verify a scholarship, hackathon, grant or internship listing against its official page before recommending it. Use when a user shares an opportunity link or asks whether they are eligible, what the deadline is, or what documents are required. Powered by TinyFish TinySearch and TinyFetch.
---

# Opportunity Verifier (TinyFish Skill)

Aggregators exaggerate. This skill never trusts a listing site: it finds the
official page, reads it, and reports eligibility with source links.

## When to use
- User pastes a scholarship / hackathon / grant / internship link.
- User asks "can I apply?", "what is the deadline?", "is this real?".
- Building a shortlist of opportunities for a specific student profile.

## Workflow
1. **Find the official page.** If the given link is an aggregator or social
   post, call TinySearch (`GET https://api.search.tinyfish.ai`) with the
   program name plus the organizer's name, `purpose` set to
   "official program page with eligibility and deadline". Prefer the
   organizer's own domain over any listing site.
2. **Read it.** Call TinyFetch (`POST https://api.fetch.tinyfish.ai`,
   `format: "markdown"`) on the official URL. Always check `errors[]` —
   HTTP 200 can still contain per-URL failures such as `login_required`
   or `bot_blocked`. If fetch fails, say so; never fill gaps from memory.
3. **Extract exactly five things:** who is eligible (degree level, age,
   nationality, language certificate), deadline with timezone, what is
   covered (tuition / stipend / travel), required documents, and how to
   apply. Quote short phrases; link the page for everything.
4. **Judge against the profile.** Compare each requirement with what the
   user actually has (enrollment status, transcripts, passport, language
   scores). Mark each requirement PASS / FAIL / UNKNOWN. UNKNOWN means
   the official page does not say — never guess it into a PASS.
5. **Report blockers first.** Lead with any FAIL, then deadline, then the
   checklist of documents still missing. End with the official link.

## Rules
- REST auth is the `X-API-Key` header; `Authorization: Bearer` is rejected.
- Search and Fetch are free; do not spend TinyAgent runs on pages that
  TinyFetch can read. Escalate to TinyAgent only when the facts sit behind
  interaction (tabs, forms, pagination).
- Never invent a deadline, amount, or eligibility rule. If the official
  page is silent, the answer is "not stated — ask the organizer".
- A gift-card / bounty claim, a "guaranteed" scholarship, or a fee to apply
  is a red flag: surface it explicitly.

## Example
Input: "Is this fully funded scholarship real for a junior-college student?"
Output: official link, eligibility table with PASS/FAIL/UNKNOWN, deadline,
coverage, missing documents, and one clear verdict line.
