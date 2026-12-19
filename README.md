# TinyFish for Students — 资格核查与备稿（2026-12-19）

## 官方链接
- 学生计划页：https://www.tinyfish.ai/students
- 官方说明博客：https://www.tinyfish.ai/blog/tinyfish-student-program
- Bounty 板 / 提交后台：https://tinybounties.com/ （登录后才看得到具体 bounty）
- 注册 / API key：https://agent.tinyfish.ai/api-keys （注册入口 agent.tinyfish.ai）
- Ambassador 计划（兜底路线）：https://www.tinyfish.ai/ambassadors
- API 文档索引：https://www.tinyfish.ai/llms.txt
- 官方联系邮箱：community@tinyfish.ai

## 资格结论（对王嘉豪）
- **能参加。** 官方原话：任意学校、任意国家、任意专业，唯一要求是 currently enrolled（在读）。大专在读符合，没有学位层级、年龄、国籍、语言证门槛，也没有申请表和截止日——注册即加入。
- **$35 wallet 拿不到（除非申诉）。** $35 只自动发给合格学术邮箱。合格后缀清单：.edu、.ac.in、.edu.in、.edu.au、.ac.uk、.edu.sg、.ac.id、.edu.my、.ac.th、.edu.vn、.edu.ph，外加一批指定大学域名。**.edu.cn 不在清单里**，他也没有学生邮箱。用 Gmail 注册大概率没有 $35，但官方明说 "Anyone enrolled can join, build and earn"，$35 只是学术邮箱的自动加成，不是参加门槛。
- **补救动作**：注册后给 community@tinyfish.ai 发一封邮件说明中国大专在读、无学生邮箱、.edu.cn 未覆盖，问能否手动补 $35 或开通学生身份。草稿在 submission-drafts.md。官方 FAQ 就是这么指引的。
- **兜底路线**：Ambassador 计划任何人可加入、无需申请、和学生计划**共用同一块 Bounty Board**、同样的 $50/$20/$10 gift card。万一学生通道因邮箱被卡，同一账号走 Ambassador 照样能 claim 和提交，只是 LinkedIn 认证口径不同（Ambassador 是 verified badge，Student Builder 是 certification）。
- 普通新账号另有 $8 起步 wallet（第三方与官方 pricing 口径），Search/Fetch 免费，所以没 $35 也能跑完三件作品，不用付费、不用绑卡。

## 任务类型与奖励（官方口径）
| 类型 | Gift card | 积分 |
|---|---|---|
| Agentic app | $50 | 50 |
| Agent Skill | $20 | 20 |
| Prompt | $10 | 10 |

- 每月上新 bounty；**达到标准即批准，没有唯一赢家，多人可解同一 bounty**。
- 全部非现金：gift card + 积分 + 以本人名字发布（Build Library / Build Logs）。Gift card 具体发到哪家、能否在中国使用，官方页未写——批准后在后台确认，这是唯一未核实的钱路问题。
- **3 件批准 = 自动升 Student Builder + 官方 LinkedIn 认证** + 更多 credits。
- 提交要求：tinybounties.com 后台提交；官方 FAQ 要求 build 出来后**在 X 和 LinkedIn 发帖并提交链接**（两处都要，tag TinyFish）；另一篇官方文还要求分享到 Discord #showcase。提交时以后台表单字段为准。

## 能做的任务（已备稿，正好凑 3 件升认证）
具体当月 bounty 标题在登录墙后，未注册看不到。备稿按三种类型各一件，注册后对号 claim 最接近的 bounty；若当月 bounty 主题对不上，作品可直接复用、只改提交文案的角度。

1. **Agentic app（$50）**：`app/opportunity_scout.py` —— Opportunity Scout。用 TinySearch 找奖学金/黑客松页、TinyFetch 读官方页、本地规则抽截止日与资格信号、按大专生画像打分出带来源链接的报告。零第三方依赖，`--demo` 离线可跑，4 个测试全过，样例输出 `app/sample-output.md`。
2. **Agent Skill（$20）**：`skill/SKILL.md` —— opportunity-verifier。教 agent 先找官方页、用 TinyFetch 核五要素、按画像判 PASS/FAIL/UNKNOWN、卡点先行汇报。
3. **Prompt（$10）**：`prompt/prompt.md` —— TinyAgent 官方页核查 prompt + output_schema（含 junior_college_eligible 三值枚举，防把"没写"读成"能申"）。

三件全批 = $80 gift card + 80 分 + LinkedIn 认证。想多赚可再做 app 型（每件 $50），但先把这三件交掉锁认证。

## 卡点
1. **注册与提交必须走浏览器**（本子智能体无浏览器）：步骤清单见 browser-steps.md。注册用 Wang Jiahao / izuowangdaozi@gmail.com / 通用密码，邮箱+密码注册，**不用 Google/GitHub/Microsoft/X 登录**（官方博客明确要求邮箱密码），不付费不绑卡。
2. **API key**：注册后在 agent.tinyfish.ai/api-keys 建 key，填进环境变量 TINYFISH_API_KEY 跑一次 app 真实模式，截图/输出作提交证据。Key 不要写进任何公开仓库。
3. **X + LinkedIn 发帖**：提交需要两个帖子链接。X 用 @i_rick27971；LinkedIn 用已有工具号。文案草稿在 submission-drafts.md。发帖是公开发布，执行前按惯例确认。
4. **代码托管**：提交大概率要 repo 链接。建议新建公开仓库 crick137/opportunity-scout 放 app+skill+prompt（不含任何个人信息与 key）。是否公开由主智能体/王嘉豪拍板。
5. **Gift card 兑付**：发哪家、能否在中国用，官方未写。批准后看后台；若只能美国商家，价值打折但认证和发布名分照拿。
6. 无付费、KYC、本人出镜要求（官方页未见）。若注册/提交途中出现付费墙或实名验证，停下报卡点。
