# 浏览器执行清单（给能开浏览器的 agent）

账号资料：姓名 Wang Jiahao，邮箱 izuowangdaozi@gmail.com，通用密码（走已保存凭据/安全卡，不要明文写进任何文件或仓库）。不用 Google 登录，不付费，不绑卡。遇付费墙/KYC/实名验证立即停下报卡点。

## 1. 注册
1. 打开 https://www.tinyfish.ai/students ，点 Sign up / Start building（或直接 https://agent.tinyfish.ai ）。
2. 选邮箱+密码注册（不要点 GitHub / Google / Microsoft / X）。填 Wang Jiahao / izuowangdaozi@gmail.com / 通用密码。
3. 若要邮箱验证码：读已连接 Gmail 取码填入。
4. 记录：wallet 余额（预期 $8 起步、无 $35；若意外给了 $35 照实报）。截图存证。

## 2. 建 API key 并实跑 app
1. 打开 https://agent.tinyfish.ai/api-keys ，新建 key（名字 opportunity-scout）。
2. Key 只进本机环境变量 TINYFISH_API_KEY，不进仓库、不进聊天明文。
3. 跑：`cd ~/workspace/proactivity/2026-12-19-tinyfish/app && TINYFISH_API_KEY=... python3 opportunity_scout.py --query "fully funded undergraduate scholarship international students 2027" --out live-output.md`
4. 成功标准：live-output.md 有真实结果行、链接可点。失败先看报错：401 = key 问题；402/429 free_allowance_exhausted = 免费额度问题，不要重试轰炸，报卡点。

## 3. 发申诉邮件（补 $35 / 学生身份）
用 submission-drafts.md 里的英文草稿，从 izuowangdaozi@gmail.com 发到 community@tinyfish.ai。发之前按对外发送惯例确认。不等回复，先继续下面步骤。

## 4. 建公开仓库（需拍板公开后执行）
1. GitHub crick137 新建公开仓库 opportunity-scout。
2. 推入 app/、skill/、prompt/ 及 README（用 app/README 口径，见 submission-drafts.md 仓库说明）。确认无 key、无个人信息。
3. 记下仓库 URL。

## 5. 发帖（公开发布，执行前确认）
1. X（@i_rick27971）发 submission-drafts.md 的 X 文案，附仓库链接，tag @Tiny_Fish。
2. LinkedIn 发 LinkedIn 文案，附仓库链接，tag TinyFish。
3. 记下两个帖子 URL。
4. 若后台要求 Discord #showcase：加入 TinyFish Discord（学生页有入口/访问码），在 #showcase 发同一文案，记链接。

## 6. Claim 并提交三件
1. 打开 https://tinybounties.com/ ，用同一邮箱密码登录。
2. 看当月 Bounty Board：分别找最接近的 agentic app / Skill / prompt bounty，逐个 claim。若后台允许自选主题或只有一类，按后台实际字段调整，并把当月 bounty 标题清单回报主智能体。
3. 逐件提交，文案用 submission-drafts.md 对应段落；字段一般包括：build/repo 链接、X 帖链接、LinkedIn 帖链接、说明文字、截图（用 live-output.md 渲染或终端截图）。
4. 提交后记录每件状态（pending/approved/rejected 及理由）。被拒按理由改一版重交，不要原样重交。

## 7. 批准后
1. 查 gift card 发放方式（哪家、面额、能否在中国使用），回报。
2. 3 件全批后确认 Student Builder 升级与 LinkedIn 认证领取方式，按官方指引领完，回报。
3. 全程状态汇总给主智能体：账号、wallet、三件提交状态、帖子与仓库链接、卡点。
