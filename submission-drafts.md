# 提交文案草稿（英文，可直接粘贴；占位符提交时替换）

占位符：<REPO_URL> 仓库链接，<X_POST_URL> / <LINKEDIN_POST_URL> 帖子链接。

## 1. Agentic app 提交（Opportunity Scout，$50 档）

Title: Opportunity Scout — scholarship pages, verified at the source

Description:
Students lose scholarships to aggregator posts that exaggerate coverage and
hide eligibility fine print. Opportunity Scout fixes the order: verify first,
write essays later.

Built only on TinyFish primitives:
- TinySearch finds candidate scholarship / hackathon / internship pages.
- TinyFetch reads each page as clean markdown (errors[] checked per URL).
- Local rules extract deadline mentions and eligibility signals, then score
  every opportunity for a junior-college student profile — fully funded,
  no-IELTS and vocational-friendly signals score up; PhD-only and
  citizens-only signals score down.
- Output is a ranked Markdown report where every claim links back to the
  page TinyFetch actually read.

Zero third-party dependencies (Python stdlib only). Search and Fetch are
free, so a student can run it daily at zero cost. Includes an offline
--demo mode and tests.

Repo: <REPO_URL>
X post: <X_POST_URL>
LinkedIn post: <LINKEDIN_POST_URL>

## 2. Agent Skill 提交（opportunity-verifier，$20 档）

Title: opportunity-verifier — never trust the listing, read the official page

Description:
An Agent Skill that teaches any coding/research agent to verify an
opportunity before recommending it: find the organizer's official page with
TinySearch, read it with TinyFetch, extract eligibility / deadline /
coverage / documents / application method, judge each requirement against
the student's real profile as PASS / FAIL / UNKNOWN, and report blockers
first. UNKNOWN is never guessed into a PASS, and a fee-to-apply is flagged
as a red flag. Includes the X-API-Key auth rule and when to escalate from
Fetch to TinyAgent.

Repo: <REPO_URL> (skill/SKILL.md)
X post: <X_POST_URL>
LinkedIn post: <LINKEDIN_POST_URL>

## 3. Prompt 提交（Official-Page Opportunity Checker，$10 档）

Title: TinyAgent prompt that makes the official page answer eligibility first

Description:
A reusable TinyAgent goal prompt plus output_schema. Point it at a program's
official URL and it returns structured JSON: program, organizer, whether
junior-college students may apply (yes / no / not_stated — so silence is
never read as approval), language requirement, exact deadline, coverage,
required documents, application fee, and every source URL used. Only status
and reason are required fields, because a run can end COMPLETED behind a
login wall; consumers branch on status.

Repo: <REPO_URL> (prompt/prompt.md)
X post: <X_POST_URL>
LinkedIn post: <LINKEDIN_POST_URL>

## X 帖文案
I built Opportunity Scout with @Tiny_Fish: TinySearch finds scholarship
pages, TinyFetch reads the official page, and it scores eligibility +
deadlines for students like me — every claim linked to its source.
Verify first, write essays later. <REPO_URL>

## LinkedIn 帖文案
I'm a junior-college student in China building agents for the live web.

This week I shipped Opportunity Scout on TinyFish: TinySearch discovers
scholarship and hackathon pages, TinyFetch reads the official source, and
local scoring rules rank each opportunity by eligibility signals and
deadline mentions for a student profile like mine. No aggregator hype —
every line in the report links to the page it came from.

Also included: an opportunity-verifier Agent Skill and a TinyAgent prompt
that forces official pages to answer "can a junior-college student apply?"
before anything else.

Code: <REPO_URL>
Built with TinyFish for the TinyFish Student Program bounty board.

## Discord #showcase 文案
Hi everyone — Wang Jiahao, student builder from China. Shipped Opportunity
Scout (TinySearch + TinyFetch scholarship verifier) plus a Skill and a
TinyAgent prompt for checking eligibility on official pages: <REPO_URL>
Feedback welcome, especially on scoring signals I should add.

## 申诉邮件（发 community@tinyfish.ai）
Subject: Student Program — enrolled student in China, no academic email domain covered

Hi TinyFish team,

I'm Wang Jiahao, a currently enrolled junior-college student (virtual
reality technology) in Taiyuan, China. I signed up for the Student Program
with izuowangdaozi@gmail.com because my college does not issue student
email addresses, and .edu.cn is not in the eligible academic domain list,
so the $35 wallet credit was not applied.

Could you manually add the student wallet credit, or confirm that my
account counts as a student account for the Bounty Board and the Student
Builder certification? I'm already building on TinySearch and TinyFetch
and plan to submit bounty builds this month.

Thank you,
Wang Jiahao

## 仓库 README 首段（建仓时用）
# Opportunity Scout
Scholarship pages, verified at the source. TinySearch finds them,
TinyFetch reads the official page, local rules score eligibility and
deadlines for a student profile. Built by Wang Jiahao with TinyFish.
Run: `export TINYFISH_API_KEY=... && python3 app/opportunity_scout.py`
Offline demo: `python3 app/opportunity_scout.py --demo`
