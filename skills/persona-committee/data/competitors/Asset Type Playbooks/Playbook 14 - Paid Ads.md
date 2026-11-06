---
title: Playbook - Paid Ads
asset_types: [14]
created: 2026-09-28
status: draft for approval
evidence_base: 19 entries across 12 companies (CoreWeave, Lambda, Together AI, Crusoe, Baseten, Nscale, fal, AWS, Google Cloud, OCI, Microsoft Azure), plus 1 related type-6 entry (CoreWeave MLPerf landing page) for the NVIDIA MDF evidence
---

# Playbook - Paid Ads

Covers LinkedIn Message Ads (sponsored InMail), LinkedIn single-image and video ads, LinkedIn Thought Leader Ads, and Google search and display ads. Source libraries: LinkedIn Ad Library and Google Ads Transparency Center, read 2026-09-28. Meta showed no B2B creative from these companies.

## 1. Job of this asset

- **Readers:** AI builders and Enterprise AI Leaders in M&E target accounts, reached by account list (ABM), role, or search intent.
- **Funnel stage:** InMail and single-image ads work at consideration; search ads work at decision; Thought Leader Ads drive event traffic.
- **The one job:** make one claim credible in one glance (a named customer and one number, or one benchmark finding) and earn one click to a page that carries the rest of the proof.
- An ad is not a brochure. It proves one thing and hands off.

## 2. What the market does, by tier

**Specialist GPU clouds**
- CoreWeave runs the heaviest program (2,379 LinkedIn ads). Its core format is a sponsored InMail: "Hi %FIRSTNAME%" + a diagnostic question + a 30-minute on-demand briefing + "Ready to watch?". Its newest InMail offers a comparison guide leaning on "independent ratings".
- Lambda runs ABM through Influ2 with three variants of one customer story (pain, metric, quote), each under 1k impressions, aimed at named accounts.
- Crusoe turns benchmarks into paid media ("512 GPUs. 5.75 million tokens per second. Standard Ethernet.") and runs customer video ads with dense, customer-attributed numbers.
- Nscale runs a report series, each variant leading with one market stat, and promotes employee posts as Thought Leader Ads for event traffic.
- CoreWeave's MLPerf landing page carries "utm_campaign=MDF_VeraRubin_20260527" and "utm_source=adwords", and its MLPerf Inference PR links with "utm_campaign=MDF_BlackwellDSA_Broad". This suggests NVIDIA Marketing Development Funds co-fund its benchmark search ads (an inference from the utm tags, not a confirmed contract).

**Inference platforms**
- Together AI leads with two customer metrics, one of them M&E (Hedra, generative video): "Hedra cut cloud costs 60%."
- Together AI, Baseten, fal and Replicate buy search and social around day-0 model launches: "[Model] is live on [Platform]" + one capability line + "Try it".
- Baseten promotes engineering blog posts as ads (pyannoteAI diarization 9.6x faster), which is the most M&E-relevant technical content ad (voice, dubbing, transcription).
- fal bids on generative-media model names ("Get MiniMax H3 Model API") and has no LinkedIn advertiser presence.

**Hyperscalers**
- AWS runs logo-driven M&E event ads ("Disney, Netflix, and Warner Bros. Discovery"), localized into several languages.
- Google Cloud runs in-language hero-customer ads per market (Believe, music, 100% France, 300k to 500k impressions) through an agency.
- OCI promotes executive posts on EU sovereignty as Thought Leader Ads with a principle line.
- Azure showed no M&E-specific paid creative.

**M&E-specific pattern:** hyperscalers sell M&E with customer logos; neoclouds and inference platforms sell with one customer number or one benchmark. No competitor runs an M&E-specific InMail series. That is open space.

## 3. The winning skeleton

Build ads as sets, not singles. For each campaign, produce the formats below.

**Format A. Sponsored InMail (LinkedIn Message Ad).** Modeled on CoreWeave's on-demand briefing series.
1. Salutation token: "Hi %FIRSTNAME%," only. No company token.
2. One diagnostic question or reframe (1 sentence, under 20 words).
3. The offer, time-boxed: a 30-minute on-demand session, a guide or a benchmark review, with a named presenter if possible (1 to 2 sentences).
4. What they will learn (1 sentence).
5. Closing question (3 to 4 words: "Ready to watch?", "Want a copy?").
6. Two buttons: a form action ("Watch now") and a conversation action ("Tell me more").
Target: 50 to 90 words total.

**Format B. Single-image customer ad, three-variant set.** Modeled on Lambda's Kodiak set and Together AI's Hedra and Decagon ad.
- Variant 1, Pain: the customer's situation before (2 to 3 short sentences), then what changed (1 sentence).
- Variant 2, Metric: "[Customer] [verb] [one number] [scope]." then one mechanism sentence.
- Variant 3, Quote: a named, titled customer quote (under 35 words).
- Each variant: headline card under 8 words, intro text under 40 words, CTA "Learn more" to the customer story.

**Format C. Benchmark ad.** Modeled on Crusoe's MLPerf Inference v6.1 ad.
1. Fragment-triplet headline number (3 fragments, under 12 words).
2. What was run and where (1 sentence).
3. "The headline number is X. The findings underneath it are more useful:" (1 sentence).
4. Three findings, each followed by its buyer consequence (3 items, 20 to 35 words each).
5. How to verify it (open methodology, rating link) (1 sentence).
6. CTA to the full results.
Target: 90 to 150 words. This is long for an ad, and it works because the audience is technical evaluators.

**Format D. Google search ad.** Modeled on CoreWeave, Lambda and Crusoe SEM.
1. Headline 1: product or GPU plus one concrete differentiator.
2. Headline 2: the offer or the proof.
3. Description: two lines, one benefit and one action.
4. Sitelinks (4 to 6): Pricing, a customer story, the ClusterMAX post, Contact, a program (credits or grants, per Lambda's "Apply for research grant").

**Format E. Thought Leader Ad (promoted employee post).** Modeled on Nscale's HumanX post and OCI's EVP post.
1. Aphorism or principle hook (1 line).
2. Context (1 to 2 sentences).
3. Personal invite: "I'll be at [booth] at [time] with [colleague]" (1 sentence).
4. Topics (1 to 3).
5. Place, date, time.

**Format F. Display ad.** Modeled on Crusoe display.
Brand, headline (under 6 words), subhead (under 12 words), product line, "Learn More".

## 4. Headline and opening formulas

**1. Diagnostic question.**
> "Quick question: is your inference spend predictable -- or a surprise every month?"
CoreWeave, LinkedIn Message Ad, https://www.linkedin.com/ad-library/search?accountOwner=CoreWeave (briefing series; details 1574152234, 1578181104, 1578230154)
> "Did you choose your inference architecture, or inherit it?"
CoreWeave, LinkedIn Message Ad (list view), https://www.linkedin.com/ad-library/search?accountOwner=CoreWeave

**2. "Made sense once, now a liability" reframe.**
> "Slurm for research, Kubernetes for production. That approach made sense at one time. Now it's become a major liability."
CoreWeave, LinkedIn Message Ad, https://www.linkedin.com/ad-library/search?accountOwner=CoreWeave (briefing series; details 1574152234, 1578181104, 1578230154)

**3. Customer metric first.**
> "Hedra cut cloud costs 60%. Decagon achieved 6× cost reduction per turn."
Together AI, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1628960706
> "Kodiak doubled iteration speed with Lambda and didn't divert a single engineer to infrastructure."
Lambda, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1629572066 (Kodiak set; also 1629574496, 1629503786)

**4. Fragment-triplet benchmark.**
> "512 GPUs. 5.75 million tokens per second. Standard Ethernet."
Crusoe, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1628598156

**5. Claims need evidence.**
> "When youre choosing an inference provider, performance claims need evidence behind them." [sic, list view]
CoreWeave, LinkedIn Message Ad, https://www.linkedin.com/ad-library/search?accountOwner=CoreWeave

**6. Named workload problem, then result.**
> "Speaker diarization is one of the hardest problems in voice AI and the best-performing models can be too slow and expensive to run at scale."
Baseten, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1550938934

**7. Mirrored sentences.**
> "Your AI workload is not one-size-fits-all. Your infrastructure should not be either."
Nscale, LinkedIn video, https://www.linkedin.com/ad-library/detail/1556157564

**8. "X is not a checkbox" principle.**
> "Sovereignty in the cloud is not a compliance checkbox. It's an architecture decision, and one that needs to be made from day one."
OCI, Thought Leader Ad, https://www.linkedin.com/ad-library/detail/1558440603

## 5. Proof rules

**Proof hierarchy in paid (strongest first)**
1. Named customer + one metric + one mechanism sentence (Together AI/Hedra, Lambda/Kodiak, Crusoe/Fireworks, Baseten/pyannoteAI).
2. Third-party benchmark or rating with the method explained and verifiable (Crusoe MLPerf with open manifests; CoreWeave "independent ratings").
3. Named presenter or founder access (CoreWeave VP of Product, CTO AMA).
4. Scale ranges ("4,000 to 165,000+ NVIDIA GPUs", Lambda).
5. Price in headline ("NVIDIA H100 at $2.23/hr", CoreWeave).
6. Borrowed vendor specs ("Up to 9x faster AI training on large models", CoreWeave quoting NVIDIA). Weakest.

**Framing numbers**
- One number per variant. Lambda's set gives each variant exactly one number.
- Attribute the number to the customer when it is the customer's observation: "Fireworks observing 99.99% availability" (Crusoe). This keeps the claim honest and scoped.
- Give the baseline in the ad or on the first screen of the landing page: "months of wait time" to "up and training in a week" (Lambda).
- Translate a benchmark into a buyer decision: "If you know your tokens per second at 64 GPUs, you size 512 by multiplication." (Crusoe).

**Credible vs inflated**
- Credible: "The manifests are open source, so none of it has to be taken on faith." (Crusoe).
- Inflated: "The fastest output. The best token economics at scale." (Together AI, no source in the ad).
- Inflated: "Up to 40% of GPU capacity goes unused." (Nscale, no visible source).
- Inflated: "Opus 5-level agentic performance. 30% of the cost." (Baseten, unsourced comparison).

## 6. Voice rules

**Do**
- Short, second person, one idea per sentence. "Guided deployment, standardized cluster bring-up. Less overhead, more throughput." (CoreWeave).
- Offer a runtime instead of a claim: "a 30-minute session with real answers" (CoreWeave).
- Use a concrete human detail: "someone was in the Slack channel within minutes." (Lambda/Kodiak quote).
- Write "alongside" language: "Nscale works alongside AI-native teams to understand their models, performance requirements, and operating constraints, then build toward what they need."
- Write Thought Leader Ads in first person, as a person: "I'll be at the Nscale booth at 11 AM with Beth Robinson".

**Don't**
- Don't use company-name tokens ("%COMPANYNAME% struggling with"). They read as spam.
- Don't open a customer ad with displacement: "Kodiak chose Lambda over hyperscalers" / "Kodiak tried the hyperscalers."
- Don't reuse NVIDIA's spec multipliers as your own claim.
- Don't lead with emoji ("🗣️" testimonial openers on Crusoe ads).
- Don't use em-dashes. Competitor InMail relies on them ("predictable -- or a surprise"); use a comma or a period.

## 7. CTA patterns

**Competitor CTAs by format**
- InMail: "Watch now" / "Tell me more" / "More info, please" / "Ready to watch?" / "Want a copy?" (CoreWeave).
- Single image and video: "Learn more" (Lambda, Together AI, Nscale) / "Read the full story" (Crusoe) / "Get the benchmarks." (Crusoe card) / "Read the report" (Nscale).
- Search: "Reserve capacity" (CoreWeave) / "Try for free - Get started with $5" (Crusoe) / "Try it Now" (Baseten).
- Content: "Download" (Baseten book).

**Nebius CTA set (Copy Kit section 8)**
- Benchmark your game AI or media workload. (benchmark ads, search ads on workload terms)
- Plan capacity for your next training run. (InMail to model makers, search on training terms)
- Evaluate your model-serving deployment. (InMail on serving economics, Token Factory or Endpoints ads)
- Review your IP and data-protection requirements. (content-owner and studio audiences)

Button labels ("Learn more", "Watch now", "Tell me more") are platform-fixed and allowed. The ad body's closing line must be one of the four approved CTAs.

## 8. Excerpt bank

> "Hi %FIRSTNAME%,Quick question: is your inference spend predictable -- or a surprise every month?Watch our 30-min on-demand briefing on CoreWeave Inference. You'll learn how to fit an execution path to your workload and what it means for cost, control, and performance.Ready to watch?"
CoreWeave, LinkedIn Message Ad, https://www.linkedin.com/ad-library/search?accountOwner=CoreWeave (briefing series; details 1574152234, 1578181104, 1578230154)
Why it works: the whole nurture email in five beats, with a time-boxed offer and no claim to dispute.

> "Our AI Inference at Production Scale comparison guide puts CoreWeave, hyperscalers, and neoclouds side by side on infrastructure, visibility, and control. It also examines CoreWeaves independent ratings and performance results, so you can take a closer look at what supports our claims.Want a copy?" [sic, list view]
CoreWeave, LinkedIn Message Ad, https://www.linkedin.com/ad-library/search?accountOwner=CoreWeave
Why it works: it concedes that claims need proof and offers the proof. Note it files everyone else as "neoclouds".

> "Kodiak tried the hyperscalers. GPU nodes were geographically separated from their petabytes of sensor data. Inter-node throughput wasn't built for distributed training. They were still looking at months of wait time."
Lambda, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1629572066 (Kodiak set; also 1629574496, 1629503786)
Why it works: a specific before-state in four short sentences. The structure is reusable; the displacement framing is not.

> ""Lambda helped us identify the right cluster, stayed with us through every step, and when issues came up post-launch, someone was in the Slack channel within minutes." -- Shubham Shrivastava, Head of AI, Kodiak"
Lambda, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1629572066 (Kodiak set; also 1629574496, 1629503786)
Why it works: the quote proves engineering support with one human detail.

> "Hedra cut cloud costs 60%. Decagon achieved 6× cost reduction per turn. Together Inference, built for unit economics that hold at scale."
Together AI, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1628960706
Why it works: metric, metric, positioning line. Hedra is a generative video company, so this is an M&E proof ad.

> "The headline number is 5.75M tok/s. The three findings underneath it are more useful:"
Crusoe, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1628598156
Why it works: it treats the reader as an engineer who wants the findings, not the brag.

> "Scaling is predictable. Throughput held above 90% of ideal from 8 to 512 GPUs. If you know your tokens per second at 64 GPUs, you size 512 by multiplication."
Crusoe, same ad
Why it works: finding, number, then what the buyer can do with it.

> "The manifests are open source, so none of it has to be taken on faith."
Crusoe, same ad
Why it works: it removes the need to trust the vendor.

> "→ The two teams share monitoring and automated failure handling, with Fireworks observing 99.99% availability"
Crusoe, LinkedIn video, https://www.linkedin.com/ad-library/detail/1629369006
Why it works: the availability number belongs to the customer's observation, not a vendor promise.

> "We combined quality-aware quantization with index-based clustering to get pyannoteAI's models running 9.6x faster at 3x the throughput."
Baseten, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1550938934
Why it works: names the technique, the model partner and one result. A template for audio and localization content ads.

> "Peter Salanki, our CTO and Co-Founder, takes the Demo ARENA stage for "Ask Me (Almost) Anything: CTO Stories Behind the Scenes" to talk about what breaks at scale, what we got wrong the first time, and what it actually takes to run an AI cloud."
CoreWeave, LinkedIn video, https://www.linkedin.com/ad-library/detail/1574161984
Why it works: candor as a trust device ("what we got wrong").

> "Models made AI famous. Infrastructure will decide who can scale it."
Nscale, Thought Leader Ad, https://www.linkedin.com/ad-library/detail/1563623754
Why it works: an aphorism from a named person reads as a view, not an ad.

> "Inference engineering doesn't have a textbook yet. So we wrote one. 264 pages, free PDF and audiobook."
Baseten, LinkedIn single image, https://www.linkedin.com/ad-library/detail/1568279864
Why it works: a category-defining asset, offered free, with a concrete size.

## 9. Anti-patterns observed

- **Displacement headlines.** "Kodiak chose Lambda over hyperscalers" (Lambda). Nebius is additive; customers are multi-cloud.
- **Unsourced superlatives.** "The fastest output. The best token economics at scale." (Together AI).
- **Unsourced market stats.** "Up to 40% of GPU capacity goes unused." (Nscale).
- **Borrowed vendor multipliers.** "H100 boasts up to 7x better efficiency in high-performance computing (HPC) applications Up to 9x faster AI training on large models" (CoreWeave search ad, quoting NVIDIA).
- **Unsourced closed-model comparisons.** "Opus 5-level agentic performance. 30% of the cost." (Baseten).
- **Exclusivity claims.** "Three-time Platinum. Still the only one." (CoreWeave site banner, used as paid-search destination context). Two providers are Platinum.
- **Being filed as a "neocloud".** CoreWeave's comparison guide groups all other specialists into one "neoclouds" bucket. Nebius copy never adopts that label for itself.
- **Logo walls we cannot match.** AWS: "Learn how Disney, Netflix, and Warner Bros. Discovery create breakthrough experiences". Don't try to match; win on a specific workload.
- **Generic SEM boilerplate.** "Unleash the full potential of NVIDIA HGX B300" (CoreWeave); "Automate setup, manage infrastructure, and keep the work flowing with Azure." Nothing to borrow.
- **Company-name tokens in InMail.** Reads as spam.

## 10. Nebius rules for this asset

**Where to spend (M&E)**
- **InMail series to M&E target accounts.** No competitor runs one for M&E. Build 3 to 4 messages, one per audience line in Copy Kit section 5.
- **Customer three-variant sets.** One set per usable customer story in Copy Kit section 7 (Recraft, Recraft V4, Higgsfield, Krisp, Photoroom, Dubformer, Chatfuel; Wubble only after checking source and permission).
- **Benchmark ad for ClusterMAX 3.0 Platinum.** Use the Crusoe structure: headline, what was assessed, what it means for the buyer, link to https://nebius.com/blog/posts/nebius-platinum-clustermax-3-0. Say "rated Platinum". Never "only".
- **Search:** do not outbid fal on model names. Target training, capacity, serving-economics and GPU terms, with sitelinks to a customer story and the ClusterMAX post.
- **Thought Leader Ads** from the M&E team before NAB, IBC and SIGGRAPH (see Playbook 09).
- **NVIDIA MDF.** CoreWeave's utm tags ("utm_campaign=MDF_VeraRubin_20260527", "utm_campaign=MDF_BlackwellDSA_Broad") point to NVIDIA-co-funded paid search landing on benchmark proof. Ask NVIDIA's partner marketing team whether MDF can fund a Nebius benchmark or M&E campaign. Tag any such campaign "MDF_" in utm_campaign so spend is traceable.

**Evidence that feeds paid** (use Copy Kit section 7 wording and keep each scope note)
- Recraft: "Joint network and software corrections increased fabric throughput fourfold and training speed approximately sixfold." Keep fabric and training gains separate.
- Higgsfield: "Its first training run started in under an hour." Say "started", never "completed".
- Krisp: "50–80% faster training on Nebius H100 GPUs than its familiar A100 baseline". Keep the A100 baseline in the ad.
- Photoroom: "threefold inference speed". The public source does not specify the comparison configuration, so do not use it in a benchmark ad.
- Chatfuel: "one month" to production; SDK integration "three days".
- Customer numbers describe the reported deployment, not general Nebius guarantees. No gaming outcome claims.

**Pain / metric / quote variants, Nebius version (illustrative, Recraft)**
- Pain: [Recraft's before-state in the customer's words, from the published story]. Then: Recraft trained a 20B-parameter image model on Nebius.
- Metric: Recraft trained a 20B-parameter image model on Nebius. Joint network and software corrections increased fabric throughput fourfold and training speed approximately sixfold.
- Quote: [approved Recraft quote from the published customer story, name and title].
- Headline cards (under 8 words): "Train and serve proprietary media models." / [customer-led card, under 8 words].
- Closing line: Plan capacity for your next training run.

**Illustrative Nebius InMail (model makers)**
- Hi %FIRSTNAME%,
- [Diagnostic question for model makers about training throughput or serving costs, under 20 words.]
- Recraft trained a 20B-parameter image model on Nebius. Joint network and software corrections increased fabric throughput fourfold and training speed approximately sixfold.
- [Offer: 30-minute on-demand session with a named Nebius engineer.]
- Plan capacity for your next training run. Ready to watch?
- Buttons: Watch now / Tell me more

**Guardrails**
- Additive line available for any ad with room: "Add Nebius for your next model or production workload. Build alongside the infrastructure you already use."
- No universal cost, uptime, latency, capacity or egress advantage (Copy Kit section 9).
- No TPN, indemnity or compliance equivalence.
- Neutrality stays narrow: "without a competing studio or proprietary media-model business."

## 11. Skill spec hooks

**Inputs the skill must collect before drafting**
- Format(s): InMail, single image, video, Thought Leader, search, display.
- Target audience line from Copy Kit section 5 and persona (AI Builder or Enterprise AI Leader).
- Funnel stage and landing page URL.
- The one evidence item (customer from Copy Kit section 7, or ClusterMAX Platinum) and its permission status.
- Offer (on-demand session, guide, benchmark review, meeting) and presenter name if any.
- Target markets and languages (for EU in-language variants).
- Funding source (if NVIDIA MDF, the utm_campaign code).
- Search only: keyword themes, sitelink destinations.

**Lint checklist**
- No em-dash (U+2014).
- One number per variant; every number matches Copy Kit section 7 wording and keeps its baseline (for example, "A100 baseline" for Krisp).
- No number without a named customer subject or a named third-party source.
- No "only", "first", "fastest", "best", "leading" without a named third-party source; "Platinum" never paired with "only".
- InMail: 50 to 90 words; salutation uses %FIRSTNAME% only; no %COMPANYNAME%; ends in a question of 5 words or fewer.
- Single image: headline card 8 words or fewer; intro text 40 words or fewer.
- Search: headlines within platform character limits; no NVIDIA spec multipliers.
- Body closing line is one of the four Copy Kit CTAs.
- No "over hyperscalers", "switch", "replace", "migrate off" or similar displacement language.
- No "neocloud" as a self-description.
- No "pilots to production", "at scale" as a filler phrase, "purpose-built", "unleash".
- No emoji-led lines.
- Three-variant sets contain exactly one pain, one metric and one quote variant for the same customer.
- utm_campaign present; MDF-funded campaigns prefixed "MDF_".
