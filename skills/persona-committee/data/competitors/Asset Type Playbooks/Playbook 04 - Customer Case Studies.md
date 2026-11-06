---
title: Playbook - Customer Case Studies
asset_types: [04]
created: 2026-09-28
status: draft for approval
evidence_base: 40 type-04 entries across 13 companies (AWS, Google Cloud, Azure, OCI, fal, Baseten, Together AI, CoreWeave, Lambda, Crusoe, DigitalOcean, Vultr, OVHcloud), plus 1 type-07 production story (Crusoe, Monks x Boomtown) used for its case-study structure
---

# Playbook - Customer Case Studies

## 1. Job of this asset

A customer case study is read by the AI Builder who is shortlisting providers and by the Enterprise AI Leader who has to defend the choice. It sits at consideration to decision, and it is reused by sellers in follow-ups, decks and battlecards. It must make one thing believable: a team like mine ran a workload like mine on this provider, and a specific, measured thing got better against a baseline I recognize. Everything else (quotes, architecture, logos) exists to make that one result credible and portable.

## 2. What the market does, by tier

**Specialist GPU clouds (CoreWeave, Lambda, Crusoe)**
- Crusoe runs the deepest M&E set: a "Media and entertainment" category in its hub (Linum text-to-video), plus world models (Odyssey), voice (Cartesia) and an agency production pipeline (Monks x Boomtown). Every hub card leads with a number, and stories carry 1 to 4 stat tiles, founder quotes and a candid "engineers in the loop" section.
- Lambda tells gen-media stories (Pika, Meshy, fal) around flexibility, optionality and Slack support rather than performance. It exposes a "Video Generation" filter on its index. Pika is the clearest additive story in the whole set: Lambda as "an additional partner to help them fill gaps beyond their multi-year contracts."
- CoreWeave is logo-first: a featured three-stat card (Cohere), video stories and a quote wall. The only M&E presence is a Runway quote and there is no M&E filter. That is a gap.
- M&E variant: video-model training stories hinge on networking, egress and data volume ("Video data is orders of magnitude larger than text"); voice stories hinge on latency; production stories hinge on cost per asset and turnaround.

**Inference platforms (fal, Baseten, Together AI)**
- The most disciplined template in the market: 3 to 4 stat tiles, an Industry / Use Case / Results sidebar, then Challenge, Solution, Results, founder quotes, What's next. fal and Together add a Before / Why / After arc.
- Metrics are usually measured against the customer's own prior baseline (fal Layer "vs self-managed GPUs"), not a named rival.
- Together's Hedra and Runware stories are the best video-model and gen-media API stories in the set. Runware is explicitly hybrid (its own engine plus Together for burst). Hedra describes "a strong base commit ... [plus the] ability to incrementally flex up".
- Baseten sells cost avoided as proof ("0 / hires for ML or AI infra", "940 / GPUs retired across 18 zones") and viral-launch war stories (Riffusion).
- M&E variant: gaming (fal Layer, 300+ studios), image and video APIs (Poe, Runware, Hedra), voice and TTS (Speechify, Cartesia), creator-video transcription (Patreon), music (Riffusion).

**Hyperscalers (AWS, Google Cloud, Azure, OCI)**
- AWS uses a fixed Challenge / Opportunity / Solution / Outcome template with a three-number benefits band (Splash Music). It pairs an infra metric with an audience metric ("30,000+ music creations and >730 million streams").
- Google tells the technical causal chain best (Lightricks: TPU memory, then more frames per chip, then better motion consistency) and runs culture-level features (Sphere, The Wizard of Oz) with rights-holder language.
- Azure's gen-media proof (Galleri5, Pixel Lab/Coldplay) is narrative and celebrity-led with no infrastructure metrics. The Dev to Dev Q&A format is its strongest device.
- OCI publishes micro-stories: logo, founder quote, video, one paragraph (Suno, Twelve Labs). Its AI ISVs roster is dense with generative-media names (Suno, Luma, Hedra, Twelve Labs, Gemelo.ai, Inworld). Metrics often sit in the customer's mouth and are hedged ("I would say we gained 5X to 10X").

**General clouds (DigitalOcean, Vultr, OVHcloud)**
- DigitalOcean (ACE Studio) and Vultr (Music AI, Marketing Architects) run short problem-solution-result stories with before/after latency or throughput. DigitalOcean adds a results disclaimer footnote.
- OVHcloud's M&E proof is stale (Yepic.ai, circa 2022) or non-AI (Ekohe for FIFA World Cup host broadcasting), carried by marquee event names.

## 3. The winning skeleton

Target total: 900 to 1,400 words for a full story; 150 to 250 words for a micro-story or index card.

1. **Outcome headline** (8 to 14 words). "How [Customer] [did measurable thing] with Nebius" or metric-first. Modeled on fal Layer, Together Hedra, Crusoe Linum.
2. **Stat tiles** (3 to 4 tiles, each 2 to 8 words). Formula in section 5. Modeled on fal Layer (four tiles), Together Hedra (three), Baseten Gamma (three).
3. **Sidebar** (4 fields): Customer / Industry (M&E sub-vertical) / Workload / Nebius products used. Modeled on fal "Industry / Use Case / Results" and Together "Client / products / segment / industry".
4. **Summary** (40 to 70 words, three sentences): who they are, what they needed, what changed. Modeled on Together's "Summary" block.
5. **About the customer** (60 to 100 words), leading with the creative mission, not the GPUs. Modeled on AWS Splash ("a new music format") and Crusoe Linum ("make animated filmmaking accessible").
6. **Why this workload is hard** (50 to 90 words). One sentence that educates and justifies at once. Modeled on Crusoe Linum ("Generating just five seconds of 720p video requires processing roughly 110K tokens"), AWS TwelveLabs ("Video is the most complex form of unstructured data"), OCI Twelve Labs.
7. **Challenge** (100 to 180 words, 2 to 3 bolded problem labels). Modeled on Together Runware ("Model volatility, Generational GPU shifts, Mixed scaling patterns") and Together Hedra.
8. **Solution** (150 to 250 words): what ran where, with named products and GPUs, and the co-engineering moment. Include the right-GPU-per-tier story where it applies (AWS TwelveLabs: L40S for volume, H100 for heavy work). Modeled on Together Hedra and Crusoe Linum.
9. **Results** (80 to 150 words, 3 to 5 bullets). Each bullet: metric, baseline, scope. Modeled on AWS Splash and DigitalOcean ACE Studio.
10. **What did not go to plan** (40 to 100 words). The honesty section. Modeled on Crusoe Monks x Boomtown ("A small subset of names, under 1%...") and Crusoe Cartesia ("When Cartesia needed SLURM and Crusoe didn't yet have the in-house expertise...").
11. **Quotes** (2 to 4, from at least two functions: engineering plus finance, ops or brand). Modeled on Lambda Pika (Head of Finance and Operations, Head of Brand and Content, Founding Engineer).
12. **What's next / Looking ahead** (30 to 60 words), ideally with an expansion signal ("tripled its footprint"). Modeled on Crusoe Cartesia.
13. **Disclaimer footnote** (1 line). Modeled on DigitalOcean ACE Studio.
14. **CTA block** (1 primary, 1 secondary) plus related stories tagged by M&E workload. Modeled on Crusoe hub tagging and fal "All Customer Cases, Contact Sales".

**Format variants**
- **Micro-story** (OCI Suno, Twelve Labs): logo, one quote with one verified metric, 2-minute video, one paragraph. Use for fast publishing, but add the metric OCI leaves out.
- **Dev to Dev Q&A** (Azure Pixel Lab): 3 engineers explain the pipeline in their own words. Best for AI-native studios and model makers.
- **Production story** (Crusoe Monks x Boomtown): number-led H1, "By the numbers" table, "Before vs. after" table, cost per asset, GPU-hours, what failed. Best for agencies, live events, advertising.
- **Viral-launch war story** (Baseten Riffusion): timeline, peak RPS, cost per day. Best for consumer gen-media apps.
- **Anonymized story** (Lambda 90-day cluster): runs on process detail when the customer cannot be named.
- **Index card** (Together, Crusoe hubs): one metric, one outcome line, workload tag.

## 4. Headline and opening formulas

**F1. "How [Customer] [verb + outcome] with [Vendor]"**
> How Layer Accelerated Gaming Innovation with fal

fal, https://fal.ai/customer-case/layer-and-fal
> How Hedra Scales Viral AI Video Generation with 60% Cost Savings

Together AI, https://www.together.ai/customers/hedra

**F2. Mechanism, metric: then the story** (the causal headline)
> Better networking, 25% lower training costs: How Linum built a frontier video model on Crusoe

Crusoe, https://www.crusoe.ai/resources/customers/linum

**F3. Outcome-as-title with the metric in the verb**
> Reducing training time and costs by 50% using AWS Trainium with Splash Music

AWS, https://aws.amazon.com/solutions/case-studies/splash-music-case-study/
> Patreon saves nearly $600k/year in ML resources with Baseten

Baseten, https://www.baseten.co/resources/customers/patreon/

**F4. Number-led event headline** (production stories)
> 10,195 AI clips in one weekend, powered by clean energy

Crusoe, https://www.crusoe.ai/resources/blog/10195-ai-clips-in-one-weekend-powered-by-clean-energy
> Serving four million Riffusion requests in two days

Baseten, https://www.baseten.co/blog/serving-four-million-riffusion-requests-in-two-days/

**F5. "Why this workload is hard" opener**
> Video is the most complex form of unstructured data.

AWS, https://aws.amazon.com/solutions/case-studies/twelvelabs-case-study
> The unique challenge of training multimodal AI models is that they learn by watching many hours of video content, and thus require an incredible amount of compute resources.

OCI, https://www.oracle.com/customers/1482185690908-using-oci,-twelve-labs-trains-video-foundation-models-to-understand-videos-like-humans-do/

**F6. The additive opener** (the customer already has providers)
> Pika works with several cloud providers to get the computational power that they need, but they were looking for an additional partner to help them fill gaps beyond their multi-year contracts.

Lambda, https://lambda.ai/customer-stories/pika
> Runware adopted a hybrid strategy: the Sonic Inference Engine (Runware's low-latency execution layer) paired with Together AI for on-demand GPU capacity.

Together AI, https://www.together.ai/customers/runware

**F7. Customer-need summary sentence** (the dek)
> Hedra, the AI startup behind viral baby podcasts, needed infrastructure that could scale instantly to handle viral AI-video demand without ballooning costs or tying up engineers.

Together AI, https://www.together.ai/customers/hedra

**F8. Playful title, disciplined body** (use sparingly)
> How Gamma makes building presentations criminally fun

Baseten, https://www.baseten.co/resources/customers/how-gamma-makes-building-presentations-criminally-fun/

## 5. Proof rules

**The stat-tile formula**

`[number + unit] / [what it measures] [comparison word] [baseline]`

- Big line: the number with its unit or direction ("30% lower", "2x faster", "24hrs", "<120ms").
- Small line: the metric plus the baseline, in 4 to 9 words ("Infrastructure cost vs self-managed GPUs").
- Verbatim model set (fal Layer): "24hrs / New model deployments to studios after request", "2x faster / Inference speed compared to in-house clusters", "30% lower / Infrastructure cost vs self-managed GPUs", "300+ / Studios served across mobile and console gaming".
- Tile mix that works: one infra metric (speed, cost), one time metric (time to first run, POC length, turnaround), one customer-business or audience metric (users, streams, studios served). AWS Splash pairs "54%" training-cost reduction with ">730 million streams". Baseten Gamma pairs "80% / lower latency per image" with the inverted "0 / hires for ML or AI infra".
- Every tile maps to one sentence in the Results section that states its scope. A tile with no matching sentence fails lint.

**Proof hierarchy that recurs (strongest first)**
1. Named customer, metric, mechanism and baseline, with a before/after table (Crusoe Monks x Boomtown, Baseten Speechify's retired-infrastructure list).
2. Named customer stat tiles against the customer's own prior baseline (fal Layer, Together Hedra, DigitalOcean ACE Studio "from 2500ms to 500ms").
3. Named quotes from several functions (Lambda Pika) and operational anecdotes (Together Hedra: "20% cluster expansions completed within hours"; Lambda Meshy: support response "from half a day to an average of about 20 minutes").
4. Reflected proof: the customer's downstream customers or audience (fal Layer names Zynga, SciPlay, Huuuge Games, IGT; Vultr names Music AI's user base).
5. Hedged or unsourced "up to" metrics in the customer's mouth (OCI Twelve Labs "I would say we gained 5X to 10X"; OCI AI ISVs "up to 3X ... up to 8X lower cost"). Weakest; avoid as headline proof.

**How numbers are framed**
- Baseline: the customer's own previous setup is the safest and most additive baseline ("vs self-managed GPUs", "its familiar A100 baseline"). Avoid "vs other cloud providers" (OCI IN10) and "vs competitors" (Together Runware index card "5-10× / vs. competitors").
- Unit: pick the unit the buyer budgets in. Cost per video (Crusoe Monks "~$2.94 | ~$1.96"), cost per million characters (Baseten Speechify "44% / lower cost per million characters"), time to first playable (AWS Exists "less than 5 minutes").
- Counterfactual value: "burst vs provisioning for peak" (Crusoe Odyssey "Up to 4.4x lower infrastructure costs with burst capacity"). Adopt only with our own customer data.
- Share of traffic: fal Poe "50% / of Poe's image and video messages powered by fal" is multi-cloud-native proof.
- Scope line: state whether a number is a customer-platform number or a measured workload number. Our register already does this ("Customer-platform volume; not measured Nebius-only throughput").
- Footnote: "*Results based on specific customer configurations and may vary." (DigitalOcean ACE Studio).

**Credible vs inflated**
- Credible: odd, specific numbers (Crusoe "~226 GPU-hours", Baseten "76 ms p50 TTFB", "940 / GPUs retired across 18 zones"); honest about the modest gap before the scale argument (Crusoe Monks: "At first glance the cost difference appears modest"); a support story told through an outage ("It feels like you're working with actual human beings. That matters a lot, especially if something goes wrong.").
- Inflated: "world's first" claims that belong to nobody's verification (Azure Galleri5); unsourced "up to" multipliers (OCI AI ISVs); numbers that disagree across pages (fal Poe 40% vs 50%; Vultr Music AI 45M+ vs 65M; Crusoe CSAT 100% vs 99.7%); automated number rendering errors (AWS hub "one,000x").

## 6. Voice rules

**Do**
- Let the customer make the sharp claims. "If you're dealing with multimodal data, networking is the first thing you should look at." (Crusoe Linum, Sahil Chopra).
- Keep the informal, engineer-quotable line. "A researcher shipped SIMBA 3.0 vLLM into production by themselves." (Baseten Speechify). "If I have a cool idea, I need like 22 GPU assets for a week, I don't want to wait four days to go into a sales meeting" (Lambda fal).
- Name the creative mission and reassure on human craft. "Zhao emphasizes that this technology is a tool meant to supercharge creators rather than replace them" (DigitalOcean ACE Studio). "Not a line of new dialogue was added nor a note of new music was sung in enriching this classic for Sphere." (Google Sphere).
- Explain the technical causal chain in one sentence. "TPU's immense memory capacity enabled Lightricks to feed multiple video frames into a single chip, allowing the model to be trained on longer videos, which significantly enhanced motion consistency." (Google Lightricks).
- Show control in concrete terms. "down to the filesystem and SSH permissions" (Together Cartesia).
- Admit the gap, then the response. Crusoe Cartesia turns "didn't yet have the in-house expertise" into proof of responsiveness.

**Don't**
- Don't print anti-hyperscaler or anti-rival lines in our voice. "Viral video generation creates unique infrastructure demands that hyperscalers cannot meet:" (Together Hedra) and "Where traditional hyperscalers fell short" (Crusoe Odyssey) are off-limits for Nebius.
- Don't run puns in serious B2B assets ("Now, Suno's customers don't miss a beat.", OCI).
- Don't repeat the same quote inline and as a pull quote (Google Lightricks).
- Don't stack superlatives with no infra proof ("This is not just about faster production; it's about building the AI Operating System for Media and Marketing", Azure Galleri5).

## 7. CTA patterns

**Observed**
- Specialist clouds: "Talk to our team" plus "Download (PDF)" (Lambda); "Explore Crusoe Cloud; Contact sales" (Crusoe).
- Inference platforms: "All Customer Cases, Contact Sales" (fal); "Talk to an engineer" (Baseten); "Get Started now, Join the team (Kernels Lab)" (Together Hedra).
- Hyperscalers: services-used links (AWS), "Talk to sales" (OCI), "Get started for free" (Google).
- Production stories close with a mirror question: "Building a generative video pipeline of your own? Explore Crusoe Cloud, or talk to our team." (Crusoe Monks x Boomtown).

**Nebius CTA set (Copy Kit section 8), mapped to story type**
- Model-maker training story: **Plan capacity for your next training run.**
- Serving or inference story: **Evaluate your model-serving deployment.**
- Gaming or media workload with a measurable output: **Benchmark your game AI or media workload.**
- Content, studio or IP-sensitive story: **Review your IP and data-protection requirements.**
- Closing line under the CTA (approved): "Start with one model or production workload. Define the performance, cost and control requirements, then evaluate Nebius against them."
- Secondary: link to 2 to 3 related Nebius customer stories tagged by the same M&E workload.

## 8. Excerpt bank

> 24hrs / New model deployments to studios after request
> 2x faster / Inference speed compared to in-house clusters
> 30% lower / Infrastructure cost vs self-managed GPUs
> 300+ / Studios served across mobile and console gaming

fal, How Layer Accelerated Gaming Innovation with fal, https://fal.ai/customer-case/layer-and-fal
Why it works: the canonical four-tile set. Every baseline is the customer's own prior setup, and the fourth tile is reflected proof from game studios.

> Pika works with several cloud providers to get the computational power that they need, but they were looking for an additional partner to help them fill gaps beyond their multi-year contracts.

Lambda, Pika customer story, https://lambda.ai/customer-stories/pika
Why it works: the additive position in a competitor's own words. Nothing is displaced.

> "As a startup we prioritize optionality, and that was hard to find in some of the other players in the market" (Ashley McEnery, Head of Finance and Operations)

Lambda, Pika customer story, https://lambda.ai/customer-stories/pika
Why it works: a finance and operations buyer quoted in a gen-video story. Most competitors quote only engineers.

> "Having that fluidity of compute to be able to have a strong base commit that covers our daily usage but that ability to incrementally flex up with auto-scaling is something that very few providers can offer,"

Together AI, How Hedra Scales Viral AI Video Generation with 60% Cost Savings, https://www.together.ai/customers/hedra
Why it works: the reserved-plus-burst story, in the video-model maker's voice.

> A day-zero release can spike capacity 10x overnight, requiring immediate GPU access that custom hardware procurement can't match.

Together AI, How Runware Scales Generative Video & Image APIs with Together AI, https://www.together.ai/customers/runware
Why it works: names the M&E burst pattern precisely, and the solution keeps the customer's own engine in place.

> Generating just five seconds of 720p video requires processing roughly 110K tokens.

Crusoe, Linum customer story, https://www.crusoe.ai/resources/customers/linum
Why it works: one number explains why video-model training is an infrastructure problem.

> "It feels like you're working with actual human beings. That matters a lot, especially if something goes wrong."

Crusoe, Linum customer story, https://www.crusoe.ai/resources/customers/linum
Why it works: support proof told as a feeling during failure, more credible than an uptime percentage.

> | Cost per video | ~$2.94 | ~$1.96 |
> | Turnaround | 3+ weeks | 1–2 weeks |

Crusoe, 10,195 AI clips in one weekend (Monks x Boomtown), https://www.crusoe.ai/resources/blog/10195-ai-clips-in-one-weekend-powered-by-clean-energy
Why it works: the before-vs-after table in the unit a production buyer budgets in.

> A small subset of names, under 1%, mostly accented characters and unique spellings, needed image plates from an alternative image generation tool.

Crusoe, 10,195 AI clips in one weekend (Monks x Boomtown), https://www.crusoe.ai/resources/blog/10195-ai-clips-in-one-weekend-powered-by-clean-energy
Why it works: the "what failed" section. Admitting a small, specific failure makes every other number believable.

> When Cartesia needed SLURM and Crusoe didn't yet have the in-house expertise, Crusoe brought on a subject matter expert to build out a SLURM cluster

Crusoe, Cartesia customer story, https://www.crusoe.ai/resources/customers/cartesia
Why it works: the vendor admits its own gap and turns it into responsiveness proof.

> "Baseten collapsed a per-model tower of Terraform, Envoy, and Filestore into a single "truss push"."

Baseten, How Speechify makes audio the default with real-time text-to-speech, https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/
Why it works: a vivid engineer line that shows operational burden removed.

> TPU's immense memory capacity enabled Lightricks to feed multiple video frames into a single chip, allowing the model to be trained on longer videos, which significantly enhanced motion consistency.

Google Cloud, Lightricks' LTXV, https://cloud.google.com/customers/lightricks-ltxv
Why it works: hardware property, then model-quality outcome. The most persuasive chain for video-model builders.

> Benefits: "54%" reduction in training costs; "50%" reduction in training time; "30,000+" music creations and >730 million streams

AWS, Reducing training time and costs by 50% using AWS Trainium with Splash Music, https://aws.amazon.com/solutions/case-studies/splash-music-case-study/
Why it works: infra metrics paired with an audience metric, so the vendor sits inside a growth story.

> Zhao emphasizes that this technology is a tool meant to supercharge creators rather than replace them, as true inspiration and ideas still come from the human mind.

DigitalOcean, ACE Studio Achieves Real-Time AI Music Creation with DigitalOcean and AMD, https://www.digitalocean.com/customers/ace-studio
Why it works: the creative-labor reassurance M&E buyers look for, in the customer's voice.

> \*Results based on specific customer configurations and may vary.

DigitalOcean, ACE Studio, https://www.digitalocean.com/customers/ace-studio
Why it works: a one-line scope disclaimer. Cheap to add, and it protects every tile.

## 9. Anti-patterns observed

- **Displacement framing in the headline or challenge.** "Initial conversations with traditional hyperscaler cloud providers proved frustrating." (Crusoe Odyssey); "especially compared to traditional hyperscalers, which have been a nightmare for them." (DigitalOcean ACE Studio); "Splash also migrated 2 PB of data from another cloud provider" (AWS Splash). Nebius frames the move as added capacity alongside.
- **Swipes at a named or implied rival.** "We tried another neocloud and their NFS drives were so poorly configured that it never actually worked." (Crusoe Linum). Even in the customer's mouth, Nebius does not publish this.
- **Comparison against unnamed clouds.** "We are realizing 28 to 30 percent cost savings with Oracle compared to other cloud providers." (OCI IN10). No universal cost advantage (Copy Kit section 9).
- **Metric-free results.** Lambda Pika ("Named quotes from three functions. No hard metrics."), OCI Suno, Azure Galleri5. A case study with no measured outcome is a testimonial.
- **Soft or hedged headline numbers.** "I would say we gained 5X to 10X training efficiencies" (OCI Twelve Labs); "up to 8X lower cost than competing cloud services" (OCI AI ISVs).
- **Unverified "world's first" claims.** "the world's first fully AI-generated series" (Azure Galleri5).
- **Contradictory numbers across pages.** fal Poe (40% on homepage vs 50% on the story), Vultr Music AI (45M+ vs 65 million users), Crusoe CSAT (100% vs 99.7%).
- **Automated copy transforms on proof numbers.** "Training visual models with one,000x more data than largest LLMs" (AWS hub).
- **Stale proof left live.** OVHcloud Yepic.ai (circa 2022) is still its gen-video story.
- **Weak metrics promoted to headline.** "4,500 beta users" (AWS Exists).
- **Proof that belongs to the customer passed off as vendor proof.** Crusoe Cartesia's "<120ms" is the customer's product latency; Vultr lets Music AI's user count stand in for results. State the scope.

## 10. Nebius rules for this asset

**Adapting the skeleton**
- Every story is additive. The customer keeps its existing clouds, owned GPUs and model APIs; Nebius runs a defined training, batch or inference workload. Use F6 openers. Wubble (E6) runs with "integration with its GCP environment", which is the M&E register's clearest additive proof point. (Shopify, old E9, shows the same pattern but was removed from the current framework as non-M&E proof; do not use it in M&E assets.)
- Stat tiles come only from the customer stories in the current framework (section 7: Recraft, Higgsfield, Krisp, Wubble, Photoroom, Dubformer, Chatfuel; Archived IDs E1 to E8 may be used as shorthand; E9 to E16 are non-M&E and not allowed. Each tile carries the register's scope note in the Results sentence.
- The "Why this workload is hard" section is where Nebius earns technical credibility. Ground it in the framework's workload tables (section 4), not invented physics.
- The honesty section is mandatory for full stories. Recraft (E2) already carries the pattern: the gain came "after the specific corrections", which is a co-engineering story, not a hardware-only gain.
- Tag every story by M&E workload for the index: image-model training, video-model training, speech and audio, music, world-model serving, creative tools, localization, engagement.

**M&E variants**
- **Video, image and world-model makers** (Higgsfield E1, Recraft E2/E3, Photoroom E7): lead with the training or migration mechanism (fabric throughput, Blackwell migration, first run time). Pillar: Build faster. Value block: Engineering for the model's bottlenecks.
- **Audio, speech and music** (Krisp E5, Wubble E6, Dubformer E4): lead with baseline-relative training speed or scoped latency. Note the scope: Krisp's "final real-time models run on devices"; Wubble's TTFT "is not full-song generation time".
- **Game studios**: the register does not establish game-studio deployments or gaming moderation, matchmaking or QA outcomes (framework section 7; Copy Kit section 7). Do not write a gaming case study until one exists. Media-model stories may be pitched to gaming "by workload" only.
- **Content production, live events and advertising**: the current framework carries no cleared M&E production story on Nebius. Use the production-story format (by-the-numbers table, turnaround, parallel jobs, modeled on Crusoe's Monks post) only once a cleared customer exists; until then use [cleared production story] placeholders.
- **Engagement and social** (Chatfuel E8): "Not evidence that Meta itself runs this workload on Nebius."

**Guardrails from the Copy Kit (section 9)**
- Keep performance comparisons tied to their reported baseline. No universal cost, uptime, latency, capacity or egress advantage.
- Confirm customer-reference permission and current product/model support before publishing. Pending Higgsfield metrics and unvalidated Recraft user/latency figures remain outside approved copy.
- Customer numbers describe the reported deployment or customer platform; they are not general Nebius guarantees.
- Use published controls, not customer logos, to substantiate IP protection.
- Neutrality stays narrow: "a provider without a competing studio or proprietary media-model business." Never "no models" or "never compete".

**Illustrative Nebius outline (approved copy and placeholders only)**

- **H1:** How Recraft trained a 20B-parameter image model on Nebius
- **Stat tiles:**
  - "4x / fabric throughput after joint network and software corrections" (E2)
  - "~6x / faster training after the specific corrections" (E2)
  - "[third tile from evidence register, with baseline]"
- **Sidebar:** Customer: Recraft / Industry: Model makers (image generation) / Workload: foundational image-model training / Nebius: GPU infrastructure, Managed Kubernetes, engineering support
- **Summary:** Recraft trained a 20B-parameter image model on Nebius. Joint network and software corrections increased fabric throughput fourfold and training speed approximately sixfold. [One sentence on what the customer needed, from the published story.]
- **Why this workload is hard:** [one sentence on distributed image-model training bottlenecks, sourced from the published Recraft story]
- **Challenge:** [2 to 3 bolded problem labels from the customer interview]
- **Solution:** Work with Nebius engineers to resolve the network, data and software issues that slow training or serving. [Named NCCL/RDMA corrections as described in the published story.]
- **Results:** 3 bullets, each "metric, baseline, scope" from E2.
- **What did not go to plan:** [the first-run problem the corrections fixed, in the customer's words, with permission]
- **Quotes:** [engineering lead quote] + [business or finance lead quote]
- **Footnote:** Results describe the reported customer workload, not general Nebius guarantees.
- **CTA:** Plan capacity for your next training run. / Start with one model or production workload. Define the performance, cost and control requirements, then evaluate Nebius against them.

## 11. Skill spec hooks

**Inputs the future skill must collect before drafting**
- Customer name, publication permission status and approval owner.
- The framework customer story (and archived ID E1 to E8 if used) and its scope note for each metric.
- M&E sub-vertical and workload tag (model makers, gaming, content creation and distribution, advertising, live sports and events, social media, telecommunications).
- The customer's baseline for each metric (their prior setup, GPU generation or process).
- Nebius products and GPUs actually used (from the published story or the register row).
- Existing providers the customer keeps (for the additive frame).
- At least two quotes, from two functions, with approval.
- One candid "what did not go to plan" detail, cleared by the customer.
- Story format: full, micro-story, Dev to Dev Q&A, production story, war story, index card.
- Target CTA and funnel stage.

**Lint checklist**
- Headline is 14 words or fewer and contains the customer name and either a metric or a mechanism.
- 3 or 4 stat tiles; each tile has a number, a metric, and a baseline or scope word (vs, from, to, after, per).
- Every number in the asset maps to an evidence register ID; unmapped numbers fail.
- Every metric appears with its register scope note or an equivalent qualifier in the Results section.
- No "only", "first", "world's first", "best", "fastest" or "unmatched" in Nebius's own voice.
- No named or implied rival comparison ("hyperscalers", "other clouds", "another neocloud", "competitors") in Nebius's voice or in an approved quote without legal review.
- Contains an additive signal (existing provider or estate named, or "alongside").
- A "what did not go to plan" section exists in full-format stories.
- Quotes come from at least two roles.
- No gaming deployment claim unless a register row supports it.
- Neutrality wording matches the Copy Kit sentence exactly.
- Disclaimer footnote present.
- CTA is from the Copy Kit section 8 set.
- No em-dash (U+2014) anywhere.
- No "up to" without a stated baseline and source.
- Numbers identical to every other live Nebius asset that cites the same customer.
