---
title: Playbook - Launch and Announcement Blogs
asset_types: [5]
created: 2026-09-28
status: draft for approval
evidence_base: 21 entries across 9 companies (AWS, Google Cloud, Microsoft Azure, CoreWeave, Vultr, fal, Replicate, Baseten, Together AI), plus adjacent entries from types 6, 10 and 18 for launch sequencing and "first" claims
---

# Playbook - Launch and Announcement Blogs

## 1. Job of this asset

A launch blog tells builders and buyers that something new is available today, what it lets them do, and how to start. Readers are existing customers, evaluators and the press, at awareness to early consideration. It must make the reader believe one thing: "this is real, it is available to me, and here is how I try it." Everything else (roadmap, company history, adjectives) is secondary to availability, proof and a first step.

Sub-types this playbook covers:
- **A. Day-0 model availability** (inference tier): "[Model] is now available on [platform]."
- **B. Hardware or product GA**: new GPU generation, new service, new region.
- **C. Vertical or event launch**: a product or program timed to NAB, IBC, GDC, SIGGRAPH.
- **D. Company news as launch**: funding, acquisition, partnership, told on the blog.
- **E. Change notice**: price change, rename, ownership change.

## 2. What the market does, by tier

**Specialist GPU clouds**
- CoreWeave times vertical launches to industry events and wraps them in industry language: the NAB post "Lights. Camera. Inference." pairs a new product (LoRA training in Conductor) with an award, a third-party quote and a list of standards bodies.
- CoreWeave turns acquisitions into launches (Conductor 2023; W&B joint launch "After just six weeks") and uses the speed of integration as the proof.
- Lambda and Crusoe have no type-5 posts in this capture. Their launch energy goes into benchmark posts (type 6) and paid social. Evidence for this tier is thin; lean on the hyperscaler hardware pattern below.

**Inference platforms**
- Day-0 model posts are the dominant format. fal: "now available on **fal** from day zero", with every claim followed by a playable output and a shareable playground link.
- Catalog expansions carry creative-unit pricing (Together: "Sora 2 Pro ... $2.40/video (720p/8s)") and vertical use-case pairs (Gaming, Advertising).
- Funding rounds are published as launch posts with a founder letter, growth multiples and a dual CTA (customers and hires): Baseten Series E and F, Together Series C, fal Series D plus a companion Generative Media Fund.
- Replicate writes the best change notices: lead with what is not changing, and let unaffected readers stop reading.

**Hyperscalers**
- Hardware launches open with a "Key takeaways" box (AWS Trn3) or a thesis on why the workload changed (Google Next '26: "AI is evolving from answering questions to reasoning and taking action.").
- Azure runs a launch arc across several posts: announcement with a "first" claim and an NVIDIA exec quote (Oct 9, 2025), an engineering benchmark post with "how to replicate" (Nov 2025), then a GA post that recaps both (Nov 18, 2025). The group summary calls this a three-week arc; the captured dates span roughly six weeks.
- Google's model launches use a story hook for creatives (Veo 3: "A great story doesn't just tell you, it shows you.") and a good/better/best tier chooser (Veo 3.1 Lite).
- Event recaps as scoreboards: "260 things we announced at Google Cloud Next '26."

**General clouds**
- Vultr publishes an M&E launch-style blog that is mostly an index of six proof assets, each with an arrow link. Cheap, useful, SEO-friendly.

**What M&E-specific versions look like:** CoreWeave's NAB post (IP-safe generation for brand teams, industry bodies), Microsoft's GDC PlayFab post (second person, rhetorical reversal, slogan close), Google's Veo 3 post (the prompt shown verbatim with its output, creative-platform quotes), Together's per-vertical "Technical capability / Platform advantage" pairs.

## 3. The winning skeleton

Target total: 600 to 1,000 words for sub-types A to C; 350 to 600 for D and E.

1. **Headline** (6 to 14 words). State what is available and, if possible, the outcome. Modeled on fal "Kling 3.0 is now available on fal" and AWS "Trainium3 UltraServers now available."
2. **Dek** (1 sentence, 20 to 35 words). Who it is for and what it lets them do. Modeled on AWS Trn3 dek.
3. **Key takeaways box** (3 bullets, 12 to 20 words each). Availability, the headline proof point with its source, and how to start. Modeled on AWS Trn3.
4. **Why the workload changed** (60 to 120 words). The customer problem in the customer's words before any SKU. Modeled on Google Next '26 and Microsoft PlayFab ("Cross-platform is the new standard").
5. **What's new** (3 to 6 bullets). One capability per bullet, each in "Bold label: helps customers X by Y" grammar. Modeled on OCI Zettascale10 (type 10) and Together "What's New."
6. **Choose the right option** (optional, a 3-row table). Match configuration to workload. Modeled on Veo 3.1 Lite tiering.
7. **Proof** (100 to 200 words). One verified result, one customer or partner quote, each with a link. For day-0 posts: every capability claim followed by a runnable example or endpoint. Modeled on fal Kling 3.0 and Veo 3 (Pencil quote).
8. **Industry citizenship** (optional, 1 to 3 lines, M&E event posts only). Standards bodies and programs the company actually belongs to. Modeled on CoreWeave NAB.
9. **What is not changing** (change notices only, 2 to 4 sentences). Modeled on Replicate/Cloudflare.
10. **Availability and getting started** (3 numbered steps plus regions, status: preview or GA, date). Modeled on PlayFab "three-step get started" and Azure GA.
11. **What's next** (1 to 2 sentences, optional). Promise only a dated follow-up you will ship (benchmarks, docs). Never tease unannounced hardware. Modeled on Azure "Stay tuned for more updates and performance benchmarks" and warned against by the AWS Trainium4 tease.
12. **CTA** (1 primary, 1 secondary) and optional short slogan close. Modeled on PlayFab "Build once. Launch everywhere." and Baseten dual CTA.

**Launch sequence (for sub-type B, borrowed from Azure):**
- T0: announcement post with the availability claim, a partner quote and spec bullets.
- T0 + 2 to 4 weeks: engineering benchmark post with method, config table and "how to replicate" (see Playbook 07).
- T0 + 4 to 6 weeks: GA post that recaps the first two and adds orchestration and getting-started detail.
- Same day as each: exec LinkedIn echo.

## 4. Headline and opening formulas

1. **Availability statement: "[Thing] is now available on [platform]"**
   > We're pleased to announce the release of **Kling 3.0**, now available on **fal** from day zero.
   fal, Kling 3.0 is now available on fal, https://blog.fal.ai/kling-3-0-is-now-available-on-fal/

2. **Why-the-workload-changed thesis**
   > AI is evolving from answering questions to reasoning and taking action.
   Google Cloud, What's next in Google AI infrastructure, https://cloud.google.com/blog/products/compute/ai-infrastructure-at-next26

3. **Story hook for creative audiences**
   > A great story doesn't just tell you, it shows you.
   Google Cloud, Veo 3 available for everyone in public preview, https://cloud.google.com/blog/products/ai-machine-learning/veo-3-available-for-everyone-in-public-preview-on-vertex-ai

4. **Film-language vertical headline (event-timed)**
   > Lights. Camera. Inference. CoreWeave Powers the Next Act of AI Creation.
   CoreWeave, NAB 2026 post, https://www.coreweave.com/blog/lights-camera-inference-coreweave-powers-the-next-act-of-ai-creation

5. **Value in one line, offer up front (event and developer launches)**
   > Ship your game to Xbox and get cross-platform game services for all your players, on every platform, included at no cost as part of the Xbox publishing agreement.
   Microsoft, GDC 2026: Introducing Foundation Mode for PlayFab, https://developer.microsoft.com/en-us/games/articles/2026/03/gdc-2026-introducing-foundation-mode-for-playfab/

6. **Plain news, anxiety first (change notices)**
   > Big news: We're joining Cloudflare.
   > The API isn't changing. The models you're using today will keep working.
   Replicate, Replicate is joining Cloudflare, https://replicate.com/blog/replicate-cloudflare

7. **Founding-conviction opener (company news)**
   > Six years ago, we started Baseten with a simple conviction: the future would be built on many specialized models running in production at scale.
   Baseten, Announcing Baseten's $300M Series E, https://www.baseten.co/blog/announcing-baseten-s-300m-series-e/

8. **Tiered chooser opener (model or SKU families)**
   > We are introducing Veo 3.1 Lite, Google's most cost-effective video model on Vertex AI.
   Google Cloud, Introducing Veo 3.1 Lite, https://cloud.google.com/blog/products/ai-machine-learning/veo-3-1-lite-and-a-new-veo-upscaling-capability-on-vertex-ai

## 5. Proof rules

**Proof hierarchy that recurs in launch posts (strongest first):**
1. A runnable proof next to each claim: playground link, endpoint, reproducible benchmark (fal Kling 3.0).
2. Independent result, verified and footnoted (MLPerf entry ID, ClusterMAX rating). Azure promises benchmarks later; CoreWeave footnotes MLPerf IDs (type 10).
3. Named customer or partner quote with a business outcome (Veo 3: Pencil; Azure GB300: NVIDIA's Ian Buck).
4. Generation-over-generation multiplier inline next to the spec: "Up to 1,440 petaflops (PFLOPS) of FP4 Tensor Core performance. (1.5x ND GB200 v6)".
5. Scale and adoption numbers (deployment counts, attendance, team size). Weakest; use only as color.

**How numbers are framed in the good examples:**
- The baseline sits in the same sentence ("(1.5x ND GB200 v6)").
- Creative-unit pricing names the unit and configuration ("$2.40/video (720p/8s)").
- A named customer owns their number ("Decart is achieving 4x faster inference for real-time generative video at half the cost of GPUs").

**Credible vs inflated:**
- Credible: a dated availability statement, a verified benchmark, a customer quote with a scope.
- Inflated: "first" claims with stacked qualifiers ("first large scale cluster ... for OpenAI workloads"), "weeks instead of months" without a source, "10X the performance of the world's fastest supercomputer today", filler adjectives ("unprecedented", "unmatched").

**"First" claims: how to avoid over-claiming.** Competitors keep "first" and "only" alive by narrowing the qualifier: Azure "the first at-scale production cluster" (type 5), Crusoe "the industry's first vertically-integrated AI infrastructure provider" (type 10), Lambda "the first broadly syndicated, investment-grade-rated term loan B completed by a private neocloud" (type 10), CoreWeave "only ... three consecutive" (type 10). Rules for Nebius:
- Use "first" only when a partner or third party states it in writing (a partner press release, an analyst note), and link that source.
- State the qualifier plainly and early; never stack more than one qualifier to make the claim true.
- Date it ("as of [date]"). "First" decays; set a review date.
- Prefer the capability and the customer outcome over the ordinal. "Available today on [product]" usually does the work.
- Never convert a shared distinction into "only". ClusterMAX 3.0 has two Platinum providers; say "rated Platinum", not "the only".

## 6. Voice rules

**Do**
- Lead with what the reader can now do. "Build once. Launch everywhere." (Microsoft PlayFab)
- Address anxiety first when something changes: "If you've built something on Replicate, it'll keep running just like it does now."
- Respect the reader's time: "If you're just using public models, you can stop reading right now." (Replicate)
- Use the audience's craft vocabulary: "This is a major shift: instead of describing an entire scene in one paragraph, you can now direct it shot-by-shot." (fal)
- Use one rhetorical reversal, at most: "The question isn't whether you can afford to build cross-platform. It's whether you can afford not to." (Microsoft PlayFab)
- Concede the counterpoint when positioning: "We know that one size doesn't fit all." (Google Next '26)

**Don't**
- Don't stack adjectives. Azure's GA post uses "unprecedented" and "unmatched" as filler: "Deploy trillion-parameter models with unprecedented throughput."
- Don't tease unannounced generations: "Trainium4 is being designed to support NVIDIA NVLink Fusion high-speed chip interconnect technology." (AWS)
- Don't use grand historical framing for product news (see Lambda press release, type 10).
- Don't use emoji section heads for enterprise M&E audiences (Together "🎮 Media Generation in Gaming").
- Don't bloat a funding launch with every investor in the headline (fal Series D, type 10).

## 7. CTA patterns

**What competitors pair with launch posts:**
- Try it now (self-serve): "Try it on Vertex AI Media Studio"; fal playground links; Together "Try now, Browse all".
- Dual CTA, customer plus talent (funding posts): "If you're building serious AI products in production, we'd love to work with you. If you want to build the infrastructure this whole category will run on, come join us." (Baseten)
- Event meeting request: "To request a meeting email us at sales@conductortech.com" (CoreWeave NAB).
- Preview access plus community: "request preview access; visit the Xbox Lobby Lounge; Discord office hours" (Microsoft PlayFab).
- Follow for updates: "Stay tuned to our Youtube, Reddit, blog, Twitter, or Discord" (fal). Weak as a primary CTA.

**Nebius CTA set (Copy Kit, section 8) that fits launches:**
- Hardware or product GA: **Plan capacity for your next training run.**
- Inference or serving launch: **Evaluate your model-serving deployment.**
- Vertical or event launch: **Benchmark your game AI or media workload.**
- Controls or security launch: **Review your IP and data-protection requirements.**
- Closing copy: "Start with one model or production workload. Define the performance, cost and control requirements, then evaluate Nebius against them."

## 8. Excerpt bank

> Customers including Anthropic, Karakuri, Metagenomi, NetoAI, Ricoh, and Splash Music are reducing training and inference costs by up to 50% with Trainium, while Decart is achieving 4x faster inference for real-time generative video at half the cost of GPUs

AWS, Trainium3 UltraServers now available, https://www.aboutamazon.com/news/aws/trainium-3-ultraserver-faster-ai-training-lower-cost
Why it works: a customer roll-call carries the number, and a gen-video customer owns the most specific claim.

> Up to 1,440 petaflops (PFLOPS) of FP4 Tensor Core performance. (1.5x ND GB200 v6)

Microsoft Azure, Azure ND GB300 v6 now Generally Available, https://techcommunity.microsoft.com/blog/azurehighperformancecomputingblog/azure-nd-gb300-v6-now-generally-available---hyper-optimized-for-generative-and-a/4469475
Why it works: the baseline sits next to the spec, so the reader never has to hunt for it.

> Stay tuned for more updates and performance benchmarks as Azure expands production deployment of NVIDIA GB300 NVL72 globally.

Microsoft Azure, first large scale cluster with NVIDIA GB300 NVL72, https://azure.microsoft.com/en-us/blog/microsoft-azure-delivers-the-first-large-scale-cluster-with-nvidia-gb300-nvl72-for-openai-workloads/
Why it works: sets up the benchmark post as the next beat of a planned sequence.

> This is a major shift: instead of describing an entire scene in one paragraph, you can now direct it shot-by-shot.

fal, Kling 3.0 is now available on fal, https://blog.fal.ai/kling-3-0-is-now-available-on-fal/
Why it works: describes a model capability in the director's language, not the ML engineer's.

> We know that one size doesn't fit all. Different customers have different workloads, different requirements, and different use cases. So, we also partner deeply with NVIDIA

Google Cloud, What's next in Google AI infrastructure, https://cloud.google.com/blog/products/compute/ai-infrastructure-at-next26
Why it works: concedes the obvious objection before it is raised, which reads as confidence.

> Veo 3.1 Lite: This is our most cost-effective model, empowering businesses to build high-volume video applications and rapidly iterate and scale.

Google Cloud, Introducing Veo 3.1 Lite, https://cloud.google.com/blog/products/ai-machine-learning/veo-3-1-lite-and-a-new-veo-upscaling-capability-on-vertex-ai
Why it works: a tier described by the workload it fits, not by its spec.

> The API isn't changing. The models you're using today will keep working. If you've built something on Replicate, it'll keep running just like it does now.

Replicate, Replicate is joining Cloudflare, https://replicate.com/blog/replicate-cloudflare
Why it works: answers the customer's first question in the second paragraph.

> If you're just using public models, you can stop reading right now. We're rolling out the new prices over the course of the month. Enjoy your lower bill. 🍹

Replicate, We're cutting our prices in half, https://replicate.com/blog/cutting-prices-in-half
Why it works: segments the audience inside the post and lets most readers leave early. (Keep the move, drop the emoji.)

> If you're already using Together AI for text inference, adding image and video generation works the same way. Same authentication, same SDKs, same billing dashboard.

Together AI, 40+ new image and video models, https://www.together.ai/blog/40-new-image-and-video-models
Why it works: an expansion story told as "nothing new to learn", which is additive by design.

> Creative, marketing, and branding teams are challenged by AI asset creation because of the myriad of rapidly changing models, insecure workflows (often using 3rd party websites requiring uploading of critical IP and brand assets) and lack of integration with asset management systems.

CoreWeave, Lights. Camera. Inference., https://www.coreweave.com/blog/lights-camera-inference-coreweave-powers-the-next-act-of-ai-creation
Why it works: frames the launch around IP security for creative teams, the M&E buyer's real worry.

> The question isn't whether you can afford to build cross-platform. It's whether you can afford not to.

Microsoft, GDC 2026: Introducing Foundation Mode for PlayFab, https://developer.microsoft.com/en-us/games/articles/2026/03/gdc-2026-introducing-foundation-mode-for-playfab/
Why it works: one reversal line, placed once, for a gaming audience.

> Together, Conductor and CoreWeave are able to meet VFX studios where they are -- whether they need burst rendering or a unique cloud-based solution -- and deliver fast and reliable rendering at scale.

CoreWeave, CoreWeave acquires Conductor Technologies, https://www.coreweave.com/blog/improving-end-to-end-vfx-studio-solutions-in-the-cloud-coreweave-acquires-conductor-technologies
Why it works: "meet studios where they are" plus burst is the additive frame Nebius wants.

> With decades of experience supporting game studios, broadcasters, and AI platforms, Vultr delivers infrastructure that fits into existing workflows.

Vultr, The Cloud Built for Creative Workloads in M&E, https://blogs.vultr.com/vultr-media-and-entertainment-cloud-solutions
Why it works: "fits into existing workflows" is additive positioning in one clause.

## 9. Anti-patterns observed

- **Qualifier-stacked "first" claims.** "Microsoft delivers the first at-scale production cluster with more than 4,600 NVIDIA GB300 NVL72" (Azure). The claim needs "at-scale", "production" and "for OpenAI workloads" to hold.
- **Unsourced time or scale superlatives.** "The massive scale clusters with Blackwell Ultra GPUs will enable model training in weeks instead of months" (Azure); "In fact, it will deliver 10X the performance of the world's fastest supercomputer today" (Microsoft Fairwater).
- **Rip-and-replace multipliers.** "CoreWeave specializes in building cloud solutions for compute-intensive use cases that are up to 35X faster and 80% less expensive than legacy cloud providers." and "operating at costs up to 34% below AWS" (CoreWeave).
- **Roadmap teasing.** "Trainium4 is being designed to support NVIDIA NVLink Fusion" (AWS). It dates the post and invites comparison with a product nobody can buy.
- **Filler adjectives in GA posts.** "unprecedented throughput" (Azure GA).
- **"Up to" with no baseline.** "reducing training and inference costs by up to 50%" (AWS) names customers but not the comparison.
- **Unsourced category superlatives.** "a new **state-of-the-art** generation stack" (fal).
- **Puns and emoji heads** for enterprise audiences (Together emoji section heads).
- **Volume as proof.** "260 things we announced" works for Google's scale; a small company should list five things that matter.

## 10. Nebius rules for this asset

**Adapting the skeleton**
- Lead every launch with the workload it serves (training, batch, serving), not the SKU. The framework's section 1 ("Training and production need different operating models") is the "why the workload changed" source.
- Position every launch as additive: "Add Nebius for your next model or production workload. Build alongside the infrastructure you already use." (Copy Kit, section 6). Never frame a launch as a reason to move off an incumbent.
- Day-0 model posts: do not compete with fal or Replicate on catalog volume. Use day-0 only where Token Factory actually supports the model on day 0 (framework, Managed Inference row), and pair it with a reproducible endpoint or benchmark rather than adjectives. Token Factory support is model-specific; do not imply it covers every media model (Copy Kit, section 4).
- Hardware GA posts: follow the Azure sequence (announcement, benchmark with replication, GA recap). Put the verified benchmark in its own post (Playbook 07) and link it.
- Event launches (NAB, IBC, GDC, SIGGRAPH): use the audience headline from the Copy Kit section 5. Gaming leads. Do not borrow CoreWeave's industry-citizenship block unless Nebius holds the membership. Nebius does not hold TPN Gold Shield; never imply equivalence.

**Which framework inputs usually feed it**
- Pillars: Build faster (GA and product launches), Scale with confidence (capacity, reliability, pricing launches), Own your intelligence (controls, regions, security launches).
- Evidence: one scoped customer reference from the Copy Kit section 7 table, for example Recraft V4 (archived register E3) for a Blackwell launch, Higgsfield (E1) for a training launch, Chatfuel (E8) for a Token Factory launch. Keep each customer's usage note.
- Third-party proof: ClusterMAX 3.0 Platinum (link nebius.com/blog/posts/nebius-platinum-clustermax-3-0), verified MLPerf results with entry-ID footnotes.

**Copy Kit guardrails that bite on launch posts**
- No universal cost, uptime, latency, capacity or egress advantage.
- Keep roadmap features out of available-capability copy (Sources and Claim Notes, Product scope).
- Serverless Endpoints are not automatically scale-to-zero.

**How Nebius's own recent posts compare (Nebius Blog Corpus, last 3 months)**
- Strong on the benchmark beat: the MLPerf Inference v6.1 post (2026-09-16) opens with "Independently verified results carry more weight than any performance claims we at Nebius could make" and footnotes each result; the WEKA shared KV cache post (2026-09-24) has a "What the benchmark held constant" section. Both match the best competitor practice.
- The ClusterMAX post (2026-09-23) lets the analyst carry the claim in quotes, which is the fal and Crusoe pattern.
- The Groq 3 LPX post (2026-08-24) uses "First AI Cloud to Adopt" in the headline. Under this playbook, a "first" headline should link the partner's own statement of it and carry a date.
- Gap: none of the recent launch posts is M&E-framed. There is room for event-timed M&E launches that reuse these platform proofs.

**Illustrative Nebius outline (hardware GA, M&E framing)**
1. Headline: [GPU or service] is now available on Nebius for [media-model training / serving]
2. Dek: Train and serve proprietary media models. Combine high-performance infrastructure with hands-on engineering and control over your model stack. (Copy Kit, Model makers)
3. Key takeaways: Available today in [regions, status, date]. [Verified benchmark result, MLPerf entry ID]. Start with one training run or production workload.
4. Why the workload changed: Long training runs, repeated batch jobs and continuous inference place different demands on compute, networking and storage. (framework, section 1)
5. What's new: Train and adapt models. / Move workflows into production. / Resolve bottlenecks. / Use familiar tools. (Copy Kit, Build faster capability blocks)
6. Proof: Recraft moved training and inference workloads to HGX B200 with minimal migration code changes and hands-on engineering support. (Copy Kit, Recraft V4). Nebius is rated Platinum in SemiAnalysis ClusterMAX 3.0 [link].
7. Getting started: [3 steps from docs].
8. What's next: [dated benchmark post].
9. CTA: Plan capacity for your next training run.

## 11. Skill spec hooks

**Inputs the skill must collect before drafting**
- Sub-type (A day-0 model, B hardware or product GA, C vertical or event, D company news, E change notice).
- Exact product or model name, status (preview or GA), regions, date of availability.
- The one verified proof point, its source, and its footnote (MLPerf entry ID, analyst link, customer story URL).
- Target audience from the Copy Kit section 5 list.
- Any customer quote with written permission, and the customer's usage note from the Copy Kit.
- Partner quote (NVIDIA or model lab) if available, with approval.
- For "first" or "only" claims: the partner's or third party's written source, and the date.
- Getting-started docs link and the matching Copy Kit CTA.
- For change notices: what is not changing, and who can stop reading.
- Planned follow-up posts in the launch sequence, with dates.

**Lint checklist**
- Headline is 6 to 14 words and names the product or model.
- No em-dash (U+2014) anywhere.
- Key takeaways box present, with exactly 3 bullets, for sub-types A to C.
- First 120 words describe the workload or customer problem before any SKU name appears (sub-types B and C).
- Every metric has a baseline in the same sentence and a source link or evidence ID.
- Every "first" or "only" has a linked third-party or partner source and an "as of" date; zero instances of "only Platinum" or "the only" applied to ClusterMAX.
- No word from the banned-filler list: unprecedented, unmatched, revolutionary, world's fastest, state-of-the-art, game-changing.
- No roadmap feature described as available; no unannounced product named.
- No rip-and-replace language: "migrate off", "replace your", "vs AWS", "below [hyperscaler]", "legacy cloud".
- Status (preview or GA), regions and date are stated.
- Primary CTA is from the Copy Kit section 8 set; at most one secondary CTA.
- No customer named without a Copy Kit entry or recorded permission;
- No TPN equivalence claim.
- Day-0 posts: each capability claim is followed by a runnable link (endpoint, playground, docs).
