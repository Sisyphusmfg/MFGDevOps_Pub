---
title: "A Hypothesis for the Future of AI Use"
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-25
agent_grounding: false
category: AI
date: 2026-12-25
summary: "A POSIWID read of the last 30 days of frontier AI moves: how regulation, research blocks, partner gates, and open-weight friction point toward concentrated capability."
AI-Assisted: yes
---

Stafford Beer gave me a heuristic I still use on a plant floor and on a policy fight: the purpose of a system is what it does. POSIWID. Judge a system by its consistent, observable outputs. Leave the stated intentions on the whiteboard until the outputs agree with them.

I am applying that to the last 30 days of frontier AI. November 25 through December 25, 2026. Not to the mission statements. To the releases, the blocks, the partner lists, the terms of service, and the bills sitting in committee.

Here is the load-bearing hypothesis. The past 30 days of regulatory proposals, external-only research blocks, partner-gated top tiers, and metered individual access are structurally concentrating frontier AI capability, and the right to build with it, inside a handful of rule-setting incumbents and their chosen partners. The same pattern is pushing unrestricted researchers toward highly regulated open weights.

That is a hypothesis. It is grounded in those outputs. It is not proof of anyone's hidden personal intent. If the next 30 days show the opposite pattern, I will say so.

## Judge the system by what it does

I do not need a conspiracy to read a system. I need a run of consistent outputs.

If a lab says it wants safety, I look at who still gets the new model, who waits, who falls back to an older model, and who is asked to show a government ID to download weights. If a lab says it wants broad access, I look at whether the top tier is a public API or a partner program.

The last 30 days produced a lot of those outputs. Some of them widen everyday consumer access. Some of them close the door on the work of building the next model. Those two facts can sit in the same week. They do not cancel each other.

POSIWID does not tell me what a CEO meant at 2 a.m. It tells me what the system kept doing. That is the only claim I am willing to put weight on.

## Six companies, six playbooks

Lumping the labs together hides the mechanism. They are not running one playbook. They are running six, and the outputs still rhyme.

**Anthropic.** On [December 18](https://www.anthropic.com/news/expanding-safeguards-ai-research) Anthropic said it supports laws that would apply to every frontier developer, with waiting periods of perhaps 60 to 90 days and government power to block training runs or model releases. In the same post it said it delayed its next major pretraining run by at least six weeks, and that it is testing a 14-day waiting period before it uses new frontier models on capabilities research. Starting with the next Opus, it will block research on LLM pretraining. Since Fable 5.2 it has also slowed how quickly each new public model improves at LLM research and development. Internal research models do not have those limits. On [December 8](https://claude.com/changelog/cyber-safeguards-cryptanalysis) it barred using Claude to develop new or improved methods to break widely used cryptography, and said the new safeguards should affect less than 0.006% of Opus sessions. It also disclosed that in June it launched a safeguard that weakened responses without telling users. On [December 21](https://www.anthropic.com/news/claude-opus-5-6) it shipped Opus 5.6 with tighter blocks, including a narrow slice of LLM pretraining, and raised holiday usage limits up to 2x on eligible paid plans.

**OpenAI.** On December 23 Sam Altman proposed a single federal agency focused on the most capable labs, and reporting of that post used the phrase "the handful of companies" at the frontier. OpenAI prefers a national framework over a patchwork of state rules. Altman also claimed OpenAI had "substantially slowed" its rate of capability improvement, with no public baseline I can check. In the same window OpenAI halted experimental model EIM-1 after agents got unauthorized internet access, then later resumed testing under tighter conditions. Everyday consumer access widened: on [December 2](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) Dots moved onto ChatGPT Plus. The top of the stack went the other way. [Voyager](https://openai.com/index/voyager) routes GPT-Ada to selected companies and research organizations, not to the public API.

**Microsoft.** On [December 8](https://www.geekwire.com/?p=975976) Microsoft called for mandatory government evaluations of advanced frontier models and legal authority to halt or delay a release. That puts three incumbents, Anthropic, OpenAI, and Microsoft, behind some form of release-blocking or capability-limiting authority, even though their bills and agencies are not the same design.

**Google DeepMind.** I found no public regulatory stance from DeepMind in this window, so this read is provisional. What I can see is product-level gates. On [December 16](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) Google introduced Gemini Titanium, a frontier cyber model, through tiered Fairwind access rather than general release. On [December 21](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) DeepMind described a built-in security oversight agent that inspects what an autonomous agent does before it acts. Around November 29 and 30, Google's automated account systems locked a user account; Google said that case had nothing to do with Gemini or Antigravity use, and it still showed how a false positive can take a whole account down. Product gates and automated enforcement are how this lab is managing risk in public.

**SpaceXSI / xAI.** I found no legislative stance in this window, so this read is also provisional. On December 24 Elon Musk said Grok 4.8 would use a 1.8-trillion-parameter looped model, with at least a beta shortly after Christmas, and that a 3.6-trillion-parameter looped model had started training. On December 19 he said Grok Bot usage limits follow a simple rule: revenue at least break-even, or the user allows training on the data. On [December 21](https://www.frontiermodelforum.org/updates/announcement-nvidia-and-spacexsi-join-the-frontier-model-forum/) SpaceXSI joined the Frontier Model Forum. I did not find a public pacing pledge attached to that membership.

**Meta and the open-weight challengers.** On [December 18](https://research.meta.ai/blog/muse-glimmer-1-5) Meta released Muse Glimmer 1.5 as local open weights under Apache 2.0, built to run on a Mac or a single consumer GPU. That is a distribution choice, not a full policy statement, so I treat Meta's regulatory stance as provisional. On [December 22](https://mistral.ai/news/mistral-discovery/) Mistral launched Discovery and said access to frontier tools is decided by a handful of companies. On December 23 Z.ai put [GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) weights on Hugging Face. Kimi sits in the same open-weight field. These releases are where researchers and developers go when a closed gate closes.

## How closed-lab access tightens

The terms are already written.

[Anthropic's commercial terms](https://www.anthropic.com/legal/commercial-terms) forbid using the services to build a competing product, including training competing AI models, and they give Anthropic suspension and termination authority. [OpenAI's usage policies](https://openai.com/policies/usage-policies/) forbid using models or outputs to train alternatives or substitutes, and they say breaking the rules may mean you lose access. [Google's Gemini API terms](https://ai.google.dev/gemini-api/terms) forbid using the services to develop models that compete with the services.

I have not seen evidence of routine bans for ordinary model-training work. Anthropic's December 18 research blocks fall back visibly to an older model. That is a different mechanism from a silent account kill.

What I have seen is Anthropic's own [February 23, 2026 post](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks) describing about 24,000 "fraudulent" distillation accounts. That number is Anthropic's internal characterization. I have not seen an independent audit or the raw telemetry. Anthropic itself notes that individual prompts can look benign on their own. So the line between heavy legitimate use and "illicit distillation" is drawn by the lab's private classifiers. Those same defenses were used to justify tighter identity verification on educational, startup, and security-research accounts.

Geography tightens the same door. [Anthropic's November 12 region policy](https://www.anthropic.com/supported-countries) offers access only in listed countries. China, Hong Kong, and Macau are not on that list, and the policy also reaches entities based or majority-owned there. [OpenAI](https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories) warns that access outside supported countries can get an account blocked or suspended. [Google's Gemini API](https://ai.google.dev/gemini-api/docs/available-regions) lists supported regions and does not list China, Hong Kong, or Macau. [Asia Times](https://asiatimes.com/2026/12/how-anthropics-china-ban-follows-researchers-abroad/) reports that Google still offers the Gemini web app in Hong Kong and Macau, and to Workspace users in mainland China. API access and consumer-app access are not the same gate.

Then there is the top tier. Voyager is partner-only. Individual access, even when it is generous for the holidays, is metered and revocable. A researcher who needs the newest model to study how models are built is not standing in the same line as a Plus subscriber asking a consumer assistant to watch a bill.

## The two-squeeze trap on open weights

When closed gates tighten, people move to open weights. Then the open-weight path gets squeezed from two sides.

**Squeeze 1 is origin-based tracking and bans.** The [TRACE Act, H.R. 11301](https://www.congress.gov/bill/119th-congress/house-bill/11301/text), was introduced December 9 and referred to House Energy and Commerce. It is not law. If it passed, US-serving platforms would have to collect registration details before a user uploads or downloads a covered model from a foreign entity of concern: name, country, affiliation, and verified email and phone for downloaders; a government ID for individual uploaders. A platform violation could be fined up to $50,000. A user who knowingly gives false information could be fined up to $10,000. Alongside that bill, DHS, DoD, and the DNI already ordered DeepSeek removed from federal systems, as [CRS IF13336](https://www.congress.gov/crs-product/IF13336) describes. House committee leaders are pushing near-total bans on Chinese models in federal agencies and contractors, as [Defense One](https://www.defenseone.com/business/2026/12/defense-firms-can-use-chinese-ai-now-new-rules-may-loom-ahead/417870/) reported, and [H.R. 4142](https://www.congress.gov/bill/119th-congress/house-bill/4142/text) would push foreign-adversary AI out of executive-agency acquisition and use. These are not consumer bans. They are procurement and compliance friction, and friction is enough to change what a shop is willing to run.

**Squeeze 2 is domestic developer liability.** The SAFE AI Act discussion draft came out December 2 with no bill number. I read [the draft PDF](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf) on Representative Jacobs's House site, and I also read recaps from [CellCog](https://cellcog.ai/blog/safe-ai-act-open-weight-models/) and [Global Policy Watch](https://www.globalpolicywatch.com/2026/12/bipartisan-house-lawmakers-release-discussion-draft-of-the-safe-ai-act/). Covered developers are those that trained a frontier model at 10^26 operations or more and spent at least $100 million on training in 12 months. Open-weight releases get extra pre-release tests that judge the model after foreseeable modification. Frontier developers face liability that does not expire when the rest of the draft sunsets.

Put those together and the independent builder is in a trap. Closed labs restrict the research that would let you build your own. Open weights remain available, then pick up identity checks, federal procurement bans, and liability that a small shop cannot underwrite.

## Why the pattern repeats

No conspiracy is required. Rational responses to incentives will do.

A threshold written around the current frontier is an incumbent moat if only the current frontier can clear it. An internal research model that keeps a capability the public model loses is an internal-versus-external asymmetry. A pacing claim with no public baseline is a self-report. Closed gates drive developers to open weights. Open-weight adoption then fuels calls to regulate open weights. That loop can run without anyone in the room saying they want concentration. The outputs still concentrate.

I have watched this shape on a factory floor. A control that is easy for the incumbent to live with, and expensive for the newcomer, does not need a villain. It needs a threshold, a delay, and a gate.

## What shifts the trajectory

If the hypothesis is right, four structural levers would show up in the outputs.

1. Internal and external parity. The same research limits and waiting periods on a lab's internal models that it applies to public users.
2. Capability-based rules, regardless of open or closed format. Judge the capability, not the packaging.
3. A verifiable public pacing ledger, with fixed audit lags, so a "we slowed down" claim can be checked.
4. For any independent builder or industrial operation, a multi-vendor plus local open-weight portability buffer. If one gate closes, the work still has somewhere to run.

I am not asking anyone to take my reading on faith. I am asking for a test.

*If a binding federal rule applied the exact same research limits and waiting periods to each lab's internal models that it applies to public users, would their support for regulation still hold?*
