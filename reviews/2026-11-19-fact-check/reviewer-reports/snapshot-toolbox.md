## Findings

The snapshot's own dates are consistent. It lists Opus 5.5 (22 Sep) and Sonnet 5, not Sonnet 5.5 (28 Sep), and says ChatGPT 20× sign-ups are paused (the tiers were reworked on 29 Sep). That places the snapshot at 22–27 Sep 2026, and nearly every "as of September" claim checks out for that week. Most findings below are therefore OUTDATED (changes since then), not WRONG.

- **[HIGH] `course-landscape-snapshot.html` · slide 3 · `today-s-models`**: OUTDATED
  - Claim: "2× the field ARC-AGI-3 — GPT‑6 Astra scores 63% , twice the next-best model" and (notes) "GPT-6 Astra scores twice the next-best model on it"
  - Evidence: This was true for 22–27 Sep (62.7% against Opus 5's 30.2%, about 2.08×). It stopped being true on 29 Sep, when GPT-6.1 Sol scored 52.7%. The ARC Prize leaderboard (https://arcprize.org/leaderboard, ARC-AGI-3 Standard) now reads: "Claude Fable 5.2 … 81.2%", "GPT-6.2 Astra … 70.3%", "Gemini 4 Carbon … 65.1%", "GPT-6 Astra … 62.7%". GPT-6 Astra is now 4th, and the leader is only about 1.15× ahead of second place. OpenAI's own page cites 99.9% for the same model using a "provider adapter" harness, so always name the Standard score.
  - Fix: tile "81% top score": "ARC-AGI-3 — Claude Fable 5.2 leads (GPT‑6.2 Astra 70%), on puzzles built to resist memorising". Notes: "…and Claude Fable 5.2 currently tops it at 81%, ahead of GPT-6.2 Astra."

- **[HIGH] `course-landscape-snapshot.html` · slide 3 · `today-s-models`**: OUTDATED
  - Claim: "Anthropic Claude Fable 5.1 · Opus 5.5 · Sonnet 5 · Haiku 4.5" and "Anthropic adds a frontier tier on top (Claude Fable 5.1)" under the headline "Today's best models" (title slide: "Revised November 2026")
  - Evidence: The models overview (https://platform.claude.com/docs/en/models/overview) lists the latest models as "Claude Fable 5.2 | Claude Opus 5.5 | Claude Sonnet 5.5 | Claude Haiku 5.5". Release dates on anthropic.com/news: Sonnet 5.5 on 28 Sep 2026, Haiku 5.5 on 7 Oct 2026 ("the cheapest, fastest, and most capable small model we've ever released"), and Fable 5.2 with Mythos 5.2 on 9 Nov 2026.
  - Fix: "Claude Fable 5.2 · Opus 5.5 · Sonnet 5.5 · Haiku 5.5", with header "Flagship lineup (November 2026)" and "…a frontier tier on top (Claude Fable 5.2)".

- **[HIGH] `course-landscape-snapshot.html` · slide 3 · `today-s-models`**: OUTDATED
  - Claim: "Google Gemini 3.8 Flash · 3.5 Flash‑Lite (3.5 Pro still unreleased)"
  - Evidence: This was accurate in September: 3.8 Flash was released 2 Sep 2026, and 3.5 Pro had been delayed since June. Since then, Google announced Gemini 4 Argon on 30 Sep, rolling it out to everyone on 13 Oct (blog.google, "Gemini 4 Argon is now available for everyone"). It then released Gemini 4 Carbon on 10 Nov ("Gemini 4 Carbon is now available") and Gemini 4 Hydrogen on 12 Nov. The AI Studio models page (https://aistudio.google.com/docs/models) calls Carbon "Our strongest reasoning model" and does not list 3.5 Pro at all.
  - Fix: "Gemini 4 Carbon · 4 Argon · 4 Hydrogen (3.5 Pro never shipped)".

- **[MEDIUM] `course-landscape-snapshot.html` · slide 3 · `today-s-models`**: OUTDATED
  - Claim: "OpenAI GPT‑6 — Astra · Sol · Luna"
  - Evidence: This was correct in September: Astra launched 3 Sep, Sol and Luna on 22 Sep. OpenAI has since updated the GPT-6 Astra page: "Update on September 29, 2026: … GPT‑6.1 Sol" and "Update on November 17, 2026: … GPT‑6.2 Astra and Sol" (https://openai.com/index/gpt-6-astra/).
  - Fix: "GPT‑6.2 Astra · GPT‑6.2 Sol · GPT‑6 Luna".

- **[MEDIUM] `course-landscape-snapshot.html` · slide 9 · `subscriptions`**: OUTDATED
  - Claim: "Max 5× ~$100 · Max 20× ~$200/mo" (Claude column)
  - Evidence: The Claude Help Center (https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan) says: "The Max 20x plan is now called the Ultra plan… with no price change… Ultra includes 10 times the Pro plan's usage every week and has no five-hour limit, for verified accounts." claude.com/pricing now lists "Max … 5x Pro usage" at $100 and "Ultra … 10x Pro usage every week" at $200. Secondary coverage dates the rename to about 30 Oct to 2 Nov 2026.
  - Fix: "Max ~$100 (5×) · Ultra ~$200/mo (10×/wk)".

- **[MEDIUM] `course-landscape-snapshot.html` · slide 9 · `subscriptions`**: OUTDATED
  - Claim: "Pro 5× ~$100 · Pro 20× ~$200/mo (20× sign-ups paused)" and (notes) "roughly a hundred or two hundred for heavy use"
  - Evidence: This was true for 10–28 Sep (Fortune and CIO reported the $200 pause from 10 Sep). The current page (https://chatgpt.com/pricing/) shows Pro "From $100 / month … Your choice of 3 usage tiers" and "$100 with Pro 100, $200 with Pro 200, or $500 with Pro 500." Reports date the change to 29 Sep 2026, when Pro 200 also reopened, reportedly with a lower allowance.
  - Fix: "Pro 100 · Pro 200 · Pro 500 (~$100–$500/mo)". Notes: "…roughly one to five hundred for heavy use."

- **[MEDIUM] `course-landscape-snapshot.html` · slide 2 · `glossary`**: MISLEADING
  - Claim: "Token A chunk of text ≈ ¾ of a word"
  - Evidence: The models overview (https://platform.claude.com/docs/en/models/overview) says: "1M tokens is roughly 555k words … on the current tokenizer (introduced with Claude Opus 4.7); models before it fit about 750k words in 1M tokens." For every current Claude model a token is therefore about 0.55 words, not ¾. The ¾ rule only holds for older tokenizers. The same slide's "1M tokens" invites listeners to compute 750k words, which overstates it.
  - Fix: "Token A chunk of text, roughly ½–¾ of a word depending on the model ( un·believ·able = 3)."

- **[MEDIUM] `ai-toolbox-ivory.html` · slide 31 (supports slide 24) · `Sources & links (2/2)`**: WRONG-SOURCE
  - Claim: "The Super Bowl campaign & results cnbc.com" (link: cnbc.com/2026/02/04/anthropic-no-ads-…). Slide 24 says "Anthropic's Super Bowl campaign used human performers and a conventional production team… Campaign sources are in the reference list."
  - Evidence: The CNBC article ("Anthropic takes aim at OpenAI's ad push in Super Bowl commercial", 4 Feb 2026) appeared before the game on 8 Feb. It reports no results and says nothing about performers or production. The production claim is supported elsewhere. DesignRush (https://news.designrush.com/anthropic-super-bowl-ad-claude-chatgpt-ads) says "Produced by creative agency Mother" and credits director Jeff Low and Biscuit Filmworks. Muse by Clios (9 Feb 2026, https://musebyclios.com/super-bowl/anthropic-wins-super-clio-for-best-ad-in-the-big-game/) reports the Super Clio win ("Lensed in deadpan style by Jeff Low").
  - Fix: "Super Bowl campaign: launch (CNBC) · credits (DesignRush) · Super Clio (Muse)", linking all three.

- **[MEDIUM] `course-landscape-snapshot.html` · slide 11 · `snap-sources-1`**: WRONG-SOURCE
  - Claim: "Anthropic — Claude Opus 5 (benchmarks) anthropic.com/news · claude-opus-5", given as the source for "96% SWE-bench Verified — Opus 5" (notes: "Point at them if anyone challenges a number")
  - Evidence: The 96% figure is correct. The Opus 5 System Card, §8.2, says "Claude Opus 5 achieved 96.0%" (https://www-cdn.anthropic.com/c5fbac3f0b1280a933ebd26d3cb8bb9f5bdeaf48/Claude%20Opus%205%20System%20Card.pdf). However, the linked news post (24 Jul 2026) does not mention SWE-bench Verified. It reports Frontier-Bench, CursorBench, OSWorld 2.0 and ARC-AGI-3 instead.
  - Fix: "Anthropic — Claude Opus 5 System Card (§8.2) anthropic.com · opus-5-system-card", linking the PDF above.

- **[LOW] `course-landscape-snapshot.html` · slide 3 · `today-s-models`**: INCONSISTENT
  - Claim: "96% SWE-bench Verified — Opus 5", directly under a table that lists Opus 5.5 as the Opus flagship
  - Evidence: The 96.0% belongs to Opus 5 (24 Jul 2026, system card §8.2). The Opus 5.5 announcement (https://www.anthropic.com/news/claude-opus-5-5) publishes no SWE-bench Verified score. Listeners will attribute the figure to the model in the table.
  - Fix: "96% SWE-bench Verified — Opus 5 (July 2026), fixing real bugs in real code projects".

- **[LOW] `course-landscape-snapshot.html` · slide 3 · `today-s-models`**: UNSUPPORTED
  - Claim: "~6 months how long 'what AI can't do' assumptions stay true" (notes: "six-month-old assumptions about what AI can't do are usually wrong")
  - Evidence: It is shown as a stat tile next to two sourced benchmark figures, but neither the slide nor the source slides give a source for it. The release cadence above is real (four Anthropic models, three OpenAI and four Gemini 4 models between Sep and Nov 2026), but no source measures "6 months".
  - Fix: "A few months: how fast 'AI can't do X' claims go stale (author's rule of thumb)".

- **[LOW] `course-landscape-snapshot.html` · slide 9 · `subscriptions`**: OUTDATED
  - Claim: "Free limited usage" (ChatGPT column) and (notes) "What the higher tiers buy is more usage and earlier access to the newest models, not a different product."
  - Evidence: chatgpt.com/pricing now says Free has "Unlimited text chats with GPT-6" (subject to abuse guardrails), with limits on uploads, images and tools. Pro now includes Pro-only features: "Dots: … Pro: Yes", "ChatGPT Space: … Pro: Yes", "Monthly API credits … $100 with Pro 100…". Claude Max and Ultra also include monthly API credits (Claude Help Center, Max plan article). It is unclear when the Free change happened.
  - Fix: Slide: "unlimited basic chat; limited tools". Notes: "…more usage, earlier access to new models, and a few extras like API credits."

- **[LOW] `course-landscape-snapshot.html` · slide 8 · `hyperframes`**: MISLEADING
  - Claim: "Claude Code installs it as a skill" (and the same in the notes)
  - Evidence: The README (https://github.com/heygen-com/hyperframes) gives the Claude Code route as a plugin: "claude plugin marketplace add heygen-com/hyperframes / claude plugin install hyperframes@hyperframes". `npx skills add` is listed "for standalone skills, including OpenCode". The plugin bundles skills, so the gist is right.
  - Fix: "Built for agents: Claude Code installs it as a plugin of skills, then edits video by chat."

- **[LOW] `course-landscape-snapshot.html` · slide 7 · `higgsfield`**: MISLEADING
  - Claim: "Same category: Veo, Kling, Runway."
  - Evidence: Higgsfield runs Veo and Kling itself. Its homepage lists "Google Veo 3.1", "Kling 4.0" and "Url to Video … Powered by Seedance 2.0" (https://higgsfield.ai). Veo and Kling are models inside Higgsfield, not rival platforms. The notes say as much ("many generation models under one roof").
  - Fix: "Runs models like Veo and Kling under one roof. Same category: Runway, Flow."

- **[LOW] `ai-toolbox-ivory.html` · slide 31 · `Sources & links (2/2)`**: INCONSISTENT
  - Claim: "The five stories", followed by seven links (Project Vend, co-scientist, CFA, IMO, Big Sleep, espionage, Super Bowl)
  - Evidence: The heading undercounts the list. The main talk tells two of these stories (slides 23–24), and the rest live in the July 2026 reference deck.
  - Fix: "The stories (talk + reference deck)".

- **[LOW] `ai-toolbox-ivory.html` · slide 31 · `Sources & links (2/2)`**: MISLEADING
  - Claim: "DeepMind — official IMO gold"
  - Evidence: DeepMind (21 Jul 2025) reports "gold-medal standard", "35 out of a possible 42 points", "officially graded and certified by IMO coordinators". No medal was awarded to an AI.
  - Fix: "DeepMind — IMO gold-medal-standard score (officially graded)".

- **[LOW] `ai-toolbox-ivory.html` · slide 31 · `Sources & links (2/2)`**: WRONG-SOURCE
  - Claim: "Anthropic — Project Vend (phases 1 & 2)", linking only to /research/project-vend-2
  - Evidence: That page (18 Dec 2025) covers phase 2 and summarises phase 1 briefly. Phase 1 has its own write-up at /research/project-vend-1, which the link-check script should confirm.
  - Fix: Label it "Project Vend (phase 2, with recap)" or add the phase 1 link.

- **[LOW] `ai-toolbox-ivory.html` · slide 11 · `Give a file agent an outcome`**: OUTDATED
  - Claim: "Example product: Claude Cowork."
  - Evidence: The product page (https://claude.com/product/cowork) says Cowork "is now being folded into Claude itself, so you can ask for file-based work in a normal chat", and local folder access still needs the desktop app. The example remains valid, but the product boundary has changed.
  - Fix: "Example: Claude (Cowork, via the desktop app). Inspect the input list, changed files and open questions."

## Unverified
- **Claude Max 20× → Ultra effective date**: The Help Center article gives no date. Secondary reports say 30 Oct to 2 Nov 2026. Either way it falls after the September snapshot.
- **ChatGPT Pro 200 reopened at a lower allowance ("10×")**: help.openai.com returned 403. Only secondary reports were available (mixed-news, dsebastien.net, aicatchup).
- **When ChatGPT Free became "unlimited text chats"**: I only have the current pricing page, so I cannot tell whether this held in September.
- **Gemini 4 Neon**: It is listed on the AI Studio models page, but reports call it "being prepared for release" (18 Nov). I left it out of the proposed fix.
- **"OpenAI — apps in ChatGPT" label (toolbox slide 30)**: Secondary reports of an OpenAI Help Center article say the app directory moved to a "Plugin directory" on 9 Jul 2026, with apps still existing inside plugins. The primary page returned 403. The link still points to the 2025 launch post, so the label may be slightly dated.
- **"OpenAI — ChatGPT for Excel"**: The page returned 403, so I could not check its content. The pricing page does list "Excel, Word, PowerPoint, and Google Sheets extensions".
- **The livescience co-scientist story**: The article body did not load. Secondary coverage agrees on the facts: Imperial's José Penadés team; the AI reproduced their unpublished hypothesis within 48 hours; the "10 years" includes years of experimental proof. The deck only uses a neutral label ("the superbug result"), so nothing is flagged.
- **Cursor, GitHub Copilot and Aider descriptions (snapshot slide 5)**: Not checked, and not likely to be wrong.
- **Codex surfaces ("terminal, with a cloud option")**: openai.com/codex did not show models or surfaces in the scrape. The GPT-6 Astra page confirms that Codex runs the GPT-6 family.
- **Tooling**: Firecrawl credits ran out partway through. Later checks used WebFetch and WebSearch only.

## Verified
- **Snapshot dating** (S1, S3, S9): The listed items pin the snapshot to 22–27 Sep 2026 and are consistent with each other. Sources: anthropic.com/news, openai.com, arcprize.org, chatgpt.com/pricing.
- **S2 "1M tokens on today's top models"**: Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 all have 1M (platform.claude.com models overview). Gemini 4 Argon has "1 million token limit" (blog.google).
- **S3 Anthropic row in September**:
  - Fable 5.1 released 1 Sep 2026 (ARC Prize entry; Anthropic product page per search).
  - Opus 5.5 released 22 Sep 2026 (anthropic.com/news/claude-opus-5-5).
  - Sonnet 5.5 not until 28 Sep, Haiku 5.5 not until 7 Oct.
- **S3 OpenAI row in September**: GPT-6 Astra 3 Sep, Sol and Luna 22 Sep (openai.com/index/gpt-6-astra, introducing-gpt-6-sol-and-luna).
- **S3 Google row in September**:
  - 3.8 Flash published 2 Sep 2026 (blog.google).
  - 3.5 Flash-Lite is Stable (AI Studio models page).
  - 3.5 Pro was delayed past June and never listed (Android Authority, eWeek, AI Studio).
- **S3 "96% SWE-bench Verified — Opus 5"**: Opus 5 System Card §8.2, "Claude Opus 5 achieved 96.0%".
- **S3 ARC-AGI-3 at snapshot**: GPT-6 Astra 62.7% against Opus 5 30.2%, about 2.08× (arcprize.org/leaderboard).
- **S5 Claude Code surfaces**: terminal, IDE, desktop and web (code.claude.com/docs/en/overview).
- **S5 Devin Desktop**: "Devin Desktop is the new name for Windsurf", effective 2 Jun 2026 (docs.devin.ai FAQ).
- **S6 Lovable**: plain language to full-stack apps; "hosting and authentication"; "Your code and data stay yours" (lovable.dev).
- **S7 Higgsfield**: "Cinema Studio … AI Director … per-shot camera"; character control; "Url to Video: One URL. Professional Ads." (higgsfield.ai).
- **S8 HyperFrames**: Apache 2.0; "Define a video as HTML" with timing data attributes; "same input, same frames, same output"; MP4 (GitHub README).
- **S9 prices in September**:
  - Claude Pro $20 monthly ($17 annual); Max $100 (claude.com/pricing).
  - ChatGPT Go $8, Plus $20 (chatgpt.com/pricing).
  - Pro $200 sign-ups paused from 10 Sep 2026 (Fortune, CIO).
- **S11 Opus 4.5 post**: covers "effort parameter" and "76% fewer output tokens" (anthropic.com/news/claude-opus-4-5).
- **S12 Chroma Context Rot**: "we evaluate 18 LLMs" (trychroma.com).
- **S12 Agent Skills donation**: Agent Skills was donated to the Agentic AI Foundation on 22 Oct 2026. The spec still lives at agentskills.io (anthropic.com/news). The listed links remain relevant.
- **Toolbox S11 Cowork**: works only in the folders you choose; deletion needs approval (claude.com/product/cowork).
- **Toolbox S12 Claude Design**: 17 Apr 2026; exports to Canva, PDF and PPTX; builds a design system from team files; research preview (anthropic.com/news/claude-design-anthropic-labs).
- **Toolbox S13/S30 Gemini Notebook**: "We're renaming NotebookLM to Gemini Notebook" (blog.google, 16 Jul 2026).
- **Toolbox S17 Veo/Flow**: Flow is Google's Veo-based filmmaking tool (blog.google).
- **Toolbox S23 Project Vend**: Claudius ran an office shop; early losses and manipulation; phase 2 added a CRM, inventory cost data, web research, a CEO agent and enforced procedures; "bureaucracy matters" (anthropic.com/research/project-vend-2).
- **Toolbox S24 production claim**: agency Mother; director Jeff Low via Biscuit Filmworks (DesignRush). Super Clio win (Muse by Clios).
- **Toolbox S28 MCP**: "Think of MCP like a USB-C port for AI applications" (modelcontextprotocol.io).
- **Toolbox S30 ChatGPT pricing docs**: exist and list Free, Go $8, Plus $20, Pro from $100 (learn.chatgpt.com/docs/pricing).
- **Toolbox S31 CFA**: "mock CFA Level III exams", NYU Stern and GoodFin, 23 LLMs (CNBC, 24 Sep 2025).
- **Toolbox S31 Big Sleep**: SQLite CVE-2025-6965; "first time an AI agent has been used to directly foil efforts to exploit a vulnerability in the wild" (blog.google, 15 Jul 2025).
- **Toolbox S31 espionage**: "Disrupting the first reported AI-orchestrated cyber espionage campaign", 13 Nov 2025; about 30 targets; 80–90% AI-run (anthropic.com).
- **Cross-deck checks**:
  - Lovable, v0 and Replit; Veo, Runway and Higgsfield; HyperFrames: the examples match between the snapshot and the toolbox.
  - The toolbox notes' "July 2026 reference snapshot" matches ai-toolbox-reference ("original July 2026 deck").
  - No contradictions between the two decks found.
