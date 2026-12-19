# TinyAgent Prompt: Official-Page Opportunity Checker

A reusable TinyAgent goal prompt. Give TinyAgent an opportunity program's
official URL and this goal; it returns structured JSON a student can act on.

## Goal prompt (paste into TinyAgent)

```
You are checking one opportunity program for a student. Start at the given
official URL. Explore only pages on the same official domain (program page,
eligibility, FAQ, how-to-apply, deadlines). Do not sign in, do not submit
any form, do not download files.

Find and return:
1. program_name and organizer
2. eligibility: degree level accepted (explicitly note if junior college /
   vocational / associate degree students may apply), age limits,
   nationality restrictions, language certificate required (which test and
   minimum score), transcript or passport required at application time
3. deadline: exact date, time and timezone as written on the page
4. coverage: tuition, stipend amount and period, travel, housing, insurance
5. required_documents: the full list as written
6. application_method: portal link or email, and any application fee
7. source_urls: every official page you used

Rules: copy dates, amounts and scores exactly as written. If the official
pages do not state something, return null for it — never infer, never use
third-party listing sites. If a page is blocked or requires login, set
status to "blocked" and explain in reason.
```

## Output schema (TinyAgent `output_schema`)

```json
{
  "type": "object",
  "properties": {
    "status": {"type": "string", "enum": ["success", "blocked", "incomplete"]},
    "reason": {"type": "string", "nullable": true},
    "program_name": {"type": "string", "nullable": true},
    "organizer": {"type": "string", "nullable": true},
    "junior_college_eligible": {"type": "string", "enum": ["yes", "no", "not_stated"]},
    "language_requirement": {"type": "string", "nullable": true},
    "deadline": {"type": "string", "nullable": true},
    "coverage": {"type": "string", "nullable": true},
    "required_documents": {"type": "array", "items": {"type": "string"}},
    "application_fee": {"type": "string", "nullable": true},
    "source_urls": {"type": "array", "items": {"type": "string"}}
  },
  "required": ["status", "reason"]
}
```

Only `status` and `reason` are required, because a TinyAgent run can end
COMPLETED even when it hit a login wall — branch on `status`, not on the
run status. `junior_college_eligible` is a three-way enum so "the page
doesn't say" is never silently read as "yes".

## Why this prompt
Students lose real opportunities to two failure modes: aggregator posts
that inflate coverage, and eligibility fine print (degree level, language
score, transcript) discovered after weeks of essay writing. This prompt
forces the official page to answer those questions first, in a shape that
can be diffed week to week when deadlines move.
