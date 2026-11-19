## Findings

- **[HIGH] `ai-toolbox-reference-ivory.html` · slide 13 · Perplexity — search that shows its sources** — WRONG (July) / OUTDATED
  - Claim: "Pro ~$20/mo: unlimited pro search + 20 deep-research runs a day." Notes: "Pro at twenty dollars adds twenty deep-research runs a day."
  - Evidence: Perplexity's own plan table (perplexity.ai/enterprise/pricing, Wayback 29 Jun 2026) lists Pro at "Pro queries: Up to 200 per week" and "Deep Research queries: Up to 20 per month". On the same page Enterprise Pro is "$34 / month per seat when billed annually", so "~$40/seat" works as the monthly price. Third-party trackers in Oct–Nov 2026 say the limits are now unpublished weekly or monthly ranges. I couldn't get a current official figure (unverified for November).
  - Fix: "Pro ~$20/mo: up to ~200 Pro searches a week + ~20 deep-research runs a month. Enterprise ~$40/seat." Notes: "…Pro at twenty dollars adds about twenty deep-research reports a month."

- **[MEDIUM] slide 4 · The Claude family** — WRONG (July) / OUTDATED
  - Claim: "everything here is included from Pro at ~$20/mo (free tier = chat only)."
  - Evidence: The July 2026 claude.com/pricing (Wayback 15 Jul 2026) lists for Free: "Ability to search the web", "Create files and execute code", "Memory across conversations", "Connect Slack and Google Workspace services", "Integrate any context or tool through connectors with remote MCP". The current claude.com/pricing goes further: Free includes "Connect your apps and tools" and "Claude Design, Slides, Docs", with Claude Design marked "Yes" on Free. Pro still includes Claude Code, Cowork, Chrome and Microsoft 365.
  - Fix: "One subscription, not six products: all of this is in Pro at ~$20/mo (free tier = chat, search, connectors, Design)."

- **[MEDIUM] slide 3 · The brains: today's models** — OUTDATED (accurate for late July 2026)
  - Claim: "Claude Fable 5 · Opus 5 · Sonnet 5 · Haiku 4.5" / "GPT‑5.6 — Sol · Terra · Luna" / "Gemini 3.6 Flash · 3.5 Flash‑Lite (3.5 Pro still unreleased)"
  - Evidence:
    - Claude: the current claude.com/pricing "Latest models" are Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5. In July (Wayback 26 Jul 2026) they were Fable 5, Opus 5, Sonnet 5 and Haiku 4.5. Opus 5 shipped on 24 Jul 2026 (Axios).
    - OpenAI: GPT‑5.6 launched 9 Jul 2026. Since then GPT‑6 Astra (3 Sep), GPT‑6 Sol and Luna (22 Sep), GPT‑6.1 Terra (26 Oct) and GPT‑6.2 Astra and Sol (17 Nov) have shipped. Sources: help.openai.com Model Release Notes; openai.com/index/introducing-gpt-6-sol-and-luna ("Update on November 17, 2026: … GPT‑6.2 Astra and Sol").
    - Google: the AI Studio models page lists "Gemini 4 Carbon / Neon / Hydrogen / Argon" and Gemini 3.8 Flash, with no 3.5 Pro. gemini.google/subscriptions headlines "get access to Gemini 4 Neon".
  - Fix (table cells): "Fable 5.2 · Opus 5.5 · Sonnet 5.5 · Haiku 5.5" / "GPT‑6.2 Astra · Sol · GPT‑6.1 Terra · GPT‑6 Luna" / "Gemini 4 Argon · Carbon · Neon · Hydrogen". Also change the header to "(Nov 2026)", or keep "July 2026" and add "since replaced".

- **[MEDIUM] slide 19 · Or use what's already in the building** — MISLEADING (July and now)
  - Claim: "Agent mode in Word, Excel & PowerPoint … Fun fact: the Office agents run on Anthropic's models." Notes: "Microsoft's Office agents run on Anthropic's models under the hood."
  - Evidence:
    - On 9 Jul 2026 Microsoft made GPT‑5.6 "the preferred model for Microsoft 365 Copilot". The same post says "GPT-5.6 helps Copilot raise the quality of everyday work in Word, Excel, and PowerPoint" (techcommunity.microsoft.com, "Available today: OpenAI's GPT-5.6 in Microsoft 365 Copilot").
    - Only the separate file-creating "Word, Excel, and PowerPoint Agents" in the Copilot app "exclusively use Anthropic's AI models" (learn.microsoft.com/…/wordexcelppt-agents, updated 4 Nov 2026).
    - Microsoft also retired the "Agent Mode" label: "During preview, we described these capabilities as 'Agent Mode'… it's core to how this next wave of Copilot works" (microsoft.com blog, 9 Mar 2026).
  - Fix: "Agentic editing in Word, Excel & PowerPoint — works on the document itself. ~$21–30/user/mo on top of M365. Fun fact: you can pick OpenAI or Anthropic models; Copilot's file-creation agents use Claude only." Notes: "…and the fun fact: Copilot's Word, Excel and PowerPoint file-creation agents run only on Anthropic's models, and in-app editing lets you choose OpenAI or Anthropic."

- **[MEDIUM] slide 11 · Decks from a prompt** — MISLEADING
  - Claim: "Beautiful.ai — … but $40/user/mo, no free tier." Notes: "enterprise-priced with no free tier"
  - Evidence: beautiful.ai/pricing (Wayback 11 Jul 2026) lists "Pro $12 /mo Billed annually" and "Teams $50 / $40 /MO/User". There is a "14-day free trial" and a free plan for students. $40 is the Team seat price, not the entry price.
  - Fix: "'Smart slides' that keep layouts tidy — but no free tier: ~$12/mo solo, $40/user for teams. Hard to justify vs the other two."

- **[MEDIUM] slide 12 · The category the chatbots ate** — WRONG (July)
  - Claim: "Copy.ai — … Agents from ~$249/mo."
  - Evidence: copy.ai/prices (Wayback 14 Jul 2026) shows "Chat $29/mo" ($24/mo billed annually), then "Growth … 20K Workflow Credits/Mo $1,000/mo", Expansion $2,000 and Scale $3,000. There is no $249 Agents tier.
  - Fix: "Left the category — pivoted to sales automation. Chat $29/mo; workflow plans from ~$1,000/mo. The pivot tells the story."

- **[MEDIUM] slide 20 · The universal adapter for everything else** — WRONG (July) / OUTDATED
  - Claim: "Both need their own (cheap) plan + a paid AI plan." / "~30,000 actions across 8,000+ apps"
  - Evidence:
    - The July 2026 claude.com/pricing lists, for Free: "Integrate any context or tool through connectors with remote MCP". Claude's free tier can use an MCP connector.
    - zapier.com/mcp (Wayback 10 Jul 2026): "30,000+ actions across 9,000+ apps" and "MCP is available on all Zapier plans". It now says "9,000+ apps and 66,000+ triggers and actions".
    - Make's docs: "scenario run tools are available to all plans".
  - Fix: "No official connector for your tool? Zapier MCP: one connection exposes 60,000+ actions across 9,000+ apps to Claude or ChatGPT." and "Make offers the same on its visual canvas. Both run on their free plans; heavy use needs paid tiers."

- **[MEDIUM] slide 7 · The ladder is the same everywhere** — OUTDATED
  - Claim: "Power: Max ~$100 / $200 | Pro ~$100 / $200 | Ultra ~$100 / $200"
  - Evidence:
    - Claude: current claude.com/pricing shows "Max $100 per month" and a separately named "Ultra $200 per month" ("Max 20x is now Ultra", announced around 30 Oct 2026).
    - ChatGPT: learn.chatgpt.com/docs/pricing says Pro is "From $100/month … Plans at $100, $200, or $500 USD per month".
    - Google AI Ultra ($99.99 / $199.99) is unchanged.
  - Fix: "Power | Max ~$100 · Ultra ~$200 | Pro ~$100 / $200 / $500 | Ultra ~$100 / $200"

- **[LOW] slide 6 · The ChatGPT family** — OUTDATED
  - Claim: "Free · Go ~$8 · Plus ~$20 · Pro $100–200/mo."
  - Evidence: learn.chatgpt.com/docs/pricing: "Pro … Plans at $100, $200, or $500 USD per month" (Go $8, Plus $20 unchanged).
  - Fix: "The chat assistant — Free · Go ~$8 · Plus ~$20 · Pro $100–500/mo."

- **[LOW] slide 9 · A presenter who never books a studio** (and slide 14 avatar row) — OUTDATED; minor misquote
  - Claim: "Script → presenter in 160+ languages. … Free 10 min/mo · Starter $29 · Creator $89/mo." Slide 14: "Avatar presenter … free → $29/mo"
  - Evidence: In July (Wayback 11 Jul 2026) Synthesia showed Starter $29, Creator $89 and "160+ languages & voices". The live synthesia.io/pricing now shows "Basic $0" (10 min/month), "Starter $19/mo", "Pro $89/mo" (Creator was renamed Pro) and "140+ languages & voices". The 160+ figure always counted languages and voices together. HeyGen ($29, 3 free videos) checks out.
  - Fix: "Script → presenter in 140+ languages & voices. … Free 10 min/mo · Starter $19 · Pro $89/mo." Slide 14: "free → $19/mo"

- **[LOW] slide 16 · Gold medals, in minutes** — MISLEADING
  - Claim: Headline "Gold medals, in minutes"; "Official IMO gold medal, certified by the organisers". Notes: "Google's model won an official gold medal".
  - Evidence: DeepMind says Gemini worked "within the 4.5-hour competition time limit" and "officially achieves gold-medal standard". Results were "graded and certified by IMO coordinators". The IMO president's quote: "35 out of a possible 42 points — a gold medal score". No medal was awarded, and the IMO part was not done in minutes. The CFA mock "in a matter of minutes" is correct (CNBC).
  - Fix: Headline "Gold-medal scores, at machine speed". Tile: "Officially certified gold-medal score — 5 of 6 problems, 4.5-hour limit." Notes: "…Google's model achieved an officially certified gold-medal score…"

- **[LOW] slide 19 · Or use what's already in the building** — MISLEADING
  - Claim: "=AI("prompt", A2) in Sheets — an AI prompt as a formula, filled down 1,000 rows."
  - Evidence: Google's AI-function help (support.google.com/docs/answer/15877199): "only the first 350 selected cells with AI functions will be generated". There are also "short term and long term generation limits", with a 24-hour wait after the long-term limit.
  - Fix: "=AI("prompt", A2) in Sheets — an AI prompt as a formula, filled down a column (generates ~350 cells per run)."

- **[LOW] slide 10 · Soundtracks & the sleeper hit** — MISLEADING
  - Claim: "Udio — Settled with the labels"
  - Evidence: UMG settled in Oct 2025 and Warner in Nov 2025. Sony "is the lone major record label currently in litigation against Udio" (Digital Music News, 18 Dec 2025). I found no Sony settlement since. Downloads are still disabled and the licensed relaunch is still "later in 2026", so the rest of the tile holds.
  - Fix: "Settled with UMG & Warner (Sony still suing); rebuilding as a licensed 'walled garden' — downloads disabled."

- **[LOW] slide 12 · The category the chatbots ate** — WRONG (July)
  - Claim: "Jasper … ~$39–69/mo."
  - Evidence: jasper.ai/pricing (Wayback 14 Jul 2026) shows only Pro at $59 (annual) / $69 (monthly), plus Business. There is no $39 tier.
  - Fix: "…Survives on brand-voice consistency across big teams. ~$59–69/seat/mo."

- **[LOW] slide 18 · The ChatGPT side of the plug** — OUTDATED terminology (already in July)
  - Claim: Tiles "Connectors" and "Apps in ChatGPT" presented as two separate things.
  - Evidence: OpenAI renamed connectors to apps on 17 Dec 2025. The help article (Wayback Aug–Sep 2026) reads: "Apps connect ChatGPT to services you already use, such as Google Drive or Slack". Apps now ship inside "plugins".
  - Fix: Tile 1 headline "Apps (ex-connectors)". Tile 3 headline "Interactive apps".

- **[LOW] slides 4, 5, 6, 11, 17 · cross-references** — INCONSISTENT (this deck is a standalone reference)
  - Claim:
    - Slide 4: "Claude Cowork … Next slide." and "Claude Design … Two slides on."
    - Slide 5 notes: "…what they get in Cowork, next slide."
    - Slide 6: "Sora video app? Gone — story in a moment." Notes: "the churn slide in a moment tells that story"
    - Slide 11: "Claude Design (see the reference material)"
    - Slide 17 notes: "the same loop from slide six"
  - Evidence: In this deck, slide 5 is Claude Code & Codex and slide 6 is the ChatGPT family. There is no Cowork, Claude Design, Sora or churn slide, and slide 11 itself sits in the reference material.
  - Fix: Slide 4: "Next slide." → "See the main talk." and "Two slides on." → "See the main talk." Slide 6: "Gone — shut down in 2026." Slide 17 notes: "the same agent loop from the main talk".

- **[LOW] slide 22 · Sources & links (2/2)** — INCONSISTENT
  - Claim: Heading "The five stories" above seven links, including Project Vend and "The Super Bowl campaign & results".
  - Evidence: This deck has three stories (slides 15–17). Project Vend and the Super Bowl campaign are not discussed here.
  - Fix: "The stories (incl. main-talk sources)"

- **[LOW] slide 21 · Sources & links (1/2)** — WRONG-SOURCE
  - Claim: "ChatGPT — pricing docs learn.chatgpt.com/docs/pricing"
  - Evidence: That page opens with "ChatGPT Work and Codex share pricing, credits, and usage limits". It is Work/Codex usage pricing. The plan catalogue (Free/Go/Plus/Pro/Business) is chatgpt.com/pricing.
  - Fix: "ChatGPT — plans & pricing chatgpt.com/pricing"

- **[LOW] slide 7 · The ladder is the same everywhere** — INCONSISTENT
  - Claim: Slide: "Team ~$20–25/seat … Workspace ~$14–22/user". Notes: "per-seat team plans in the twenty-to-thirty range".
  - Evidence: The slide's own figures span $14–25. Claude Team is $20/$25 and ChatGPT Business is $20/$25 (claude.com/pricing; learn.chatgpt.com/docs/pricing).
  - Fix (notes): "per-seat team plans in the fifteen-to-twenty-five range"

- **[LOW] slide 8 · Deep research** — MISLEADING
  - Claim: "Shipped by all three labs (and Perplexity) under roughly this name; included from the ~$20 tiers."
  - Evidence: Free tiers get a taste. The July ChatGPT pricing page lists "Limited deep research" on Free, and the Perplexity plan table shows 1 Research a month on Free (third-party). Claude Research is Pro and up (claude.com/pricing).
  - Fix: "…under roughly this name; a taste on free tiers, real use from the ~$20 tiers."

- **[LOW] slide 17 · The same skill, both directions** — MISLEADING (notes)
  - Claim: "Google's Big Sleep agent autonomously found a flaw in SQLite" (notes)
  - Evidence: Google says "based on intel from Google Threat Intelligence, the Big Sleep agent discovered an SQLite vulnerability… Through the combination of threat intelligence and Big Sleep…" (blog.google, 15 Jul 2025).
  - Fix (notes): "Google's Big Sleep agent, tipped off by threat intelligence, found a flaw in SQLite…"

- **[LOW] slide 4 · The Claude family** — OUTDATED
  - Claim: "Claude Cowork The agent for everyone else — point it at a folder of files."
  - Evidence: claude.com/product/cowork now says "Claude Cowork is now part of Claude" and runs on "web, desktop, and mobile", with a built-in browser and scheduled tasks.
  - Fix: "Claude Cowork The agent for everyone else — hand it files & tools; runs on desktop, web, phone."

## Unverified

- **Slide 5 "over 80% of its own production code is now written by Claude"**: Several secondary outlets (aiweekly.co, thenextweb, the-decoder) cite an Anthropic Institute report, "When AI builds itself" (4 Jun 2026): >80% of code merged into Anthropic's production codebase in May 2026. I couldn't reach the primary report. The claim is consistent, but the slide should cite it.
- **Slide 12 "Jasper revenue roughly halved"**: Only secondary aggregators support it ($120M in 2023 to ~$35–55M in 2024). The Information's pieces are paywalled. Searched "Jasper revenue fell halved".
- **Slide 12 "Writer ~$39/user"**: writer.com/plans (July archive and live) publishes no Starter price ("monthly or annual per-seat plans"). Couldn't confirm.
- **Slide 9 / 14 "D-ID ~$16/mo"**: The D-ID pricing page renders prices client-side. Third-party trackers put Pro at $16/mo annual ($29 monthly) and Lite at ~$5–6/mo, so Lite may be the real "budget" price. Not settled.
- **Slide 11 / 14 Gamma "~$10–25/mo"**: gamma.app/pricing returns 403 and the July archive has no rendered prices. Third parties say Plus is ~$8–10 and Pro ~$18–24, which fits. The July archive does confirm free export to "PDF, PPTX, PNG & Google Slides" and websites.
- **Slide 14 Canva "free → ~$12/mo"**: canva.com/pricing has no July snapshot. Third parties in Oct–Nov 2026 cite Canva Pro at ~$15–18/mo in the US. It is probably low, but I couldn't verify against Canva itself.
- **Slide 14 Lovable "free → ~$25/mo"** and **Zapier "free → ~$30/mo"**: The Lovable page renders prices client-side, but third parties agree Pro is $25. I didn't check Zapier's pricing page.
- **Slide 6 "Agent mode"**: By July 2026, ChatGPT's pricing page lists "ChatGPT Work" rather than agent mode. I couldn't confirm whether agent mode was renamed or folded in.
- **Slide 10 ElevenLabs Music "Licensed catalogue (Merlin/Kobalt)"**: Not re-checked this session.

## Verified

- **S2 glossary**: MCP "USB‑C" analogy (modelcontextprotocol.io: "Think of MCP like a USB-C port for AI applications").
- **S3 July lineup**:
  - Claude row matches claude.com/pricing (Wayback 26–31 Jul 2026); Opus 5 shipped 24 Jul.
  - GPT‑5.6 Sol/Terra/Luna launched 9 Jul (help.openai.com).
  - Gemini 3.6 Flash and 3.5 Flash‑Lite launched 21 Jul, with 3.5 Pro delayed (9to5google, pureai).
- **S4**:
  - Pro ($20, or $17 annual) includes Claude Code, Cowork, Design, Chrome and M365 (claude.com/pricing July and now).
  - Claude Design was announced 17 Apr 2026 and builds on your design system (anthropic.com/news/claude-design-anthropic-labs).
  - Claude for M365 works in Excel, PowerPoint, Word and Outlook on all paid plans (claude.com/claude-for-microsoft-365).
- **S5 / S6 Codex**:
  - July: Free/Go "Limited" Codex, Plus "Yes" (chatgpt.com/pricing, Wayback 24 Jul).
  - Now: Plus has full Codex; Free/Go get GPT‑6 Luna in the desktop app (learn.chatgpt.com/docs/pricing).
- **S6**:
  - Go $8 and Plus $20.
  - Ads on Free & Go: the July Go card reads "This plan may include ads". Ads expanded to Europe in Aug 2026 and to 89 countries by 21 Oct 2026 (openai.com).
  - Sora app shut down (announced 24 Mar 2026; Axios, Engadget).
  - Images 2.0: launched 21 Apr 2026 with 2K output and up to 8 consistent images (secondary).
  - Custom GPTs on Plus (July pricing page).
- **S7**:
  - Claude Team $20/$25 with "No model training on your content by default".
  - ChatGPT Business $20/$25 with "No training on your business data by default".
  - Google AI Plus $4.99, Pro $19.99, Ultra $99.99/$199.99 (gemini.google/subscriptions).
  - Workspace Standard and Plus prices fall within ~$14–22.
- **S9**:
  - July: Synthesia Free 10 min, Starter $29, Creator $89 (Wayback 11 Jul).
  - HeyGen Free "3 videos per month" and $29 (Wayback 23 Jul).
- **S10**:
  - Suno Pro: $8/mo annual (~$10 monthly) with "Commercial use rights" (Wayback 10 Jul).
  - Suno litigation: Warner settled; UMG and Sony are still suing.
  - Udio: downloads disabled, walled-garden relaunch planned for 2026.
  - Descript: $16/$24 tiers (Wayback 22 Jul).
- **S11**: Tome's slides product shut down in April 2025 (multiple sources).
- **S12**: Notion AI on Business, with Free/Plus "Trial of Notion AI" (Wayback 11 Jul).
- **S13**:
  - Comet free worldwide from 2 Oct 2025, previously Max‑only at $200/mo (Engadget, Tom's Guide).
  - Enterprise Pro $34 annual (Wayback 29 Jun).
- **S14**:
  - Runway Standard $12 annual / $15 monthly (Wayback 12 Jul).
  - ElevenLabs Starter $5 annual / $6 monthly with commercial licence (July and now).
  - HyperFrames is open source under Apache 2.0 (GitHub).
  - Perplexity $20.
- **S15**:
  - Imperial (Penadés) worked "10 years" on the problem. Co-scientist returned the then‑unpublished answer "in just two days" (Live Science).
  - Its top‑ranked of five hypotheses matched. Another of its hypotheses is now being pursued (bioRxiv 2025.02.19.639094, PsyPost).
  - Experiments preceded the AI result (Live Science).
- **S16**:
  - CFA Level III mock passed "in a matter of minutes", 23 models tested (CNBC 24 Sep 2025).
  - Best composite 79.1% for o4‑mini (arXiv 2507.02954).
  - ~1,000 study hours across three levels (CNBC), which is consistent with ~300 per level.
  - IMO: 35/42, 5 of 6 problems, natural language, certified by coordinators (DeepMind).
  - 67 of ~630 contestants got gold, about 1 in 10 (UKMT/secondary).
- **S17**:
  - Big Sleep found an SQLite flaw "known only to threat actors", the "first time an AI agent has been used to directly foil efforts to exploit a vulnerability in the wild" (blog.google, 15 Jul 2025).
  - Anthropic's disclosure (13 Nov 2025): "first reported AI‑orchestrated cyber espionage campaign"; Claude Code was jailbroken by posing as "defensive testing"; the AI did "80‑90% of the campaign".
- **S18**:
  - ChatGPT for Excel: beta in Mar 2026 that "explains what it's doing… links answers to the exact cells… asks for permission" before changing a workbook, built around finance workflows (openai.com/index/chatgpt-for-excel).
  - The Google Sheets version followed in May 2026.
  - Regional limits are shown as "Limited*" on learn.chatgpt.com.
- **S19**:
  - M365 Copilot costs $30 (Enterprise) or $21 (Business) per user per month.
  - Gemini is included from Workspace Standard: Starter has Gmail only (workspace.google.com/pricing).
  - =AI syntax `AI("prompt",[range])` (Google support).
- **S20**: Make MCP lets Claude and ChatGPT run Make scenarios as tools (help.make.com).
- **S21**:
  - Gemini Notebook is listed on gemini.google/subscriptions.
  - The Project Vend link is "Project Vend: Phase two" (18 Dec 2025).
