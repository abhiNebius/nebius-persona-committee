---
title: Excerpts - Inference Platforms (fal, Replicate, Baseten, Together AI)
created: 2026-09-28
tier: Inference platform
companies: [fal, Replicate, Baseten, Together AI]
---

# Excerpts - Inference Platforms (fal, Replicate, Baseten, Together AI)

Note: [em-dash normalized] Where a verbatim quote contained an em-dash, it has been replaced with " -- ". All other characters in quote blocks are copied from fetched pages. Raw scrapes are saved in the session scratchpad under `raw/inference/` (not persisted to the vault).

Collection method: Firecrawl scrape (markdown) for fal and Replicate pages, and a direct HTML fetch converted to text for Baseten, Together AI and several Replicate posts after Firecrawl hit its shared rate limit. About 60 pages fetched, including blog and customer index pages used for discovery; 58 are written up as entries below. Dates come from the page itself, from page metadata, or are marked "observed 2026-09-28".

## Group summary

- **fal owns the "generative media" category name and defends it everywhere.** The hero reads "Generative media platform for developers." It runs a named conference (GenMedia Conference, with Taika Waititi, Amazon MGM Studios and JioStar speaking in 2026), co-publishes a "State of Generative Media" report with Artificial Analysis, and puts "real-time generative media" into every press release boilerplate. It is the most M&E-literate of the four and the one to study most closely.
- **The proof comes in a set order:** developer count, then enterprise logos, then named CEO quotes, then one speed chart. fal says "Trusted by over 1,500,000 developers" on the homepage and "2.5 million developers" in its May 2026 AWS release. Then come quotes from the CEOs of Canva, Perplexity and Quora. The only benchmark on the homepage is a three-bar chart (fal 2.5s vs. unnamed "alternative 1" and "alternative 2" at 4.9s).
- **Day-0 model availability is the main content engine for fal, Replicate and Together.** fal's blog is mostly "X is now available on fal" posts ("exclusively on fal on day 0" for Kling 2.6 and Kling O1). Replicate turns launches into how-to-prompt guides. Together turns them into SEO model pages with a cURL snippet and a "99.9% SLA" line.
- **Case studies follow one formula:** three or four big stat tiles at the top, then challenge, solution and results, then two founder quotes. The stats are specific and customer-attributed. Examples: Layer (gaming) "24hrs", "2x faster", "30% lower", "300+ studios". Hedra "60% cost savings", "3x faster inference on Blackwell", "300x GPU usage growth". Gamma "0 hires for ML or AI infra", "3+ million images generated per day". Speechify "940 GPUs retired across 18 zones".
- **"You don't want to manage GPUs" is the core emotional promise, and the story is always a small team beating bigger rivals.** Layer's quote is "We don't want to manage GPUs." Gamma's is "we haven't made a single hire for either." Hedra says "We probably save one to two platform engineers." The buyer they have in mind is a lean, product-led AI-native startup, not a studio CTO.
- **Baseten and Together sell the engineers as well as the platform:** forward-deployed engineers (Baseten FDEs), a named "Kernels Lab" led by FlashAttention co-creator Dan Fu, and a Chief Scientist, Tri Dao. Together's line is that "The same people who published that research are the ones running the production systems." Research credibility is the moat they market.
- **Fundraise announcements work as marketing, and the growth multiple is the headline metric.** Baseten: "revenue has grown 20x, and inference volume has grown 40x" (Series F, $1.5B). fal: "more than doubled its run-rate in four months" (Series D, $140M). Together: "$800M Series C" plus "over 500 MW of compute capacity." NVIDIA is named as an investor by all three.
- **Pricing is public and priced per output.** fal quotes video per second (Veo 3 at "$0.4" a second) and images per megapixel, with an "Output per $1" column. Replicate bills "by the time they take to run" or per output image. Together lists "Price per video" (Seedance 2.5 at "$0.115"). All three also publish GPU per-hour prices, and fal pairs a list price with an "As low as" price (H100 "$4.50/h" list, "$1.89/h" as low as).
- **They define themselves against hyperscalers and closed APIs.** Together's Hedra story says "Viral video generation creates unique infrastructure demands that hyperscalers cannot meet." Its Washington Post story lists "Hyperscalers: Limited large GPU availability, higher inference costs." Baseten says "generate media at a fraction of the cost of closed APIs." fal, by contrast, announced AWS as its "preferred cloud provider" (May 2026). So the leading gen-media platform is now co-marketing with a hyperscaler, and AWS's GM of Media, Entertainment, Games and Sports is quoted in the release.
- **M&E specifics:** fal has a gaming case study (Layer, 300+ studios including Zynga), names Amazon MGM Studios, Canva and Adobe as production customers, publishes film-pipeline tutorials (a 3D-blockout-to-photoreal action short), and uses Film, Marketing and Creative tools as the use-case rows on its video page. Together pitches "Media Generation in Gaming" and "Dynamic Advertising Creative" and runs Hedra, Runware and Washington Post stories. Baseten's M&E proof is adjacent (Gamma, Speechify, Patreon, Riffusion) and it lists "Dubbing" as a TTS use case. Replicate has no vertical pages. It markets through community, prompting guides and hackathons.

---

## fal

### Positioning in one line (their own words, verbatim tagline + URL)
> Generative media platform for developers.

https://fal.ai/ (observed 2026-09-28). Press boilerplate: "fal is the leading platform for real-time generative media, offering cutting-edge inference solutions for AI-powered video, image, 3D, and audio applications."

### Entry: 1 Homepage / hero | fal.ai homepage
- URL: https://fal.ai/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness to developer adoption
- Structure: 1. Promo bar pushing a newly launched model ("Try H3 Max Director") 2. Hero headline, subhead, two CTAs 3. Developer-count trust line 4. "Enterprise Scale" model-gallery block with live model thumbnails 5. "Build, deploy, train." three product pillars (Model APIs, Serverless, Compute), each with a "Use it for" bullet list 6. "Why choose fal?" with a speed bar chart (fal vs. two unnamed alternatives) 7. Code snippet ("Bring your own model") 8. GPU price teaser 9. "Built for enterprise scale" compliance row 10. Rotating CEO testimonial carousel 11. Closing CTA band
- Verbatim excerpts:
  > Generative media platform for developers.
  > The world's best generative image, video, and audio models, all in one place. Develop and fine-tune models with serverless GPUs and on-demand clusters.
  > Trusted by over1,500,000 developers and leading companies.
  > The world's largest generative media model gallery
  > Choose from1,000+ production readyimage, video, audio and 3D models.
  > Explore a rich library of models for image, video, voice, and code generation. All accessible with a simple API. No fine-tuning or setup needed -- just call and go.
  > Run inference at lightning speed with fal's globally distributed serverless engine. No GPUs to configure, no cold starts, no autoscaler setup.
  > Fastest inference engine for diffusion models
  > fal Inference Engine™ is up to 10x faster. Scale from prototype to 100M+ daily inference calls -- with 99.99% uptime and zero headaches.
  > H100s, H200s, B200s starting at $1.89
  > Forward Deployed Generative Media Experts
  > "fal currently powers 40% of Poe's official image and video generation bots." (Adam D'Angelo, CEO of Quora)
  > "I believe the future of image and video search is AI-driven. fal is our trusted infrastructure partner as we scale Perplexity's generative media efforts." (Aravind Srinivas, CEO of Perplexity)
  > Build with the fastest inference platform on the planet
  > CTAs: "Get started" / "Contact Sales"
- Proof devices: developer count, model count, "up to 10x faster" claim with a bar chart against unnamed competitors (flux[dev] 2.5s vs 4.9s), 99.99% uptime, SOC 2, named CEO quotes (Canva, Perplexity, Quora)
- CTA(s): Get started (self-serve login), Contact Sales, Explore models, See pricing
- Voice notes: short declaratives, loose with superlatives ("fastest ... on the planet"), speaks to developers directly in second person, numbers everywhere. The copy reads fast.
- Borrow / avoid for Nebius: Borrow the three-pillar "Build, deploy, train" structure that maps products to lifecycle stages. Avoid unnamed "alternative 1/2" benchmark bars and "fastest on the planet" superlatives we cannot source.

### Entry: 11 Pricing page | fal pricing
- URL: https://fal.ai/pricing
- Date: observed 2026-09-28
- Audience / funnel stage: consideration to decision
- Structure: 1. Hero "Fast, reliable, and cost-efficient." 2. GPU table with "List Price" and "As low as" columns 3. Video model table priced per second or per video with an "Output per $1" column 4. Image model table normalized to 1MP 5. Footnotes explaining normalization 6. Enterprise contact form
- Verbatim excerpts:
  > Fast, reliable, and cost-efficient.
  > fal adapts to your usage, ensuring you only pay for the computing power you consume. It's cost-effective scalability at its best.
  > Deploy your own app on our competitively priced GPU fleet, as low as $1.89/hr for H100.
  > | B300 | 288GB | $8.50/h | $4.49/h |
  > | H100 | 80GB | $4.50/h | $1.89/h |
  > Video models are billed by output unit -- per second or per video -- depending on the model.
  > | Veo 3 | second | $0.4 | 3seconds |
  > | Wan 2.5 | second | $0.05 | 20seconds |
  > \* For a fair comparison, we've normalized these values to show approximate output per $1.
  > Image models are billed by either image count or output size in megapixels (MP). All pricing here is normalized to 1MP to allow simple comparison.
  > Ready to transform your enterprise with AI?
- Proof devices: transparent list vs. "as low as" pricing, "Output per $1" normalization
- CTA(s): Start Building, Contact Sales
- Voice notes: plain and tabular, with a slightly salesy hero line. The "output per $1" framing converts price into creative output units (seconds of video, number of images).
- Borrow / avoid for Nebius: Borrow "output per $1" as a way to express cost in creative units (seconds of video, images) instead of GPU-hours for M&E buyers. Avoid the gap between list and "as low as" pricing, which invites a negotiation conversation.

### Entry: 2 Product or solution page | AI Video Models
- URL: https://fal.ai/video
- Date: observed 2026-09-28
- Audience / funnel stage: consideration, developer adoption
- Structure: 1. Hero "AI Video Models / Production-ready video generation APIs" 2. Model comparison grid (H3 Max, Wan 3.0, Kling V3 4K, Veo 3.1, FLUX 3, PixVerse C1) 3. Three-step "From an idea to a production video" 4. Example gallery showing each full prompt with a "Customize it" link 5. "What can you build" use cases: Film and storytelling / Marketing / Creative tools 6. Video utilities (trim, scale, blend) 7. FAQ
- Verbatim excerpts:
  > Production-ready video generation APIs
  > Build with the latest AI video models on fal. Generate production-ready video from text, images, and references through fast, scalable APIs.
  > Choose the right video model for your workflow
  > fal's H3 Max is a post-trained variant of MiniMax H3, tuned for stronger prompt adherence and better aesthetics while co-optimized with our custom inference stack for higher throughput with no compromises on output quality
  > 01Choose a workflow ... 02Direct the generation ... 03Integrate the API
  > Film and storytelling / Turn concepts into moving scenes / Generate cinematic shots, storyboards, and visual sequences from scripts, prompts, and reference frames.
  > Marketing / Produce campaign video faster / Create social clips, product videos, and localized campaign variations without managing model infrastructure.
  > Generate and transform video without managing model infrastructure.
- Proof devices: live model catalog, full prompts shown in the open, a fal-post-trained model as a hero asset
- CTA(s): Explore video models, Customize it (per example), playground
- Voice notes: uses production vocabulary ("shots", "storyboards", "cuts", "campaign variations"). The example prompts run to hundreds of words and read like shot lists.
- Borrow / avoid for Nebius: Borrow the modality page with use-case rows in studio language (film, marketing, creative tools). Showing a real workload with inputs visible is strong proof. Avoid turning into a model catalog, which is not our business.

### Entry: 2 Product or solution page | Generative media for enterprise
- URL: https://fal.ai/enterprise
- Date: observed 2026-09-28
- Audience / funnel stage: decision (enterprise)
- Structure: 1. Hero + Contact Sales / Documentation 2. Customer highlights carousel 3. Enterprise Solutions (APIs, private model hosting, kernels, foundational model research) 4. Security grid (SOC2, data privacy, security, SSO, user management) 5. Contact form
- Verbatim excerpts:
  > Generative media for enterprise.
  > Enterprise generative AI platform with custom models, dedicated serverless infrastructure, SLA guarantees. Custom training for Fortune 500 companies.
  > Custom optimization for your specific use cases. Our team writes bespoke kernels to maximize performance.
  > Your data stays yours, period. We never train our models on our enterprise customers' data.
  > Our team of ML engineers is ready to help you prototype, develop, and scale your AI solutions.
- Proof devices: SOC 2, customer highlights, services-led offer (bespoke kernels, co-developed models)
- CTA(s): Contact Sales, Documentation
- Voice notes: generic enterprise boilerplate, noticeably weaker than the developer pages.
- Borrow / avoid for Nebius: "Your data stays yours, period." is a crisp line in the right register. Avoid the generic enterprise grid. It is where fal is weakest and where a Nebius enterprise story can win.

### Entry: 4 Customer case study | How Layer Accelerated Gaming Innovation with fal
- URL: https://fal.ai/customer-case/layer-and-fal
- Date: observed 2026-09-28 (references 2025 seed round)
- Audience / funnel stage: consideration (gaming, creative tools)
- Structure: 1. "Customer Highlight" header 2. Title 3. Industry / Use Case / Results summary block 4. Four stat tiles 5. Background 6. CEO quote 7. Before fal 8. Why fal 9. After fal 10. Next focus 11. Closing CEO quote 12. CTAs
- Verbatim excerpts:
  > How Layer Accelerated Gaming Innovation with fal
  > Industry / Gaming & Interactive Media
  > Accelerated model deployment, reduced GPU costs, and freed engineering resources -- allowing Layer to deliver world-class creative tools for game studios while maintaining a lean team.
  > 24hrs / New model deployments to studios after request
  > 2x faster / Inference speed compared to in-house clusters
  > 30% lower / Infrastructure cost vs self-managed GPUs
  > 300+ / Studios served across mobile and console gaming
  > Their customer base grew to 300+ studios including Zynga, SciPlay, Huuuge Games, and IGT
  > "We credit our switch to fal in our ability to build the best product for gaming while having the lowest amount of money raised and the smallest team. The agility is everything. fal let us compete with providers much bigger than us and still win."
  > Layer ran their own GPU clusters at very low utilization, wasting spend and engineering cycles.
  > "We don't want to manage GPUs. We want to solve business use cases for game studios. fal enables us to stay focused on that mission."
- Proof devices: four customer-attributed metrics, named downstream studios (Zynga, SciPlay, Huuuge, IGT), industry award ("Best Use of AI" at Mobile Game Awards), CEO quotes
- CTA(s): All Customer Cases, Contact Sales
- Voice notes: Before/Why/After narrative, underdog framing, metrics compared against the customer's own in-house baseline rather than a competitor
- Borrow / avoid for Nebius: Borrow the "vs. your own self-managed baseline" metric framing. It is additive, not a competitor attack, and it fits our house style. Borrow the naming of downstream studios as reflected proof.

### Entry: 4 Customer case study | Quora Poe and fal
- URL: https://fal.ai/customer-case/quora-poe-and-fal
- Date: data as of Jan 2025 (observed 2026-09-28)
- Audience / funnel stage: consideration (consumer AI platforms)
- Structure: 1. Four stat tiles 2. Industry / Use Case / Results 3. Challenge 4. Solution (three bolded benefits) 5. Product lead quote 6. Outcome bullets 7. CEO quote 8. What's next
- Verbatim excerpts:
  > 50% / of Poe's image and video messages powered by fal
  > 36% / faster response time compared to other providers
  > 18% / increase in positive feedback on fal-powered multimedia bots
  > "We've been impressed with the speed and scalability of fal's inference throughout our partnership. Their optimized inference pipeline and quick access to newly released models have helped our product keep up with the rapidly developing market for generative media." (Spencer Chan, Product Lead, Poe by Quora)
  > **Speed:** fal's response time are 36% faster than other providers (Flux-dev)
- Proof devices: share-of-traffic metric, user satisfaction metric ("like ratio"), named CEO. Note: the homepage quote says 40% of bots and this page's CEO quote says 50%, an internal inconsistency.
- CTA(s): All Customer Cases, Contact Sales
- Voice notes: structured, measured, a little repetitive
- Borrow / avoid for Nebius: "Share of the customer's traffic" is a strong proof metric for multi-cloud, additive positioning ("we serve X% of their generation"). Avoid mismatched numbers across pages.

### Entry: 10 Press release | fal Raises $140M in Series D Led by Sequoia
- URL: https://www.businesswire.com/news/home/20251209532649/en/fal-Raises-%24140M-in-Series-D-Led-by-Sequoia-with-Major-Participation-from-Kleiner-Perkins-and-New-Investment-from-Alkeon-Capital-and-NVentures-NVIDIAs-venture-capital-arm-to-Accelerate-the-Future-of-Real-Time-Generative-Media
- Date: Dec 9, 2025
- Audience / funnel stage: awareness (press, investors, enterprise buyers)
- Structure: 1. Very long headline naming every investor 2. Italic dek with more investors 3. Lede 4. "Third fundraise in 2025" demand framing 5. CEO quote 6. Investor quote (Sequoia) 7. "Breakout Growth Since the Series C" bullets 8. Investor quote (Kleiner) 9. "The Foundational Layer" positioning section 10. Use of funds 11. Engineering-head quote 12. Boilerplate
- Verbatim excerpts:
  > fal, the real-time generative-media platform powering the next decade of AI-driven content, today announced a $140 million Series D financing.
  > This is fal's third fundraise in 2025 -- following its Series B and Series C -- each driven by surging, usage-based demand rather than runway needs.
  > "As inference is one of the largest technology markets and video its most demanding slice, fal's speed, model selection, and workflow and collaboration features position them to define the category." (Sonya Huang, Sequoia)
  > fal has more than doubled its run-rate in four months.
  > billions of real-time generative assets served monthly across image, video, audio, and 3D.
  > Customers rely on fal for applications ranging from real-time video generation to hyper-personalized media, immersive creative tools, and advertising workflows.
- Proof devices: tier-1 investor names, NVIDIA (NVentures) participation, growth multiples, developer counts
- CTA(s): none (boilerplate URL)
- Voice notes: third-party voices (investors) carry the category claim ("define the category"), which the company could not credibly say about itself
- Borrow / avoid for Nebius: Borrow the move of letting a partner or analyst voice the biggest claim. For us that means ClusterMAX Platinum and NVIDIA quotes. Avoid headline bloat.

### Entry: 5 Launch / announcement blog | Our Series D: scaling fal
- URL: https://blog.fal.ai/our-series-d-scaling-fal/
- Date: Dec 9, 2025
- Audience / funnel stage: awareness, recruiting, ecosystem
- Structure: 1. Market framing 2. Raise announcement 3. Team size + hiring CTA 4. Generative Media Fund launch
- Verbatim excerpts:
  > Generative Media is growing faster than imagined. New use cases, from design to the future of commerce, are emerging every day.
  > Our team has grown to 70 incredibly talented people
  > We're also announcing the **fal Generative Media Fund**, created to support the next generation of companies building in the space.
  > Onwards!
- Proof devices: investor names
- CTA(s): fal.ai/careers, fal.ai/fund
- Voice notes: very short, founder-casual, capitalizes "Generative Media" as a proper noun
- Borrow / avoid for Nebius: A companion fund or program launched alongside news is a strong ecosystem move for an M&E startup program. Capitalizing the category name is how fal claims it.

### Entry: 17 Partner / co-marketing | fal and AWS: building for the next phase of generative media
- URL: https://blog.fal.ai/fal-and-aws-building-for-the-next-phase-of-generative-media/
- Date: May 19, 2026
- Audience / funnel stage: awareness, enterprise reassurance
- Structure: 1. Personal first-person opening (author interned at AWS) 2. "Growing in the same direction" 3. "Reliability and flexibility at scale" 4. CTO quote 5. Long-term close
- Verbatim excerpts:
  > Today over 2.5 million developers build on fal, and companies like Amazon MGM Studios, Canva, and Adobe run production workloads on our platform every day across image, video, audio, and 3D.
  > Studios started using it, then retail brands, then enterprise software teams
  > Generative media workloads can be unpredictable by nature. A new model drops, a campaign goes live, a product ships, and suddenly you're absorbing a traffic spike that wasn't in anyone's forecast.
  > "The inference problem for generative media is unlike anything else in AI infrastructure, the parallelism, the model variety, the latency requirements." (Gorkem Yurtseven, CTO)
- Proof devices: named studio customer (Amazon MGM Studios), hyperscaler partnership
- CTA(s): "To start building on fal, visit fal.ai"
- Voice notes: personal essay, humble, first person
- Borrow / avoid for Nebius: "A new model drops, a campaign goes live" captures M&E burst demand well. It supports our burst-capacity, additive story and we can meet it with our own sourced proof. Watch: fal now runs on AWS, so a "fal vs. hyperscaler" contrast no longer holds.

### Entry: 10 Press release | fal Scales the World's Largest Generative Media Platform with AWS
- URL: https://www.businesswire.com/news/home/20260519125851/en/fal-Scales-the-Worlds-Largest-Generative-Media-Platform-with-AWS-Serving-2.5-Million-Developers
- Date: May 19, 2026
- Audience / funnel stage: awareness
- Structure: 1. Headline with developer count 2. Dek naming valuation and customers 3. Lede 4. M&E market framing 5. CTO quote 6. AWS M&E GM quote 7. Rollout timing 8. Boilerplate
- Verbatim excerpts:
  > The $4.5B AI infrastructure company powering generative media creation for Amazon MGM Studios, Canva, Adobe selects AWS as its preferred cloud provider
  > Generative AI is transforming how media, entertainment, and creative industries produce content, from AI-generated imagery and video to audio and 3D assets.
  > fal processes millions of daily inference calls with 99.99% uptime
  > "Generative media workloads demand a fundamentally different infrastructure layer, one that can handle massive parallel inference, rapid model iteration, and production-grade reliability at scale," (Gorkem Yurtseven)
  > "This collaboration demonstrates how AWS empowers innovators in media and entertainment to scale their platforms" (Samira Panah Bakhtiar, General Manager, Media, Entertainment, Games and Sports at AWS)
- Proof devices: valuation, named studio customer, hyperscaler M&E executive quote, uptime
- CTA(s): Learn more at fal.ai
- Voice notes: standard wire style. "World's largest" is used without a source.
- Borrow / avoid for Nebius: AWS's M&E GM co-signing a gen-media platform is the kind of partner-voice validation we should seek from NVIDIA's M&E team. Avoid unsourced "world's largest."

### Entry: 5 Launch / announcement blog | Kling 3.0 is now available on fal
- URL: https://blog.fal.ai/kling-3-0-is-now-available-on-fal/
- Date: Feb 4, 2026
- Audience / funnel stage: developer adoption
- Structure: 1. Day-zero announcement 2. Embedded demo video + playground share link 3. Key Strengths bullets 4. Model Improvements (acting, voice, motion, editing, image) each with video + playground link 5. Endpoint list 6. Social follow CTA
- Verbatim excerpts:
  > We're pleased to announce the release of **Kling 3.0**, now available on **fal** from day zero.
  > Kling 3.0 represents a new **state-of-the-art** generation stack for video and image creation, built for structured storytelling rather than isolated clips.
  > This is a major shift: instead of describing an entire scene in one paragraph, you can now direct it shot-by-shot.
  > Stay tuned to our Youtube, Reddit, blog, Twitter, or Discord for the latest updates on generative media and the new model releases!
- Proof devices: every claim has a playable output with a shareable playground link
- CTA(s): playground links, endpoint links, social follow
- Voice notes: enthusiastic, reads like a creative director's notes ("realistic acting", "shot language")
- Borrow / avoid for Nebius: The pattern "claim, then playable proof link" is strong. For Nebius it could become "claim, then reproducible benchmark or Token Factory endpoint." We should not compete on day-0 catalog posts.

### Entry: 6 Benchmark / performance post | Serving sub-second Ideogram V4 without quality loss
- URL: https://blog.fal.ai/serving-sub-second-ideogram-v4-without-quality-loss/
- Date: Jul 9, 2026
- Audience / funnel stage: consideration (technical buyers, model labs)
- Structure: 1. Headline metric in the first sentence 2. "Two fronts" framing (cheaper passes, fewer passes) 3. FP4 on Blackwell 4. Epilogue fusion deep dive 5. "The catch: FP4 costs image quality" 6. "What did not work" 7. Quantization-aware distillation 8. CFG distillation 9. Timestep distillation (DMD2)
- Verbatim excerpts:
  > At 1K resolution, a generation that used to take 2.75 s now renders in 0.44 s, a 6x speedup with no visible quality loss.
  > the cost of an image is how many forward passes the diffusion transformer runs, times how expensive each pass is.
  > On Blackwell the format is supported in hardware, so the matmuls run natively in 4-bit.
  > FP4 is fast, but naive FP4 looked visibly worse than bf16
- Proof devices: before/after latency on a named partner model, honest failure section, Blackwell and NVFP4 specifics
- CTA(s): none explicit
- Voice notes: engineer-to-engineer, candid ("What did not work"), one equation frames the whole post
- Borrow / avoid for Nebius: Borrow "one equation" framing and the honest "what did not work" section. Both build trust with ML leads at model labs.

### Entry: 6 Benchmark / performance post | H3 Max: built with fal inference and training
- URL: https://blog.fal.ai/h3-max-built-with-fal-inference-and-training/
- Date: Sep 17, 2026
- Audience / funnel stage: consideration to decision (model labs, platform teams)
- Structure: 1. Headline claim + third-party rankings 2. Three-layer platform (Compute, Serverless, Model APIs) 3. Two kinds of latency defined 4. Layer 1 post-training on GB200 NVL72 5. Layer 2 Serverless (cold starts, reserved capacity, autoscaler) 6. Layer 3 distribution 7. "One lifecycle" thesis 8. "Get started" routed by persona
- Verbatim excerpts:
  > H3 Max generates a 5-second video in under 3 seconds. In our human preference evaluations against twelve leading video models, it ranks first on quality, prompt understanding, and aesthetics. Independent benchmarks from Artificial Analysis and Design Arena rank it first as well.
  > The fal platform is three layers that compound: **fal Compute**, **fal Serverless**, and **fal Model APIs**.
  > Many of our customers move along this stack in order: train on Compute, deploy on Serverless, then distribute as a Model API on the marketplace.
  > The training itself ran on a cluster of interconnected GB200 NVL72 nodes on fal Compute.
  > An optimization only shipped if the model kept its rank in our quality evaluations.
  > H3 Max is the first model where generation runs faster than playback at frontier quality
  > Everything above is available today. Pick the entry point that matches where you are:
- Proof devices: third-party leaderboards (Artificial Analysis, Design Arena), in-house human preference evals, dashboards shown, GB200 NVL72
- CTA(s): deploy on fal Serverless, explore read-only dashboard demo, try in playground, talk to us about Compute
- Voice notes: long-form and confident. It builds a thesis ("the two curves ... are not moving at the same speed") and closes with CTAs split by persona.
- Borrow / avoid for Nebius: Borrow the train, deploy, serve lifecycle story told through one flagship workload, and the "pick the entry point that matches where you are" CTA block. This is the closest competitor asset to a Nebius full-stack narrative for video model labs.

### Entry: 7 Technical deep-dive / engineering blog | From clay 3D render to a real action short
- URL: https://blog.fal.ai/from-clay-3d-render-to-a-real-action-short-a-3d-to-ai-pipeline-with-total-control/
- Date: Jul 13, 2026
- Audience / funnel stage: consideration (studios, VFX, creative technologists)
- Structure: 1. Italic summary 2. Open-source LoRA update callout 3. Embedded film 4. "Why this pipeline exists" 5. Phase 0 to 4 (3D, images, videos, edit/sound/grade) 6. "Honest recap" with failures
- Verbatim excerpts:
  > We built a short action film -- a 1930s pickup racing a steam freight train through a desert town, and jumping over it -- where everything is exactly what was designed upstream
  > This project is not an argument against those models. It's an answer to one specific need: **total control**
  > **A 3D blockout owns the geometry** -- cameras, motion, timing, cuts.
  > 200+ scored keyframe candidates reviewed with overlays, 33 validated keyframes, 132 render-to-real videos
  > The honest summary: this is not magic, it's a method.
- Proof devices: finished film, open-sourced LoRA on Hugging Face, iteration counts, named tools (Blender MCP, Mirelo SFX, Suno)
- CTA(s): hosted render-to-real endpoint, Hugging Face weights
- Voice notes: studio-craft vocabulary, humble, candid about failures
- Borrow / avoid for Nebius: This is the M&E asset type we lack: a real production pipeline, honestly documented, that speaks to studio control concerns. Borrow the "honest recap" device.

### Entry: 8 Whitepaper / report | State of Generative Media (Volume 1)
- URL: https://fal.ai/gen-media-report-volume-1
- Date: covers 2025 (observed 2026-09-28)
- Audience / funnel stage: awareness, thought leadership
- Structure: 1. Hero with "in partnership with artificial analysis" 2. Introduction with Katzenberg quote 3. Model Maturity by modality (image, video, audio, 3D, world models), with timeline tables and "most popular models" tables drawn from fal usage 4. State of Adoption (Enterprise ROI; Industry deployments: advertising, e-commerce, film and production studios, gaming, education) 5. Developer Experience 6. Future Generations 7. References 8. CTA band
- Verbatim excerpts:
  > State of Generative Media
  > in partnership with artificial analysis
  > It's the **democratization of storytelling** at a level that has never happened in the existence of humankind. (Jeffrey Katzenberg)
  > Entertainment applications initiated adoption of generative media, but in 2025 production applications (e.g. e-commerce, advertising, creative studios) drove scale
  > Major releases arrived **every 4-6 weeks** in 2025
  > | Advertising | 56% | Rapid creation of campaign visuals, banner ads, social graphics at scale |
  > | Entertainment, Media & Creative Storytelling | 43% | Storyboarding, pre-visualization, special effects, short-form promotional clips |
  > Source: Artificial Analysis & fal (2025). State of Generative Media Survey Report 2025
  > Gaming studios showed strong adoption, with 68% actively implementing AI in workflows
- Proof devices: third-party co-author, own survey, first-party usage data ("New models by modality" table: 985 endpoints integrated in 2025), footnoted references, celebrity industry quote
- CTA(s): "Build with the fastest inference platform on the planet"
- Voice notes: analyst-report tone, heavily footnoted, first-party usage data used as market data
- Borrow / avoid for Nebius: A co-branded, footnoted "state of" report is the highest-leverage thought-leadership format in this group. A Nebius M&E version could draw on the Knowledge Hub and customer evidence register. Avoid mixing unsourced vendor stats with survey data.

### Entry: 9 Webinar / event / conference page | GenMedia Conference 2026 by fal
- URL: https://www.genmediaconf.com/
- Date: event Sep 24, 2026 (observed 2026-09-28)
- Audience / funnel stage: awareness, executive relationship building
- Structure: 1. Date + location 2. Register / Email us 3. About (prior headliner, attendee companies) 4. Theme statement 5. Speaker grid (filmmakers, studio execs, labs, investors, fal staff)
- Verbatim excerpts:
  > GMC 2026 is the defining event for generative media, bringing together the minds shaping the future of creativity, technology, and production, where frontier research meets real-world application at scale.
  > Following a landmark year headlined by Jeffrey Katzenberg, Founder of DreamWorks and Managing Partner at WndrCo, GMC has become the epicenter for the industry's most important conversations.
  > This Year's Theme: The New Original
  > Every creative in the room has a project that lives in a drawer.
  > Speakers include: Taika Waititi (Filmmaker, Actor); Albert Cheng (Head of AI Studios, MGM Studios); Stephan Bugaj (SVP, GenAI Content & Technology, JioStar); Justin Johnson (Co-founder, World Labs); Jeffrey Kember (Creative Technologist, NVIDIA)
- Proof devices: celebrity creatives, studio executives, NVIDIA participant
- CTA(s): Register, Email us
- Voice notes: aspirational, creative-industry language ("The New Original"), not infrastructure language
- Borrow / avoid for Nebius: fal owns the gen-media conference slot. Nebius should partner or sponsor rather than compete head-on, and take the studio-exec speaker model for our own NAB and IBC presence.

### Entry: 15 Social post | fal on X: GMC 2025 speaker lineup
- URL: https://x.com/fal/status/1975653769682563108
- Date: Oct 2025 (event Oct 24, 2025)
- Audience / funnel stage: awareness
- Structure: 1. Siren emoji + announcement 2. Date and city 3. Speaker categories 4. Link
- Verbatim excerpts:
  > 🚨 Announcing our speaker lineup for the 2025 Generative Media Conference.
  > On October 24th in San Francisco, we're bringing together the pioneers shaping the future of generative media.
  > Join us for a day at the frontier of generative media.
- Proof devices: speaker names in the attached image
- CTA(s): link to registration
- Voice notes: punchy, emoji-led, repeats the category term twice in three lines
- Borrow / avoid for Nebius: Repeating the owned category term is how fal cements it. Skip the siren emoji for a Nebius corporate voice.

---

## Replicate

### Positioning in one line (their own words, verbatim tagline + URL)
> Run AI with an API.

https://replicate.com/ (observed 2026-09-28). Subhead: "Run and fine-tune models. Deploy custom models. All with one line of code."

### Entry: 1 Homepage / hero | replicate.com
- URL: https://replicate.com/
- Date: observed 2026-09-28
- Audience / funnel stage: developer adoption
- Structure: 1. Promo bar (model discount) 2. Hero + one CTA 3. Live code snippet in Node/Python/HTTP with example outputs 4. "With Replicate you can" modality tabs with run counts 5. Community contributor avatars 6. "Thousands of models contributed by our community" 7. How it works: Run, Fine-tune, Deploy custom (with code) 8. Scale on Replicate (per-second GPU prices inline) 9. "Imagine what you can build" community showcase 10. Closing CTA
- Verbatim excerpts:
  > Run AI with an API.
  > Run and fine-tune models. Deploy custom models. All with one line of code.
  > All the latest models are on Replicate. They're not just demos -- they all actually work and have production-ready APIs.
  > AI shouldn't be locked up inside academic papers and demos. Make it real by pushing it to Replicate.
  > Thousands of businesses are building their AI products on Replicate. Your team can deploy an AI feature in a day and scale to millions of users, without having to be machine learning experts.
  > If you get a ton of traffic, Replicate scales up automatically to handle the demand. If you don't get any traffic, we scale down to zero and don't charge you a thing.
  > Deploying machine learning models at scale is hard. If you've tried, you know. API servers, weird dependencies, enormous model weights, CUDA, GPUs, batching.
  > Building with Replicate and Cloudflare, you can wake up with an idea and watch it hit the front page of Hacker News by the time you go to bed.
  > CTA: "Get started for free"
- Proof devices: per-model run counts (e.g. "29Mruns" on gpt-image-2), community avatars, showcase links to X posts
- CTA(s): Get started for free, Explore models, Push a model, Get started (docs)
- Voice notes: casual, witty, empathetic ("If you've tried, you know."), almost no enterprise language
- Borrow / avoid for Nebius: Borrow the one empathetic pain line that lists the real mess ("weird dependencies, enormous model weights, CUDA"). Run counts are a good social-proof device for a model catalog.

### Entry: 11 Pricing page | Replicate pricing
- URL: https://replicate.com/pricing
- Date: observed 2026-09-28
- Audience / funnel stage: decision
- Structure: 1. One-line principle 2. Public models (time-billed vs. input/output-billed with model cards showing price) 3. Private models explanation 4. Hardware per-second and per-hour table
- Verbatim excerpts:
  > You only pay for what you use on Replicate. Some models are billed by hardware and time, others by input and output.
  > Most models are billed by the time they take to run.
  > $0.04/ output image (black-forest-labs/flux-1.1-pro)
  > $0.25/ second of output video (wavespeedai/wan-2.1-i2v-720p)
  > Unlike public models, most private models ... run on dedicated hardware so you don't have to share a queue with anyone else.
- Proof devices: transparent per-second price per GPU SKU
- CTA(s): model links
- Voice notes: explanatory, simple
- Borrow / avoid for Nebius: A plain-English explanation of billing modes is useful. Per-second GPU pricing is a developer-trust signal.

### Entry: 2 Product or solution page | Replicate Enterprise
- URL: https://replicate.com/enterprise
- Date: observed 2026-09-28
- Audience / funnel stage: decision
- Structure: 1. Hero with model count 2. Logo bar 3. Three blocks (all models, security and compliance, managed GPUs) each with three bullets 4. "And that's not all" six-tile grid 5. Contact form
- Verbatim excerpts:
  > Run over 50,000 AI modelsat enterprise scale.
  > Deploy any model, anywhere, at scale.
  > Enterprise users get access to 50,000+ models through one API and one contract.
  > Use new models the day they're released.
  > Include indemnity coverage in your contract for peace of mind.
  > Reserve compute with predictable costs.
- Proof devices: model count, logo bar, indemnity
- CTA(s): Talk to us
- Voice notes: bullet-driven, three bullets per block
- Borrow / avoid for Nebius: "One API and one contract" and indemnity coverage are procurement-friendly lines. For M&E, IP indemnity matters, since fal's report says 94% of marketers cite IP concerns.

### Entry: 5 Launch / announcement blog | Replicate is joining Cloudflare
- URL: https://replicate.com/blog/replicate-cloudflare
- Date: Nov 17, 2025
- Audience / funnel stage: existing customers, reassurance
- Structure: 1. "Big news" 2. What is not changing 3. Why (primitives, operating system metaphor) 4. "Who has the best network? Cloudflare." 5. Founder admiration 6. Ambition line
- Verbatim excerpts:
  > Big news: We're joining Cloudflare.
  > The API isn't changing. The models you're using today will keep working. If you've built something on Replicate, it'll keep running just like it does now.
  > It's like a distributed operating system for AI, running in the cloud.
  > Who has the best network? Cloudflare.
  > Together, we're going to become the default for building AI apps.
- Proof devices: none (narrative)
- CTA(s): link to Cloudflare announcement
- Voice notes: founder voice, short paragraphs, addresses customer anxiety first
- Borrow / avoid for Nebius: Lead with "what is not changing" in any customer-facing change notice.

### Entry: 17 Partner / co-marketing | Replicate is joining Cloudflare (Cloudflare blog)
- URL: https://blog.cloudflare.com/replicate-joins-cloudflare/
- Date: Nov 17, 2025
- Audience / funnel stage: awareness, developer ecosystem
- Structure: 1. News 2. "What does this mean for you?" split by user type 3. Open-source history 4. "Stronger together" stack list 5. Shared vision (community, one platform all models, AI Cloud)
- Verbatim excerpts:
  > Replicate, the leading platform for running AI models, is joining Cloudflare.
  > For existing Replicate users: Your APIs and workflows will continue to work without interruption.
  > Developers found themselves spending more time fighting with CUDA drivers and requirements.txt files than actually building their applications.
  > Today, Replicate's catalog spans more than 50,000 open-source models and fine-tuned models.
  > three years ago, no one was building agents or creating AI-generated launch videos. Today they are.
- Proof devices: catalog size
- CTA(s): none explicit
- Voice notes: warm, explanatory, answers user questions early
- Borrow / avoid for Nebius: Borrow the "What does this mean for you?" section split by user type.

### Entry: 13 Docs-as-marketing / cookbook | How to make remarkable videos with Seedance 2.0
- URL: https://replicate.com/blog/seedance-2
- Date: Apr 15, 2026
- Audience / funnel stage: developer adoption, creators
- Structure: 1. Humorous history hook (Will Smith spaghetti) 2. "You can make movies with this thing." 3. Gallery of long cinematic prompts 4. Capability sections (Reference anything, Audio from the same engine, Dealing with physics) each with prompts and outputs 5. Try CTA
- Verbatim excerpts:
  > AI video used to be utterly bad.
  > Seedance 2.0 is the largest step change we've seen in months. You can make movies with this thing.
  > The process is something closer to directing than prompting.
  > Audio and video come from the same unified architecture, which means they're synchronized at the millisecond level.
  > CTA: "Try Seedance 2.0 on Replicate"
- Proof devices: output videos with full prompts
- CTA(s): Run Seedance 2.0
- Voice notes: first-person, fan enthusiasm, humor
- Borrow / avoid for Nebius: Good register for creator audiences. Not our core buyer, but worth noting for developer relations content.

### Entry: 13 Docs-as-marketing / cookbook | How to prompt Seedream 5.0
- URL: https://replicate.com/blog/how-to-prompt-seedream-5
- Date: Feb 24, 2026
- Audience / funnel stage: developer adoption
- Structure: 1. One-line hook 2. Aesthetics 3. Capability sections with prompt and output pairs
- Verbatim excerpts:
  > ByteDance's Seedream line has been on a tear. We spent a bunch of time throwing prompts at it. Here's what we found.
  > The model understands photographic language at a deep level. You can reference specific film stocks, lens characteristics, and lighting setups
- Proof devices: prompt and output pairs
- CTA(s): Run Seedream 5.0
- Voice notes: conversational, hands-on
- Borrow / avoid for Nebius: "Here's what we found" hands-on testing voice builds credibility cheaply.

### Entry: 12 Comparison / "vs" page | Compare AI video models
- URL: https://replicate.com/blog/compare-ai-video-models
- Date: Jul 7, 2025 (updated Aug 11, 2025)
- Audience / funnel stage: consideration
- Structure: 1. Problem statement 2. Two-part breakdown promise 3. Commercial-use assurance 4. Big spec table (price per video, resolution, duration, FPS, speed, release date) 5. Feature matrix
- Verbatim excerpts:
  > It's hard keeping up with every new video model. In this post we'll help you pick the best one for your needs.
  > Every video model is available for commercial use on Replicate.
  > Times and prices are correct as of July 7, 2025. Video generation speed can improve over time
  > Veo 3$6720p, 1080p8s2492sMay 2025
- Proof devices: measured generation times, dated prices
- CTA(s): model links
- Voice notes: helpful and neutral, with dated data disclaimers
- Borrow / avoid for Nebius: A neutral buyer's-guide comparison with dated data and clear methodology is a trust builder and fits our evidence-led style. Always date the numbers.

### Entry: 9 Webinar / event / conference page | The FLUX.1 Kontext hackathon
- URL: https://replicate.com/blog/kontext-hackathon
- Date: Jul 1, 2025
- Audience / funnel stage: developer community
- Structure: 1. Montage of project types 2. Partner framing (Black Forest Labs, Resemble AI) 3. Participant counts 4. Winners by judge (Replicate, BFL, Resemble) 5. "Most Vibiest" 6. Pivot to open weights release 7. Discord/X CTA
- Verbatim excerpts:
  > Our FLUX.1 Kontext hackathon might've been our best one yet. We teamed up with Black Forest Labs to give over 120 participants the chance to build with FLUX.1 Kontext
  > Choosing from 30 submissions wasn't easy
  > Infinity: AI Dungeons and Dragons ... "Play for 5 minutes. 5 hours. 5 days. 5 years."
  > We were incredibly inspired by the cracked energy. Congrats to all the hackers!
- Proof devices: participant and submission counts, named model-lab partner
- CTA(s): Try FLUX.1 Kontext, Discord, share on X
- Voice notes: youthful, slangy ("cracked", "vibey")
- Borrow / avoid for Nebius: A hackathon co-hosted with a model lab turns into both partner marketing and a case-study pipeline. The slang is off-register for Nebius.

### Entry: 18 Third-party validation usage | AI video is having its Stable Diffusion moment
- URL: https://replicate.com/blog/ai-video-is-having-its-stable-diffusion-moment
- Date: Dec 16, 2024 (older than window, included for pattern)
- Audience / funnel stage: awareness
- Structure: 1. Narrative history (spaghetti, Sora preview) 2. DALL-E/Stable Diffusion analogy 3. ELO table from Artificial Analysis 4. Per-model recommendations
- Verbatim excerpts:
  > There are lots of models that are as good as Sora now
  > ELO ratings are from Artificial Analysis.
  > Most of these models are on Replicate.
- Proof devices: Artificial Analysis ELO table
- CTA(s): model links
- Voice notes: historian-storyteller
- Borrow / avoid for Nebius: Artificial Analysis is the shared validation source in this group, used by fal, Replicate and Baseten (Speechify). Nebius should use ClusterMAX the same way, cited as a named source every time.

### Entry: 13 Docs-as-marketing / changelog | Changelog: Agent skills for Replicate
- URL: https://replicate.com/changelog
- Date: Apr 21, 2026 (top entry)
- Audience / funnel stage: developer adoption and retention
- Structure: 1. Dated entries 2. Each with install command, "how it works", limitations
- Verbatim excerpts:
  > Replicate now publishes agent skills, a collection of markdown instruction files that give coding assistants expert knowledge about working with AI models on Replicate.
  > npx skills add replicate/skills
  > Nano Banana Pro can now fall back to a backup model (currently ByteDance Seedream 5.0 lite) when Google's API is at capacity, instead of failing with a rate limit error.
- Proof devices: shipping cadence
- CTA(s): install commands
- Voice notes: precise, lists limitations openly
- Borrow / avoid for Nebius: Publishing agent skills and an MCP server as marketing surface is a 2026 pattern worth copying. Coding assistants are becoming a channel.

### Entry: 5 Launch / announcement blog | We're cutting our prices in half
- URL: https://replicate.com/blog/cutting-prices-in-half
- Date: Aug 16, 2023 (outside window, pattern only)
- Audience / funnel stage: retention
- Structure: 1. "Here's what's changing" bullets 2. Before/after price table 3. Private-model explanation 4. "Next steps" by user type
- Verbatim excerpts:
  > We're cutting the per-second price of public models in half.
  > We want this to be unambiguously good news for you.
  > If you're just using public models, you can stop reading right now. We're rolling out the new prices over the course of the month. Enjoy your lower bill. 🍹
- Proof devices: before/after table
- CTA(s): contact support
- Voice notes: disarming, user-first
- Borrow / avoid for Nebius: "If you're just using X, you can stop reading right now" respects the reader's time. Good pattern for pricing-change communications.

---

## Baseten

### Positioning in one line (their own words, verbatim tagline + URL)
> Inference is everything

https://www.baseten.co/ (observed 2026-09-28). Subhead: "The fastest model runtimes, cross-cloud high availability, and seamless developer workflows. Powered by the Baseten Inference Stack."

### Entry: 1 Homepage / hero | baseten.co
- URL: https://www.baseten.co/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness to consideration
- Structure: 1. News bar (acquisition) 2. Hero + "Get started" / "Talk to an engineer" 3. Logo wall (Abridge, Clay, Cursor, Notion, OpenEvidence, World Labs, Wayfair) 4. Product blocks (Dedicated inference, Model APIs, Training, Baseten for Model Labs) 5. "The fastest inference takes more than GPUs." four pillars 6. Deployment options (Cloud, Self-hosted, Hybrid) 7. Modality tiles (image, transcription, TTS, LLM, embeddings, compound AI) 8. Testimonials 9. CTA
- Verbatim excerpts:
  > Inference is everything
  > The fastest inference takes more than GPUs.
  > Baseten delivers the infrastructure, tooling, and expertise needed to bring the most performant AI products to market -- fast.
  > Scale workloads across any region and any cloud (in our cloud or yours), with blazing-fast cold starts and 99.99% uptime out of the box.
  > Partner with our forward deployed engineers to build, optimize, and scale your models with hands-on support from prototype to production.
  > Scale fast -- in our cloud or yours.
  > Serve custom models or ComfyUI workflows, fine-tune for your use case, and quickly generate high-quality images on our inference platform.
  > We built real-time audio streaming to power AI phone calls, voice agents, translation, and more with the lowest time to first byte (TTFB).
  > Baseten Embeddings Inference (BEI) has over 2x higher throughput and 10% lower latency than any other solution on the market.
  > CTA: "Talk to an engineer"
- Proof devices: logo wall linked to case studies, 99.99% uptime, comparative claims ("than any other solution on the market"), customer quotes with metrics ("160 millisecond latency is crazy.")
- CTA(s): Get started, Talk to an engineer, Start deploying
- Voice notes: confident and technical, casual "blazing-fast", heavy use of "fastest"
- Borrow / avoid for Nebius: "Talk to an engineer" is a better CTA for technical buyers than "Contact sales." "In our cloud or yours" is a clean deployment-flexibility line. Avoid broad "than any other solution" claims without a source.

### Entry: 2 Product or solution page | Rapid image generation at infinite scale
- URL: https://www.baseten.co/solutions/image-generation/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: 1. Hero + CTAs 2. Testimonial (note: from a voice company, Rime) 3. Production-grade serving (three tiles) 4. "Products that convert" use cases (Content creation, Avatars, Custom) 5. Model cards 6. Six benefit tiles 7. Resource cards 8. Testimonial
- Verbatim excerpts:
  > Rapid image generation at infinite scale
  > High performance meets cost efficiency.
  > Generate stunning visuals for marketing, social media, presentations, and more -- crafted in record time.
  > Our customers brag about their 100% uptime.
  > Don't overpay for images. With throughput-optimized dedicated inference, generate media at a fraction of the cost of closed APIs.
  > We're compatible with leading frameworks like ComfyUI and can tailor any pipeline to your geographic and performance targets.
- Proof devices: uptime claim, compliance list (SOC 2 Type II, HIPAA, GDPR)
- CTA(s): Start building, Talk to an engineer, Schedule a demo, Read the case study
- Voice notes: generic benefit tiles, dated model list (SDXL Lightning, flux-schnell). Testimonials are mismatched to the page topic.
- Borrow / avoid for Nebius: ComfyUI compatibility is an M&E-relevant hook, since artists live in ComfyUI. Avoid mismatched testimonials and "infinite scale."

### Entry: 2 Product or solution page | Get supercharged text-to-speech
- URL: https://www.baseten.co/solutions/text-to-speech/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration (voice, dubbing)
- Structure: 1. Hero 2. Speechify quote with metrics 3. "Superhuman speeds at infinite scale" 4. Use cases (AI phone calling, Virtual assistants, Dubbing) 5. Models (Orpheus, MARS6 by CAMB.AI, Qwen3 TTS) 6. Six production tiles 7. Resources 8. Canopy Labs quote
- Verbatim excerpts:
  > Get supercharged text-to-speech
  > Build humanlike experiences with unparalleled reliability.
  > Enhance content with accurate, real-time dubbing powered by ML infra that's optimized for efficient GPU utilization.
  > MARS6 is a frontier text-to-speech model by CAMB.AI with voice/prosody cloning capabilities in 10 languages. MARS6 must be licensed for commercial use, we can help!
  > We offer worldwide GPU availability across clouds that boasts our 99.99% availability, so you can handle unpredictable traffic across any timezone while avoiding vendor lock-in.
- Proof devices: Speechify quote ("decreased our model latency by over 50%, reduced our cost per million characters by 44%"), model-lab partner quote
- CTA(s): Start building, Talk to an engineer, Read the case study
- Voice notes: superlatives ("superhuman", "record-breaking")
- Borrow / avoid for Nebius: Dubbing as a named use case plus a dubbing-lab model (CAMB.AI) in the catalog is directly relevant to our localization and dubbing segment. We should build a comparable M&E localization page grounded in our own evidence.

### Entry: 4 Customer case study | How Gamma makes building presentations criminally fun
- URL: https://www.baseten.co/resources/customers/how-gamma-makes-building-presentations-criminally-fun/
- Date: observed 2026-09-28 (partnership since 2023)
- Audience / funnel stage: consideration (PLG creative apps)
- Structure: 1. Playful title 2. Three stat tiles 3. Company overview 4. Inference challenges (numbered reasons for open-source) 5. Quote 6. Solutions (FDEs) 7. Quote 8. Results bullets 9. Quote 10. What's next 11. Logo wall
- Verbatim excerpts:
  > How Gamma makes building presentations criminally fun
  > 0 / hires for ML or AI infra
  > 3+ million / images generated per day
  > 80% / lower latency per image
  > Gamma wanted to generate entire presentations in under 10 seconds -- the time it took some closed-source models to produce a single high-resolution image.
  > Baseten's FDEs worked as an extension of Gamma's engineering team to **optimize the performance of new model releases within hours or days**.
  > **70+ million users and $100+ million ARR** with a lean 50-person team
  > "Baseten's FDE team has effectively been our team of in-house ML inference specialists. ... We've never had a need to scale our AI or infrastructure teams, and we haven't made a single hire for either."
- Proof devices: "0 hires" as a headline stat, customer business metrics (users, ARR), NYT mention
- CTA(s): Start deploying, Talk to an engineer
- Voice notes: playful title, then disciplined structure
- Borrow / avoid for Nebius: "0 hires" works as an inverted stat, showing value as cost avoided. Quoting the customer's own business outcomes (ARR, users) makes the vendor part of a growth story.

### Entry: 4 Customer case study | How Speechify makes audio the default with real-time text-to-speech
- URL: https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/
- Date: observed 2026-09-28
- Audience / funnel stage: decision (voice, audio at scale)
- Structure: 1. Four stat tiles 2. Company overview with Artificial Analysis leaderboard mention 3. Highlighted features + use-case volume 4. Challenge (self-managed 1,500 GPUs) with VP quote 5. Solution with VP quotes 6. Results with the full list of retired infrastructure 7. CBO quote
- Verbatim excerpts:
  > 44% / lower cost per million characters
  > 940 / GPUs retired across 18 zones
  > Its SIMBA 3.0 model is a top-10 TTS model globally on Artificial Analysis' leaderboard for quality
  > High-volume TTS inference (>161B chars/month)
  > "A researcher shipped SIMBA 3.0 vLLM into production by themselves. That would have taken days of work from our entire AI Platform team with our old infrastructure stack."
  > "Baseten collapsed a per-model tower of Terraform, Envoy, and Filestore into a single "truss push"."
  > Its new SIMBA 3.0 vLLM models run on Baseten with 76 ms p50 TTFB.
  > Speechify was able to sunset a massive estate of GPUs and corresponding orchestration technologies, including: 7 GKE clusters, ~940 self-managed GPUs across 18 zones
- Proof devices: before/after infra inventory, p50/p99 latencies, cold start multiple, third-party leaderboard for the customer's model
- CTA(s): Talk to an engineer
- Voice notes: very specific, engineer-quotable lines
- Borrow / avoid for Nebius: Listing the retired infrastructure (clusters, proxies, zones) is vivid proof. "Researcher shipped it by themselves" is a strong developer-experience claim. Note this is a displacement story (off self-managed GKE), which we would frame additively.

### Entry: 4 Customer case study | Patreon saves nearly $600k/year in ML resources with Baseten
- URL: https://www.baseten.co/resources/customers/patreon/
- Date: observed 2026-09-28 (older story, references 2021 data and Whisper launch)
- Audience / funnel stage: consideration (creator platforms)
- Structure: 1. Headline with dollar figure 2. Three stat tiles 3. Company tags 4. Background 5. Problem (transcription and captions of creator video) 6. Solution 7. Result with metrics 8. What's next
- Verbatim excerpts:
  > Patreon saves nearly $600k/year in ML resources with Baseten
  > 440+ / hours dev time saved yearly
  > 70% / savings in GPU cost
  > Patreon needed to transcribe all the audio and video content uploaded by their creators
  > Baseten saved his team the time and cost of hiring 2 full-time ML engineers.
  > "It's twice as cheap as the next cheapest solution."
- Proof devices: dollar savings in headline, FTE avoided
- CTA(s): Talk to an engineer
- Voice notes: slightly dated blog style
- Borrow / avoid for Nebius: Dollar figure in the headline. Captioning and transcription of creator video is a real M&E workload worth naming.

### Entry: 6 Benchmark / performance post | Real-time video generation inference on Baseten
- URL: https://www.baseten.co/blog/real-time-video-generation-inference-on-baseten/
- Date: Jul 16, 2026
- Audience / funnel stage: consideration (video labs, gen-media apps)
- Structure: 1. Headline + one-sentence result 2. Author list (6 engineers) 3. TL;DR with multiplier breakdown 4. Runtime (distillation, kernels, NVFP4) 5. Scalable infrastructure (cold start in four parts, queuing) 6. Content guardrails 7. Time-boxed free demo CTA 8. Newsletter
- Verbatim excerpts:
  > We run Wan 2.2 video generation in 2.75 seconds per clip, a 53.6x improvement over the baseline implementation.
  > These improvements are multiplicative and together result in a 53.6x speedup in video generation speed, going from more than two minutes to less than three seconds.
  > from five cents to less than one-sixth of a cent per video (a 31x reduction in cost).
  > Timestep distillation is a lossy optimization.
  > On an NVIDIA B200 GPU, 4-bit inference accesses roughly 4x higher tensor core throughput than BF16.
  > Video generation models have the potential for misuse across multiple vectors.
  > Whether you're building an application on top of open-source or fine-tuned models, or you're a lab training the next generation of video, we want to work with you.
- Proof devices: speedup decomposed into multiplicative factors, cost per video, public demo, honest trade-off disclosure, B200 and NVFP4
- CTA(s): try the demo (time-limited), Talk to us, newsletter
- Voice notes: TL;DR first, clear, admits trade-offs
- Borrow / avoid for Nebius: Borrow the speedup broken into multiplicative factors and "cost per video" as the unit. The content-guardrails section speaks to studio and brand-safety concerns.

### Entry: 5 Launch / announcement blog | Announcing Baseten's $300M Series E
- URL: https://www.baseten.co/blog/announcing-baseten-s-300m-series-e/
- Date: Feb 5, 2026
- Audience / funnel stage: awareness
- Structure: 1. Raise + investors 2. Founding conviction 3. Inflection points history 4. Growth metric + named customers 5. Market thesis 6. Round cadence 7. Dual CTA (customers, hires) 8. Four founders signed
- Verbatim excerpts:
  > Six years ago, we started Baseten with a simple conviction: the future would be built on many specialized models running in production at scale.
  > last year alone inference volume grew 100x.
  > As AI becomes embedded in every product and workflow, inference isn't just growing -- it's becoming one of the largest markets ever created.
  > If you're building serious AI products in production, we'd love to work with you. If you want to build the infrastructure this whole category will run on, come join us.
- Proof devices: investor names including NVIDIA, growth multiple, named customers
- CTA(s): Start deploying, Talk to an engineer
- Voice notes: founder letter, calm, conviction-led
- Borrow / avoid for Nebius: The dual CTA (customers and talent) is a neat close.

### Entry: 5 Launch / announcement blog | Announcing our Series F
- URL: https://www.baseten.co/blog/announcing-our-series-f/
- Date: Jun 22, 2026
- Audience / funnel stage: awareness
- Structure: 1. Raise + investors 2. Growth multiples 3. Named customers + "own their intelligence" thesis 4. Open-weights thesis 5. Use of funds 6. Dual CTA
- Verbatim excerpts:
  > This is our fourth fundraise in 18 months
  > Over the last year, our revenue has grown 20x, and inference volume has grown 40x.
  > inference is the most important layer in the AI stack, and Baseten has become the partner of choice for companies looking for support with inference and post-training.
  > open-weight models have become strong enough that enterprises can now use them as serious alternatives to closed APIs.
  > Our researchers and engineers embed with our customers, post-train and optimize specialized models
- Proof devices: revenue and volume multiples, $13B valuation (subhead), customer names
- CTA(s): Talk to an engineer
- Voice notes: short, thesis-driven
- Borrow / avoid for Nebius: The "own their intelligence" framing is powerful for studios with proprietary IP and catalogs. It would need grounding in our framework before we use it.

### Entry: 11 Pricing page | Pricing built for growth
- URL: https://www.baseten.co/pricing/
- Date: observed 2026-09-28
- Audience / funnel stage: decision
- Structure: 1. Hero 2. Three tiers (Basic, Pro, Enterprise) 3. Model API per-token table 4. (below) GPU instance pricing
- Verbatim excerpts:
  > Pricing built for growth
  > Production inference that won't break your product or your bank.
  > $0 per month, pay as you go
  > Priority access to high-demand GPUs
  > Use existing cloud commitments
  > Full control over data residency
- Proof devices: tier features
- CTA(s): Get started, Get a quote
- Voice notes: light wordplay in the hero
- Borrow / avoid for Nebius: "Use existing cloud commitments" in the enterprise tier is an additive, multi-cloud-friendly line that fits our positioning.

### Entry: 19 Program page | Baseten for Model Labs
- URL: https://www.baseten.co/products/baseten-for-model-labs/
- Date: observed 2026-09-28
- Audience / funnel stage: partner acquisition (model labs)
- Structure: 1. Hero 2. Two offerings (Frontier Gateway white-label API, Distribution on Model Library) 3. Lab VP quote 4. Partner program benefits (audience, inference, compliance, elastic GPU, production in days, co-marketing and co-sell) 5. Voice AI lab CEO quote
- Verbatim excerpts:
  > We help you monetize your new model
  > Production-grade inference platform and broad distribution to capitalize on your research without infrastructure headaches.
  > Publish a white-labeled API powered by the Baseten Inference Stack with authentication, key management, rate limiting, and usage metering.
  > Developers will find your model alongside open-source alternatives and activate it under their existing Baseten contract.
  > You will be eligible to be featured in announcements, blog posts, and more. We work with your team to drive awareness and pipeline together.
- Proof devices: lab partner quotes
- CTA(s): Join our partner ecosystem
- Voice notes: B2B partnership pitch, benefit tiles
- Borrow / avoid for Nebius: This is a program aimed squarely at video, image and audio model makers, a core Nebius M&E segment. The white-label API plus co-marketing offer is what we are competing against for those labs.

### Entry: 8 Whitepaper / ebook / guide | Inference Engineering (book), Chapter 0
- URL: https://www.baseten.co/inference-engineering/book/00-inference/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness, technical authority
- Structure: 1. Chapter framing 2. Table of contents (Preface, Ch 0 to 7 including "Modalities" and "Production", glossary, reading list) 3. Training vs inference definition 4. Three layers (runtime, infrastructure, tooling) 5. Runtime technique glossary
- Verbatim excerpts:
  > The three layers of an inference stack -- runtime, infrastructure, and tooling -- and why generative AI inference is hard.
  > You can't simply take model weights, get some GPUs, and expect inference to be fast and reliable enough for large-scale production use.
  > These three layers must work together to create a system that can handle mission-critical inference at scale.
- Proof devices: authorship, depth, ungated
- CTA(s): chapter navigation
- Voice notes: textbook, neutral, educational
- Borrow / avoid for Nebius: An ungated "book" that defines the category's vocabulary is long-term authority marketing. Nebius could do the same for "M&E AI production infrastructure."

### Entry: 12 Comparison / "vs" page | The best open-source image generation model
- URL: https://www.baseten.co/blog/the-best-open-source-image-generation-model/
- Date: updated Feb 27, 2026
- Audience / funnel stage: consideration (SEO)
- Structure: 1. SEO headline 2. TOC by "best at" category (best overall, fastest, best Midjourney replacement) 3. Per-model "What we love" / "What to watch out for" 4. FAQ 5. Deploy CTA
- Verbatim excerpts:
  > The best Midjourney replacement: Playground 2.5
  > These models outperform proprietary models like DALL-E 3 and Midjourney 6 on benchmarks for quality, prompt adherence, accurate word generation, and more.
  > What to watch out for with FLUX.1: ... the [dev] variant is open-weight but requires a separate license for commercial use.
- Proof devices: pros/cons per model, licensing caveats
- CTA(s): deploy from model library, contact for licensing
- Voice notes: helpful SEO listicle, although the content is stale despite the 2026 update date
- Borrow / avoid for Nebius: "What to watch out for" (licensing, commercial use) is a trust move that matters to studios. Avoid stale "updated" dates on old content.

### Entry: 4 Customer case study | Serving four million Riffusion requests in two days
- URL: https://www.baseten.co/blog/serving-four-million-riffusion-requests-in-two-days/
- Date: last updated May 19, 2025 (original event older)
- Audience / funnel stage: consideration (viral consumer gen-media apps)
- Structure: 1. Headline metric 2. Background 3. Preparing for launch 4. "Plot twist!" (scooped on Hacker News) 5. Discovering scale 6. Scaling beyond limits (caching) 7. Cost and trade-offs 8. Sign-up CTA
- Verbatim excerpts:
  > Baseten served Riffusion over four million times in a couple of days, serving top-of-hacker-news traffic.
  > Plot twist! Riffusion got scooped
  > peaking around 34 requests per second.
  > In all, serving Riffusion through its high-traffic days cost about a thousand dollars per day.
- Proof devices: request counts, peak RPS, replica count, cost per day
- CTA(s): sign up for Baseten
- Voice notes: narrative war story, candid about cost
- Borrow / avoid for Nebius: The "viral launch war story" is the most relatable M&E proof format (music, video apps going viral). Include cost transparency.

---

## Together AI

### Positioning in one line (their own words, verbatim tagline + URL)
> Build what's next on the AI Native Cloud

https://www.together.ai/ (observed 2026-09-28). Subhead: "Full-stack AI platform, powered by cutting-edge research."

### Entry: 1 Homepage / hero | together.ai
- URL: https://www.together.ai/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness to consideration
- Structure: 1. Announcement ticker (comparison posts, B200 availability) 2. Mega-nav (Inference, Compute, Model Shaping, Research, Developers) 3. Hero + three CTAs 4. "Trusted by" logos 5. Three stat tiles (2x faster inference, 60% lower cost, 90% faster pre-training) 6. Full-stack product tabs 7. "Grounded in cutting-edge research" feed with named researchers 8. Testimonials 9. CTA
- Verbatim excerpts:
  > Build what's next on the AI Native Cloud
  > Full-stack AI platform, powered by cutting-edge research.
  > Faster inference / 2x / powered by cutting-edge research.
  > Lower cost / 60% / with workload-specific optimization.
  > Faster pre-training / 90% / with Together Kernel Collection.
  > Powering every step of the AI development journey -- from experimentation to massive scale.
  > Dedicated Container Inference / GPU infrastructure purpose-built for generative media workloads. Deploy video, audio, and image models with performance acceleration powered by Together Research.
  > Grounded in cutting-edge research / Foundational systems research for production AI.
  > CTAs: "Start building" / "Contact Sales" / "Talk to an expert"
- Proof devices: stat tiles, research paper feed with author names (Tri Dao, Percy Liang), logos
- CTA(s): Start building, Contact Sales, Talk to an expert
- Voice notes: research-lab identity, dense nav, unexplained percentages on the stat tiles
- Borrow / avoid for Nebius: A dedicated product line "purpose-built for generative media workloads" (Dedicated Container Inference) is a direct competitor to our M&E pitch. Avoid bare stat tiles with no stated baseline.

### Entry: 4 Customer case study | Customer stories index
- URL: https://www.together.ai/customers
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: 1. Hero 2. Featured stories (Cursor, Decagon) with stat pairs 3. Grid of all stories, each with one headline metric, a title and product tags
- Verbatim excerpts:
  > The teams shipping AI at production scale
  > Together AI is the end-to-end platform trusted for reliability, leading price economics, and research-backed performance. Hear from the teams building on the AI Native Cloud.
  > 60% / cost savings / How Hedra Scales Viral AI Video Generation with 60% Cost Savings
  > 5-10× / vs. competitors / How Runware Scales Generative Video & Image APIs with Together AI's Flexible GPU Infrastructure
  > 2 seconds / response time / How The Washington Post Achieved AI Independence with Reliable Inference
- Proof devices: one metric per card
- CTA(s): story links
- Voice notes: metric-first cards
- Borrow / avoid for Nebius: A metric-first card grid is the right index design for our evidence register (E1 to E16).

### Entry: 4 Customer case study | How Hedra Scales Viral AI Video Generation with 60% Cost Savings
- URL: https://www.together.ai/customers/hedra
- Date: observed 2026-09-28
- Audience / funnel stage: decision (video model makers)
- Structure: 1. Three stat tiles 2. Client / products / segment / industry sidebar 3. Highlights bullets 4. Summary (three sentences) 5. About Hedra 6. The Infrastructure Challenge (three bolded problems with CEO quotes) 7. The Together AI Solution (three capabilities) 8. Deployment workflow detail 9. Business Impact 10. Technical Innovation 11. CEO quote 12. Kernels Lab recruiting box 13. Related stories
- Verbatim excerpts:
  > 60% / cost savings
  > 3x / faster inference on Blackwell
  > 300x / GPU usage growth
  > Company Industry / Video Generation & AI Content Creation
  > Hedra, the AI startup behind viral baby podcasts, needed infrastructure that could scale instantly to handle viral AI-video demand without ballooning costs or tying up engineers.
  > Viral video generation creates unique infrastructure demands that hyperscalers cannot meet:
  > "It's not like we can take Llama and just fine tune it," explains CEO Michael Lingelbach. "We have to go out and build net new things."
  > "When you're serving millions of videos, you actually start caring a lot about costs because you want to make sure that you have a mix of conversion into paid users,"
  > "We wanted to work with the people that were writing kernels that we're using to accelerate our model," says Michael.
  > "Having that fluidity of compute to be able to have a strong base commit that covers our daily usage but that ability to incrementally flex up with auto-scaling is something that very few providers can offer,"
  > Michael can text Together AI's team for emergency GPU additions, with 20% cluster expansions completed within hours.
  > "Training our omnimodal Character-3 model required infrastructure designed for large-scale AI. The Together Frontier AI Factory delivered the performance we needed to push the boundaries of multimodal video generation. Together AI understands what builders need -- and that made all the difference." (Michael Lingelbach, CEO and Founder, Hedra)
- Proof devices: Blackwell speedup, growth multiple, named storage partners (Weka, Tigris), shared Slack and joint repo details, CEO quotes throughout
- CTA(s): Get Started now, Join the team (Kernels Lab)
- Voice notes: journalistic, many direct CEO quotes, explicit anti-hyperscaler framing
- Borrow / avoid for Nebius: This is the best video-model-maker case study in the group. "Strong base commit plus flex" is exactly our reserved-plus-burst story. Borrow the shape (training and inference in one story, kernel co-engineering, emergency capacity anecdote). Our version should stay additive, not "hyperscalers cannot meet."

### Entry: 4 Customer case study | How Runware Scales Generative Video & Image APIs with Together AI
- URL: https://www.together.ai/customers/runware
- Date: observed 2026-09-28
- Audience / funnel stage: decision (gen-media API platforms)
- Structure: 1. Three stat tiles 2. Highlights 3. Summary 4. About 5. Challenge (Model volatility, Generational GPU shifts, Mixed scaling patterns) 6. Solution (hybrid with customer's own engine) 7. Results 8. Downstream customer example (Sourceful) 9. Co-founder quote
- Verbatim excerpts:
  > Same-day / GPU scaling for urgent launches
  > A day-zero release can spike capacity 10x overnight, requiring immediate GPU access that custom hardware procurement can't match.
  > Transitioning from NVIDIA H100s → H200s → B200s creates a dilemma: commit to purchasing new hardware before demand stabilizes, or risk performance gaps during model testing and validation.
  > Runware adopted a hybrid strategy: the Sonic Inference Engine (Runware's low-latency execution layer) paired with Together AI for on-demand GPU capacity.
  > "Most GPU providers just want to sell you what they have. Together AI actually listens to what we need, which is critical when you're navigating the chaos of constant model launches." (Ioana Hreninciuc, Co-Founder, Runware)
- Proof devices: customer's own hardware kept alongside Together (hybrid), downstream end-customer outcome, multi-GPU-generation testing
- CTA(s): related stories
- Voice notes: structured, crisp problem labels in caps
- Borrow / avoid for Nebius: This is the additive, hybrid story told well: the customer keeps its own stack and Together supplies burst capacity for launches. Nebius should tell this exact story with our own evidence. "Day-zero release can spike capacity 10x overnight" names the M&E burst pattern.

### Entry: 4 Customer case study | How The Washington Post Achieved AI Independence with Reliable Inference
- URL: https://www.together.ai/customers/washington-post
- Date: observed 2026-09-28 (product launched Nov 2024)
- Audience / funnel stage: decision (news media, publishers)
- Structure: 1. Three stat tiles 2. Segment / Industry: News media & publishing 3. Highlights 4. Summary 5. About 6. Challenge (critical requirements, "Why Inference Alternatives Failed") 7. Solution 8. Chief AI Officer quote 9. Results with checkmarks 10. Performance comparison table
- Verbatim excerpts:
  > How The Washington Post Achieved AI Independence with Reliable Inference
  > The Washington Post needed a reliable, independent model inference to power its AI journalism platform without vendor lock-in.
  > Proprietary Model Providers: Zero model control, unpredictable pricing, vendor dependency
  > Hyperscalers: Limited large GPU availability, higher inference costs
  > Self-Hosting Models: Massive MLOps overhead for model serving at scale
  > "Together AI's flexibility in creating customized configurations for our journalism use case has been invaluable to our success." (Sam Han, Chief AI Officer, The Washington Post)
  > Cost Predictability Fixed monthly pricing vs. volatile per-token costs that scale unpredictably
- Proof devices: marquee media brand, "alternatives failed" comparison, token volume
- CTA(s): related stories
- Voice notes: the "independence" framing appeals to publishers' editorial-control values
- Borrow / avoid for Nebius: "AI independence" and "model ownership" resonate with media companies protecting IP. The three-way "why alternatives failed" table is a reusable device, but our version should compare approaches, not attack named rivals.

### Entry: 4 Customer case study | How Cartesia Runs Real-Time Voice AI on Together AI's GPU Infrastructure
- URL: https://www.together.ai/customers/cartesia
- Date: observed 2026-09-28
- Audience / funnel stage: decision (voice model labs)
- Structure: 1. Three stat tiles 2. Segment / Industry 3. Highlights 4. Summary 5. Architecture detail 6. Quote on low-level control
- Verbatim excerpts:
  > 90ms / Model latency
  > Millions / Audio minutes per day
  > Running streaming voice models at scale requires an unforgiving infrastructure baseline: ultra-low latency, continuous connection stability, and zero tolerance for dropped audio.
  > "Together AI gives us the compute and cluster-level access we need -- down to the filesystem and SSH permissions -- so we can optimize our serving stack exactly how we want."
- Proof devices: latency, volume, compliance (PCI)
- CTA(s): related stories
- Voice notes: technical and specific
- Borrow / avoid for Nebius: "Down to the filesystem and SSH permissions" is the control message that model labs want. It is a good line for our bare-metal and cluster access story.

### Entry: 5 Launch / announcement blog | Expanding Together AI Model Library into multimedia generation with 40+ new image and video models
- URL: https://www.together.ai/blog/40-new-image-and-video-models
- Date: Oct 21, 2025 (from page metadata)
- Audience / funnel stage: developer adoption, expansion (existing text customers)
- Structure: 1. Headline + subhead 2. "What's New" bullets 3. Problem (fragmentation) 4. Partnership reveal (Runware) 5. Video model cards with per-video price 6. Image model cards with per-image price 7. Use-case section (Gaming, Advertising, Learning) with "Technical capability / Platform advantage" pairs 8. Production checklist 9. Code snippet
- Verbatim excerpts:
  > Build complete multimodal applications with video, image, and text generation through unified APIs.
  > Generative media is at the center of a new set of AI-native applications, from AI-powered video editors and personalized gaming experiences to automated marketing content.
  > Through our strategic partnership with Runware, we're integrating 20+ video models across six providers
  > Sora 2 Pro ... $2.40/video (720p/8s)
  > 🎮 Media Generation in Gaming / Technical capability: Gaming studios generating environmental assets, character variations, and cutscenes programmatically based on gameplay data.
  > 🛍️ Dynamic Advertising Creative / Technical capability: E-commerce platforms generating personalized product images, lifestyle shots, and video ads based on user preferences, seasonal trends, and inventory data.
  > If you're already using Together AI for text inference, adding image and video generation works the same way. Same authentication, same SDKs, same billing dashboard.
- Proof devices: per-video pricing, partner (Runware), checklist
- CTA(s): Try now, Browse all
- Voice notes: product-marketing standard, emoji section heads, "capability / advantage" pairs
- Borrow / avoid for Nebius: The "Technical capability / Platform advantage" pairing per vertical is a clean template for an M&E use-case page. Note that Together sources its media catalog through a partner (Runware), which exposes its gen-media depth as thinner than fal's.

### Entry: 2 Product or solution page | ByteDance Seedance 2.5 model page
- URL: https://www.together.ai/models/seedance-2-5
- Date: observed 2026-09-28
- Audience / funnel stage: developer adoption (SEO: "Seedance 2.5 API: Pricing, Benchmarks & Docs")
- Structure: 1. Model name + one-line value 2. Try now / Read Docs 3. About model 4. Three spec tiles (30s, 50 references, timestamp editing) 5. Key capabilities 6. API snippets (cURL, Python, TypeScript) 7. Model card
- Verbatim excerpts:
  > One-take video storytelling with native audio and timestamp-level editing
  > Single-Pass Generation / 30s
  > Max Reference Inputs / 50
  > Production-Ready Infrastructure: 99.9% SLA, available on Together AI serverless infrastructure
  > Accepts text, image, video, and audio inputs, including textureless clay renders that define spatial structure, motion paths, and camera angles
- Proof devices: SLA, specs, copy-paste code
- CTA(s): Try now, Read Docs
- Voice notes: spec-sheet, SEO-structured
- Borrow / avoid for Nebius: A model page template with an SLA line plus code snippet is the standard for Token Factory model pages.

### Entry: 11 Pricing page | Together pricing (media sections)
- URL: https://www.together.ai/pricing
- Date: observed 2026-09-28
- Audience / funnel stage: decision
- Structure: 1. "Serverless Inference" with modality tabs (Chat, Vision, Image, Audio, Video, Transcribe, Embeddings) 2. Per-modality tables 3. Dedicated and cluster pricing below
- Verbatim excerpts:
  > Most teams start with serverless inference and move to dedicated endpoints at scale.
  > Price per video ... ByteDance Seedance 2.5 | $0.115 ... Sora 2 | $0.80 ... Google Veo 2.0 | $2.50
  > Price per audio minute ... Whisper Large v3 | $0.0015
- Proof devices: transparent per-output price
- CTA(s): sign up
- Voice notes: tabular
- Borrow / avoid for Nebius: "Most teams start with serverless inference and move to dedicated endpoints at scale" describes the growth path in one sentence. We could write the same about Token Factory to dedicated clusters.

### Entry: 2 Product or solution page | Together AI Factory
- URL: https://www.together.ai/ai-factory
- Date: observed 2026-09-28
- Audience / funnel stage: decision (frontier labs, large training)
- Structure: 1. Hero 2. Three reasons (Blackwell, software stack, scale) 3. GPU cluster features (managed, orchestration choice, self-healing) 4. Research-powered performance with two benchmark claims 5. Orchestration options
- Verbatim excerpts:
  > Manufacture intelligence at industrial scale
  > Forge the AI frontier: trillion-parameter models, trillion-token inference, and efficient orchestration of 1K → 100K+ GPUs.
  > Every GPU passes rigorous acceptance testing before joining the cluster.
  > Training a 70B parameter Llama-architecture model (BF16) with an optimized TorchTitan + Together Kernel Collection (TKC) reached 15,264 tokens/second/GPU on NVIDIA HGX B200, up from 8,080 tokens/second on NVIDIA HGX H100 -- a 90% jump in training speed.
  > CTA: "Request project plan"
- Proof devices: tokens/sec/GPU benchmark with a named configuration, a named scientist (Tri Dao)
- CTA(s): Request project plan, Explore the docs
- Voice notes: industrial metaphor, specific benchmark numbers
- Borrow / avoid for Nebius: "Request project plan" is a smarter CTA for big-capacity buyers than "Contact sales." Benchmarks state the exact configuration. We should match that rigor.

### Entry: 5 Launch / announcement blog | Announcing our $800M Series C
- URL: https://www.together.ai/blog/announcing-our-series-c
- Date: approx. Jul 2026 (from page metadata; verify)
- Audience / funnel stage: awareness
- Structure: 1. Founding conviction 2. Customer names 3. Raise + investors + compute commitment 4. "The economics of production AI" thesis 5. Research-to-production proof 6. Close + hiring
- Verbatim excerpts:
  > Announcing our $800M Series C to accelerate the shift to open-source AI
  > Today, Together AI is trusted by thousands of customers, including many of the world's fastest-growing AI companies like Cognition, Decagon, Eleven Labs, Cursor, and Suno.
  > we have secured commitments for over 500 MW of compute capacity to be capitalized independently by our new investors
  > The cost structure of closed frontier LLMs that appears manageable in a prototype often becomes unsustainable in production.
  > But the economics of production AI are not determined by models alone. They are determined by the full stack
- Proof devices: investors including NVIDIA, capacity in MW, named customers (Eleven Labs and Suno are M&E-relevant audio companies)
- CTA(s): hiring
- Voice notes: CEO letter, economic argument
- Borrow / avoid for Nebius: Capacity in MW as a marketing number (Nebius can match or beat this with sourced figures). Naming audio model labs (Eleven Labs, Suno) as customers is M&E proof.

### Entry: 9 Webinar / event / conference page | Key research and product announcements at the AI Native Conf
- URL: https://www.together.ai/blog/ai-native-conf-research-and-product-announcements
- Date: approx. Mar 5, 2026 (from page metadata; verify)
- Audience / funnel stage: awareness to consideration
- Structure: 1. Positioning claim 2. "Seven research and product releases across three areas" 3. Kernels (FlashAttention-4, Megakernel, together.compile) 4. Reinforcement Learning 5. Algorithmic inference optimizations
- Verbatim excerpts:
  > The AI Native Cloud is more than a positioning statement.
  > The same people who published that research are the ones running the production systems our customers, such as Cursor and Decagon, depend on. That proximity is hard to replicate.
  > The resulting deployment hit 77ms -- a 3.6x performance improvement with 7.2x better unit economics compared to their prior deployment.
  > When applied to Hedra's Omnia video model, together.compile accelerated generation of 200 frames by 25%.
  > In production Flux Kontext benchmarks, server startup plus generating 51 images across 17 resolutions completes in 329 seconds with together.compile, versus 558 seconds with torch.compile: A 41% improvement.
- Proof devices: named customer workload benchmarks (Hedra video, Flux Kontext image), before/after numbers
- CTA(s): join the beta
- Voice notes: dense, announcement-roundup style
- Borrow / avoid for Nebius: Running its own conference ("AI Native Conf") to own its positioning term is the same play as fal's GMC. Benchmarks on named customer video and image workloads are strong M&E proof.

### Entry: 17 Partner / co-marketing | Together AI at NVIDIA GTC 2026
- URL: https://www.together.ai/blog/together-ai-at-nvidia-gtc-2026
- Date: Mar 2026 (event Mar 16 to 19, 2026)
- Audience / funnel stage: awareness, event pipeline
- Structure: 1. Event dates + theme 2. Key announcements tied to NVIDIA launches (Dynamo 1.0, OpenShell/NemoClaw, Nemotron 3 Super, Parakeet ASR) 3. Sessions with customers (Cursor, Decagon) and times
- Verbatim excerpts:
  > Join us from March 16–19 in San Jose as we showcase the latest research breakthroughs and new platform capabilities across open source LLMs, voice AI, production-scale inference and AI factories.
  > At GTC 2026, several of the announcements we're participating in highlight a core theme: AI systems are becoming more open, agentic, and production ready.
  > The Together AI team, along with customers like Cursor and Decagon, will share insights across multiple GTC sessions
- Proof devices: NVIDIA launch tie-ins, customer co-speakers
- CTA(s): connect at GTC
- Voice notes: event pre-announcement
- Borrow / avoid for Nebius: Tie each event post to NVIDIA's launch news and bring customers on stage. Nebius should do the same for GTC, NAB and IBC with M&E customers.

### Entry: 12 Comparison / "vs" page | GLM-5.3 vs. Claude Fable 5 on DeepSWE: Cost, Coding, and Routing
- URL: https://www.together.ai/blog/glm-5-3-vs-claude-fable-5-on-deepswe-cost-coding-and-routing
- Date: approx. Aug 21, 2026 (from page metadata)
- Audience / funnel stage: consideration (switchers from closed models)
- Structure: 1. Headline + one-line verdict 2. Key Takeaways bullets 3. Head-to-head table 4. Methodology 5. Scoreboard 6. Cost comparison 7. Coverage vs reliability
- Verbatim excerpts:
  > A statistical tie on the first attempt, and a 5.4x price gap that decides the rest.
  > When two models are this close on quality, the price gap becomes the entire decision.
  > Per \$100 spent, GLM-5.3 solves 17 tasks and Fable solves 3.
  > Every figure below comes from this run, so it can differ from other public GLM-5.3 vs. Claude Fable 5 scorecards.
  > Keep the lower-cost model and escalate to Fable only for Rust and serialization work.
- Proof devices: error bars, trial counts, cost per solve, per-task correlation
- CTA(s): implicit (try GLM-5.3 on Together)
- Voice notes: analytical, balanced, with honest caveats. The series runs as templated SEO pages, one per model pair.
- Borrow / avoid for Nebius: "Solves per $100" is a buyer-native unit. For M&E the equivalent would be "videos per $100" or "minutes dubbed per $100." A templated comparison series is scalable content, but only with our own measured data.

### Entry: 12 Comparison / migration page | Migrating from closed to open source models
- URL: https://www.together.ai/blog/migrating-from-closed-to-open-source-models
- Date: approx. Sep 16, 2026 (from page metadata)
- Audience / funnel stage: consideration to decision
- Structure: 1. Empathetic opening ("Migrations are the bane...") 2. Five-stage playbook: Discover, Evaluate, Adapt, Decide, Production 3. Stakeholder and ROI packaging advice
- Verbatim excerpts:
  > A practical, five-stage playbook for moving from closed models to open source models: discover, evaluate, adapt, decide, and take it to production.
  > Migrations are the bane of any mature company.
  > This can take weeks to months rather than months to years.
  > benchmarks are directionally useful, true tests are done with real data.
  > Once you've proven OSMs can match or surpass the functionality of your current closed source offering, you need to package these results and communicate the "why" to stakeholders.
- Proof devices: named benchmark sources, process rigor
- CTA(s): implicit
- Voice notes: consultative, practitioner voice
- Borrow / avoid for Nebius: A staged playbook that helps the champion sell internally ("communicate the why to stakeholders") is a good pattern for an M&E adoption guide. Frame it as adding a workload, not ripping one out.

---

## Cross-company patterns in this group

**Headline formulas that repeat**
- "[Category noun] platform for [audience]." fal: "Generative media platform for developers." Replicate: "Run AI with an API." Baseten: "Inference is everything." Together: "Build what's next on the AI Native Cloud." Each owns one coined or claimed category term (generative media, AI Native Cloud, inference) and repeats it in every press boilerplate, event name and report title.
- Case study titles: "How [Customer] [achieved outcome] with [Vendor]", often with the metric in the title ("with 60% Cost Savings", "saves nearly $600k/year").
- Launch posts: "[Model] is now available on [Vendor] (on day 0 / from day zero / exclusively)."
- Benchmark posts: the result goes in the first sentence, never buried ("At 1K resolution, a generation that used to take 2.75 s now renders in 0.44 s"). Speedups are broken into multiplicative factors (Baseten: distillation ~20x, kernels ~1.5x, NVFP4 ~1.5x, 53.6x combined).

**Proof hierarchy (most to least used)**
1. Customer-attributed stat tiles (3 to 4 per story), usually against the customer's own prior baseline, not a named rival.
2. Named CEO or founder quotes, often several per story.
3. Developer or user counts, plus growth multiples (100x, 40x, 20x, 300x).
4. Third-party leaderboards: Artificial Analysis is the shared currency (fal report co-author, Replicate ELO tables, Speechify ranking, H3 Max ranking). Design Arena also appears.
5. NVIDIA as investor (all three funded companies) and Blackwell / NVFP4 / GB200 NVL72 in technical posts.
6. Uptime (99.99%), SOC 2, HIPAA, GDPR. These are table stakes and not differentiating.

**Recurring phrases**
- "no cold starts" / "blazing-fast cold starts" / "scale to zero"
- "day 0" / "day zero" / "the day they're released"
- "forward deployed engineers" (Baseten, fal "Forward Deployed Generative Media Experts")
- "without managing infrastructure" / "We don't want to manage GPUs" / "0 hires"
- "viral" (Hedra, Riffusion, Krea): burst demand is the M&E pain every vendor names
- "in our cloud or yours" / "use existing cloud commitments" / "hybrid"

**Structural templates**
- Case study: stat tiles > sidebar (industry, segment, products) > summary > challenge > solution > results > quotes > related stories. Together and fal add a "Before / Why / After" arc.
- Product page: hero with two CTAs > logo bar > three pillars > benchmark chart > code snippet > compliance row > testimonials > closing CTA.
- Model page: name > one-line value > spec tiles > capabilities > copy-paste code in three languages > model card > SLA line.
- CTA split by persona at the end of long technical posts (fal H3 Max: "Pick the entry point that matches where you are").

**M&E-specific moves to note**
- fal is the only one with a named gaming case study (Layer, 300+ studios), a studio-exec conference (Amazon MGM, JioStar, Taika Waititi), and a film-pipeline tutorial. It is also now co-marketing with AWS's M&E GM. That makes fal the reference competitor for M&E positioning, and it is no longer "anti-hyperscaler."
- Together and Baseten reach M&E through generative-media model makers (Hedra, Runware, Speechify, Riffusion, Gamma) and through dedicated gen-media product lines (Together "Dedicated Container Inference ... purpose-built for generative media workloads", Baseten "Dubbing" use case and "Baseten for Model Labs").
- Pricing in creative units (per second of video, per image, per audio minute, "output per $1") is now the norm for gen-media buyers.

**Conflicts with Nebius house style (clear, simple, powerful, evidence-led, no invented metrics, no em-dashes, additive not rip-and-replace)**
- Unsourced superlatives are everywhere: "fastest inference platform on the planet", "world's largest generative media platform", "than any other solution on the market", "infinite scale", "100% uptime" brags. Nebius should not copy these. Every claim needs a register source.
- Unnamed-competitor bar charts (fal "alternative 1 / alternative 2") and bare percentages with no baseline (Together homepage "2x", "60%", "90%") fail an evidence test.
- Displacement framing: Together's "hyperscalers cannot meet" and "Why Inference Alternatives Failed", and Speechify "GPUs retired." Nebius should reframe these as "added burst and dedicated capacity alongside your existing cloud." Runware's hybrid story is the one to emulate.
- Inconsistent numbers across pages (fal Poe 40% vs 50%) show why a single evidence register matters.
- Em-dashes are common in competitor copy (fal, Baseten, Together, Replicate). Our house rule is a small differentiator in cleanliness.
- Casual slang (Replicate "cracked energy", "vibey") and emoji heads (Together, fal X) are off-register for Nebius's M&E enterprise voice. fal's creative-industry register ("The New Original", "shot-by-shot", "total control") is the tone to learn from for studio audiences.
