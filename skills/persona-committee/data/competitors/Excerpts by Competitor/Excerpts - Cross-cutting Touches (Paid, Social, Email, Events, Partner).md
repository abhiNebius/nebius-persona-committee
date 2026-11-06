---
title: Excerpts - Cross-cutting Touches (Paid, Social, Email, Events, Partner)
created: 2026-09-28
tier: Cross-cutting
companies: [CoreWeave, Lambda, Crusoe, Nscale, fal, Replicate, Baseten, Together AI, AWS, Google Cloud, Azure, OCI]
---

# Excerpts - Cross-cutting Touches (Paid, Social, Email, Events, Partner)

[em-dash normalized] Where a verbatim source used an em-dash, it is rendered here as " -- ". Nothing else in the quotes is changed. Where the LinkedIn Ad Library list view dropped apostrophes (for example "youre"), the quote is marked [sic, list view].

Sources and method: LinkedIn Ad Library (search and ad detail pages, driven through an authenticated Chrome session), Google Ads Transparency Center (US, creative images read directly), Meta Ad Library (checked, see gaps), public X profiles, event pages, YouTube trade-press interviews, NVIDIA and partner pages, all fetched 2026-09-28. Raw scrapes are in the session scratchpad under `raw/touches/`.

## Group summary

- **Paid is where the neoclouds say the quiet part.** CoreWeave runs a heavy LinkedIn Message Ad (sponsored InMail) program built on one pattern: "Hi %FIRSTNAME%" + a sharp diagnostic question + a 30-minute on-demand briefing + "Ready to watch?". Its newest offer is a comparison guide that puts "CoreWeave, hyperscalers, and neoclouds side by side" and leans on "independent ratings". The ad itself is the evidence argument.
- **Customer-metric headlines beat product claims in the ads that work hardest.** Together AI: "Hedra cut cloud costs 60%. Decagon achieved 6× cost reduction per turn." Lambda: "Kodiak doubled iteration speed with Lambda." Crusoe: Fireworks "serves 40 trillion tokens a day." Each ad has one named customer, one number, and one sentence of mechanism.
- **Benchmarks are now paid media.** Crusoe promotes its MLPerf Inference v6.1 results as long-form LinkedIn posts ("512 GPUs. 5.75 million tokens per second. Standard Ethernet."). CoreWeave turns ClusterMAX 3.0 into a site-wide banner ("Three-time Platinum. Still the only one."). Crusoe also promotes NVIDIA Exemplar Cloud validation on X. SemiAnalysis's rating says "Only two providers earned Platinum", and CoreWeave never names the other one (Nebius).
- **Inference platforms buy search and social around day-0 model launches.** Together AI, Baseten, fal and Replicate all run ads or posts on the same open models within days (GLM-5.3, DeepSeek V4.1 Flash, MiniMax H3, Seedance, Kling, ElevenLabs v4). The copy formula is "[Model] is live on [Platform]" + one capability line + "Try it".
- **Owned conferences have replaced booths as the flagship touch.** CoreWeave runs Fully Connected 2026 (Sept 29 to Oct 1, $899, 2,000+ attendees). Its tracks include "media", and it ships a manager-approval letter template. fal runs the GenMedia Conference (Taika Waititi, Amazon MGM Studios, JioStar, NVIDIA on stage). Among the neoclouds, fal is the only one whose flagship event is pure M&E.
- **In M&E, the hyperscalers own the trade-show floor and NVIDIA's co-marketing.** NVIDIA's IBC 2026 page pairs NVIDIA with AWS only: "Join NVIDIA, AWS, and our ecosystem of startups", "Opening Night at IBC With NVIDIA and AWS". AWS runs a stand, a theater, a startup zone, breakfasts, a Women in Media event and a microdrama demo at both NAB and IBC. Google Cloud and Microsoft publish thought-leadership posts timed to the show and anchor them in named customers (CANAL+, MLB, Premier League, Kantar).
- **CoreWeave is the only neocloud with a real M&E field motion.** It has the Conductor render platform, a SIGGRAPH meeting room and party, an IBC trade-press interview, and a "Conductor for AI" beta for LoRA training and inference. Its GM says Conductor brokers work "across CoreWeave, across AWS, or across GCP". That is a multi-cloud, additive framing, and it is the same stance Nebius takes.
- **fal borrows hyperscaler reach in M&E.** It ran a "fal x AWS IBC happy hour" at IBC 2026. Its other touches are dev-community events (hackathons, meetups, Three.js Conf) and daily X launch posts.
- **Voice:** neocloud paid copy is short, declarative and number-led, often in fragment triplets ("Guided deployment, standardized cluster bring-up. Less overhead, more throughput."). Hyperscaler M&E copy is longer and more aspirational ("Create. Connect. Captivate."; "Media at the speed of ideas"), and it names customers rather than benchmarks.

## Positioning lines as they appear in touches (verbatim)

- CoreWeave (X bio): "The Essential Cloud for AI" https://x.com/CoreWeave
- Lambda (X bio): "The Superintelligence Cloud" https://x.com/LambdaAPI
- Crusoe (X bio): "The AI factory company. We are on a mission to accelerate the abundance of energy and intelligence." https://x.com/CrusoeAI
- fal (X bio): "the generative media cloud." https://x.com/fal
- Together AI (X bio): "Accelerate inference, model shaping, and pre-training on a research-optimized platform." https://x.com/togethercompute
- Baseten (X bio): "Inference is everything." https://x.com/baseten
- Replicate (X bio): "Run AI with an API" https://x.com/replicate
- Nscale (LinkedIn ad headline): "AI is your product. Your infrastructure should be built around it." https://www.linkedin.com/ad-library/detail/1556157564
- AWS (NAB 2026 page): "Create. Connect. Captivate." https://aws.amazon.com/media/nab-2026/
- Google Cloud (NAB 2026 article title): "Media at the speed of ideas: The rise of the agentic production environment"
- Microsoft (IBC 2026 post): "orchestrating media intelligence"
- Oracle (LinkedIn thought-leader ad): "sovereign-by-design philosophy"

---

## 14. Paid ads

### Entry: 14 | CoreWeave | LinkedIn Message Ads: on-demand briefing series (inference, training, SUNK)
- URL: https://www.linkedin.com/ad-library/search?accountOwner=CoreWeave (2,379 ads). Detail examples: https://www.linkedin.com/ad-library/detail/1574152234 , https://www.linkedin.com/ad-library/detail/1578181104 , https://www.linkedin.com/ad-library/detail/1578230154
- Date: observed 2026-09-28 (top of the newest-first list)
- Audience / funnel stage: consideration (platform engineers, ML leads, infra buyers)
- Structure: 1. Personalized salutation token 2. One diagnostic question or provocation 3. Offer: a 30-minute on-demand session, sometimes with a named VP 4. Closing question 5. Two buttons: form ("Watch now") and conversation ("Tell me more" / "More info" / "More info, please")
- Verbatim excerpts:
  > Hi %FIRSTNAME%,Quick question: is your inference spend predictable -- or a surprise every month?Watch our 30-min on-demand briefing on CoreWeave Inference. You'll learn how to fit an execution path to your workload and what it means for cost, control, and performance.Ready to watch?
  > Hi %FIRSTNAME%,Slurm for research, Kubernetes for production. That approach made sense at one time. Now it's become a major liability. SUNK (Slurm on Kubernetes) closes that gap with one unified infrastructure -- so your team stops managing complexity and starts training faster.Now available on demand: a 30-minute session with real answers.Ready to watch?
  > Hi %FIRSTNAME%,SUNK Anywhere extends unified AI training across every environment -- on-prem, hybrid, cloud. Guided deployment, standardized cluster bring-up. Less overhead, more throughput.CoreWeave ML and solutions experts walk you through it in this on-demand session.Want to watch?
  > Hi %FIRSTNAME%,Did you choose your inference architecture, or inherit it? [sic, list view] ... CoreWeave VP of Product Urvashi Chowdhary breaks down the options.Ready to watch?
  > Allocated compute and actual training output are two very different numbers [sic, list view] ... the gap between them is where AI roadmaps lose progress, budget, and time.
  > CTA buttons: "Watch now" / "Tell me more" / "More info, please"
- Proof devices: named exec presenter, a fixed 30-minute time box, product names (SUNK, CKS, Serverless Inference, Dedicated Inference)
- CTA(s): Watch now (lead form in inbox), plus a conversation branch
- Voice notes: second person, short. Every message opens with a question or a "that made sense once, now it is a liability" reframe. Almost no numbers. Offers a runtime ("30-min") instead of a claim.
- Borrow / avoid for Nebius: Borrow the diagnostic-question opener and the time-boxed on-demand offer for M&E (for example, "Is your render or inference bill predictable during a release window?"). Avoid the "%COMPANYNAME% struggling with" token, which reads as spam.

### Entry: 14 | CoreWeave | LinkedIn Message Ad: "AI Inference at Production Scale" comparison guide
- URL: https://www.linkedin.com/ad-library/search?accountOwner=CoreWeave (first results)
- Date: observed 2026-09-28
- Audience / funnel stage: consideration to decision (buyers comparing inference providers)
- Structure: 1. Salutation 2. Tension: claims need evidence 3. Offer: a comparison guide on three kinds of provider 4. Explicit pointer to "independent ratings" 5. "Want a copy?"
- Verbatim excerpts (list view, apostrophes dropped by renderer):
  > When youre choosing an inference provider, performance claims need evidence behind them.Our AI Inference at Production Scale comparison guide puts CoreWeave, hyperscalers, and neoclouds side by side on infrastructure, visibility, and control. It also examines CoreWeaves independent ratings and performance results, so you can take a closer look at what supports our claims.Want a copy?
  > Its only a matter of time until your inference needs change. Before choosing a provider, understand how much flexibility youll have to change models, adjust deployment, and optimize costs.
  > Choosing an inference provider means weighing what you need today against what you may need as your models and traffic evolve.
- Proof devices: third-party ratings (ClusterMAX, MLPerf, implied), a three-way comparison frame
- CTA(s): "Want a copy?" / "Want to explore the differences?"
- Voice notes: measured, evidence-first. It concedes that claims need proof, which reads as confident.
- Borrow / avoid for Nebius: Borrow "claims need evidence behind them" as a frame that fits our evidence-led house style. Note that CoreWeave now lumps "neoclouds" together as a category it compares against. Nebius copy should not accept being filed in that bucket.

### Entry: 14 | CoreWeave | LinkedIn Video Ad: Fully Connected "Pioneer Pavilion" night
- URL: https://www.linkedin.com/ad-library/detail/1574161984
- Date: runs for the Sept 29, 2026 event (observed 2026-09-28). Paid for by NOBLE PEOPLE LLC (agency).
- Audience / funnel stage: expansion and community (registered attendees, SF locals)
- Structure: 1. Hook line 2. What is there (demos, arcade, DJ) 3. CTO AMA 4. "Bring the hard questions." 5. Date, time, place 6. Agenda link
- Verbatim excerpts:
  > Fully Connected starts before the keynotes do.
  > Tuesday night, the Pioneer Pavilion opens: demo stations, arcade games, food, drinks and a DJ.
  > Peter Salanki, our CTO and Co-Founder, takes the Demo ARENA stage for "Ask Me (Almost) Anything: CTO Stories Behind the Scenes" to talk about what breaks at scale, what we got wrong the first time, and what it actually takes to run an AI cloud.
  > Bring the hard questions.
- Proof devices: founder access, candor ("what we got wrong the first time")
- CTA(s): See the full agenda (bit.ly link)
- Voice notes: warm and casual. Admitting fallibility is used as a trust device.
- Borrow / avoid for Nebius: Borrow "what breaks at scale, what we got wrong" as an honest founder-access hook for an M&E customer dinner.

### Entry: 14 | CoreWeave | Google Search Ads (GPU SKU and price)
- URL: https://adstransparency.google.com/advertiser/AR05210666839041900545?region=US (about 300 ads on coreweave.com)
- Date: observed 2026-09-28 (Transparency Center, US)
- Audience / funnel stage: decision (high-intent SKU searchers)
- Structure: 1. SKU headline + benefit 2. Two-line description 3. Sitelinks (Pricing, Fully Connected 2026, Storage, Contact Us, Why CoreWeave, H100 Rental)
- Verbatim excerpts:
  > CoreWeave NVIDIA HGX B300 - 2x Interconnect Speed
  > Unleash the full potential of NVIDIA HGX B300 on CoreWeave Cloud. Ready to run agentic AI at full scale? Reserve capacity now on...
  > Deploy NVIDIA H200s Fast - NVIDIA H200 Capacity On-Demand
  > Rent H200 GPUs on CoreWeave. Reserve capacity to keep training moving fast. Keep your production schedule on...
  > NVIDIA H100 at $2.23/hr - CoreWeave
  > H100 boasts up to 7x better efficiency in high-performance computing (HPC) applications Up to 9x faster AI training on large models & up...
  > Supercomputer for AI - NVIDIA GH200 on CoreWeave
- Proof devices: price in the headline, NVIDIA spec multipliers (borrowed NVIDIA claims, not CoreWeave's own)
- CTA(s): Reserve capacity; sitelinks to Pricing and Contact Us
- Voice notes: SEM boilerplate, spec-dense. It even promotes its own conference as a sitelink.
- Borrow / avoid for Nebius: Avoid reusing NVIDIA's generic "up to 9x" claims as if they were our own. Borrow price-in-headline for high-intent SKU terms if pricing is public.

### Entry: 14 | Lambda | LinkedIn Single Image Ads: Kodiak customer story (via Influ2 ABM)
- URL: https://www.linkedin.com/ad-library/detail/1629572066 , https://www.linkedin.com/ad-library/detail/1629574496 , https://www.linkedin.com/ad-library/detail/1629503786
- Date: ran Sep 27 to 28, 2026. Paid for by Influ2 (account-based, person-level targeting). Fewer than 1k impressions each.
- Audience / funnel stage: consideration (ABM target accounts, autonomy and physical-AI teams)
- Structure: three variants of one story. A: "tried the hyperscalers" pain narrative. B: outcome metric. C: named customer quote. Each has a headline card and a "Learn more" button.
- Verbatim excerpts:
  > Kodiak tried the hyperscalers. GPU nodes were geographically separated from their petabytes of sensor data. Inter-node throughput wasn't built for distributed training. They were still looking at months of wait time.
  > With Lambda's NVIDIA HGX H100 1-Click Clusters, they were up and training in a week.
  > Kodiak doubled iteration speed with Lambda and didn't divert a single engineer to infrastructure.
  > "Lambda helped us identify the right cluster, stayed with us through every step, and when issues came up post-launch, someone was in the Slack channel within minutes." -- Shubham Shrivastava, Head of AI, Kodiak
  > Headlines: "Kodiak chose Lambda over hyperscalers" / "Kodiak trained a better model, faster" / "How Kodiak stayed focused on autonomy"
- Proof devices: named customer + title, before/after (months to a week), support-response anecdote
- CTA(s): Learn more
- Voice notes: story-first, plain English, one metric per variant. The support-in-Slack detail is concrete and human.
- Borrow / avoid for Nebius: Borrow the three-variant split (pain, metric, quote) for each M&E evidence-register customer. Avoid the "chose X over hyperscalers" headline, which is displacement framing that conflicts with our additive stance.

### Entry: 14 | Lambda | Google Search Ads (GB300, managed Kubernetes)
- URL: https://adstransparency.google.com/?region=US&domain=lambda.ai (about 300 ads)
- Date: observed 2026-09-28
- Audience / funnel stage: decision
- Structure: 1. SKU or product headline 2. Scale claim 3. Sitelinks (AI cloud pricing, Blackwell Ultra, On-demand B200s, Apply for research grant)
- Verbatim excerpts:
  > NVIDIA GB300 NVL72 - Single-tenant clusters - Faster training & inference
  > NVIDIA GB300 NVL72. Rack-scale systems optimized for AI reasoning. Superclusters for mission-critical AI with 4,000 to 165,000+ NVIDIA GPUs. Bare metal access.
  > Fully managed Kubernetes
  > Deploy, build, and scale AI on high-performance, private Kubernetes cloud clusters. Focus on building and deploying models while Lambda manages your Kubernetes solution. ... 24/7 dedicated support.
- Proof devices: cluster-size range as a capacity claim, "single-tenant"
- CTA(s): sitelinks, including "Apply for research grant" (a program touch inside a search ad)
- Voice notes: spec-forward, with "single-tenant" and "bare metal" as the differentiators.
- Borrow / avoid for Nebius: Borrow putting a program (credits or grants) into sitelinks.

### Entry: 14 | Together AI | LinkedIn Single Image Ad: "unit economics" with Hedra and Decagon
- URL: https://www.linkedin.com/ad-library/detail/1628960706
- Date: ran Sep 24 to 29, 2026. 1k to 5k impressions (Germany 30%, UK 22%, France 14%, Spain 10%). Paid for by Together Computer, Inc. Campaign UTM: "[DIGS] API / Inference".
- Audience / funnel stage: consideration to decision (EU inference buyers)
- Structure: 1. Two customer metrics as the opening sentences 2. Product line 3. Headline promise 4. Learn more, which goes to contact sales
- Verbatim excerpts:
  > Hedra cut cloud costs 60%. Decagon achieved 6× cost reduction per turn. Together Inference, built for unit economics that hold at scale.
  > The fastest output. The best token economics at scale.
- Proof devices: two named customers with metrics. Hedra is a generative video company, so this is an M&E-relevant proof point.
- CTA(s): Learn more (landing page: together.ai/contact-sales)
- Voice notes: opens with the numbers, no preamble. It uses superlatives ("fastest", "best") with no stated source in the ad.
- Borrow / avoid for Nebius: Borrow "metric, metric, positioning line" as a 3-sentence paid format, using only E-register metrics. Avoid unsourced superlatives.

### Entry: 14 | Together AI | LinkedIn and Google: day-0 model ads (GLM-5.3, DeepSeek V4.1 Flash)
- URL: https://www.linkedin.com/ad-library/search?accountOwner=Together%20AI ; Google: https://adstransparency.google.com/?region=US&domain=together.ai (about 200 ads)
- Date: observed 2026-09-28
- Audience / funnel stage: developer adoption
- Structure: 1. Spec triplet 2. "Built for [use case]" 3. "Try [model]"
- Verbatim excerpts:
  > 1M context window, 256K+ output tokens, configurable thinking effort. Built for repo-scale engineering and input-heavy a… [truncated in list view]
  > 1M context window. Three thinking effort levels. Built for repo-scale engineering, long-horizon agents, and security res… [truncated]
  > Headline CTA: "Try GLM-5.3" / "Try DeepSeek V4.1 Flash"
  > Google: "GLM-5.3 on Together AI - GLM-5.3 serverless on Together" / "Run GLM-5.3 on Together AI. Fast serverless API, no setup, instant access, pay as you go. Deploy GLM-5.3 serverless on Together AI in minutes. Read Blog." Sitelinks: "Pay-per-token pricing", "Low-latency GLM-5.3 API", "Reserve Today"
- Proof devices: specs only
- CTA(s): Try [model]
- Voice notes: telegraphic spec lists.
- Borrow / avoid for Nebius: This works only if we have day-0 availability. For M&E, the equivalent is "[video or audio model] live on Nebius", which requires coordination with the model labs.

### Entry: 14 | Crusoe | LinkedIn Single Image Ad: MLPerf Inference v6.1 on AMD MI355X
- URL: https://www.linkedin.com/ad-library/detail/1628598156 (companion GB200 NVL72 ad: https://www.linkedin.com/ad-library/detail/1628549856)
- Date: observed 2026-09-28 (Crusoe has 1,651 ads)
- Audience / funnel stage: consideration (technical evaluators)
- Structure: 1. Three-fragment headline number 2. What was submitted 3. "Largest ... in MLPerf history" 4. "The headline number is X. The three findings underneath it are more useful:" 5. Three bolded findings, each with a "so what" 6. Open-source manifests as proof 7. Link to results
- Verbatim excerpts:
  > 512 GPUs. 5.75 million tokens per second. Standard Ethernet.
  > To date, it is the largest MI355X inference submission by GPU count in MLCommons' MLPerf history.
  > The headline number is 5.75M tok/s. The three findings underneath it are more useful:
  > Scaling is predictable. Throughput held above 90% of ideal from 8 to 512 GPUs. If you know your tokens per second at 64 GPUs, you size 512 by multiplication.
  > The premium fabric was optional. The entire run coordinated over standard 200 Gb Ethernet.
  > It ran as an ordinary Kubernetes job. Same platform our customers run in production, same observability, same failure handling.
  > The manifests are open source, so none of it has to be taken on faith.
  > Companion ad: "One node exceeded the published reference. Four nodes scaled linearly. A topology change bought 2.5x."
- Proof devices: MLPerf (MLCommons), open-source repo, scaling efficiency percentage
- CTA(s): Full results, methodology and repo (lnkd.in link); card "Get the benchmarks."
- Voice notes: engineer-to-engineer. It translates each benchmark finding into a buyer consequence (capacity planning, BoM line item).
- Borrow / avoid for Nebius: Borrow the move "the headline number is X, the findings underneath are more useful", then the business translation. It is the best benchmark-ad structure in the set. Borrow "none of it has to be taken on faith".

### Entry: 14 | Crusoe | LinkedIn Video Ad: Fireworks AI customer story
- URL: https://www.linkedin.com/ad-library/detail/1629369006
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: 1. Customer quote 2. Customer scale metric 3. Growth metric 4. Three arrow bullets (mechanism) 5. Outcome line 6. Read the full story
- Verbatim excerpts:
  > "This was not tens of nodes or hundreds of nodes, but thousands of nodes on extremely short notice… We were able to strike a deal within a couple of days, and we got those nodes up and running within a few hours of signing." Chenyu Zhao , Co-founder, Fireworks
  > Fireworks AI serves 40 trillion tokens a day, and every one runs on a GPU somewhere. Their GPU fleet grew 10x in a year.
  > → A Crusoe engineer responds within minutes, and the median issue is resolved in under four hours
  > → The two teams share monitoring and automated failure handling, with Fireworks observing 99.99% availability
  > Fastest turnaround from cluster delivery to serving customers: just hours.
- Proof devices: named co-founder quote, customer-observed availability, support SLA-like numbers
- CTA(s): Read the full story
- Voice notes: dense with numbers, uses arrows, and attributes the availability claim to the customer ("Fireworks observing").
- Borrow / avoid for Nebius: Borrow the attribution move ("customer observing 99.99%"), which keeps the metric honest. Other Crusoe testimonial ads in the list open with "🗣️". Emoji-led quotes are optional; skip them.

### Entry: 14 | Crusoe | Google Search and Display ads (managed inference)
- URL: https://adstransparency.google.com/?region=US&domain=crusoe.ai (about 200 ads)
- Date: observed 2026-09-28
- Audience / funnel stage: developer adoption
- Structure: Search: offer headline + four benefit fragments. Display: brand, headline, subhead, product line, Learn More.
- Verbatim excerpts:
  > Try for free - Get started with $5
  > Discover the new simplified path to production for AI workloads. Fully managed endpoints for rapid deployment. Tuned for maximum optimization. Optimize AI Workloads. Enterprise-Grade Security.
  > Display: "API keys for a fast path to production" / "Experiment with top open-source models and generate API keys in minutes." / "Crusoe inference engine with MemoryAlloy technology is tuned specifically for each model." / "Optimized Endpoints" / "Learn More"
- Proof devices: free-credit offer, named proprietary tech (MemoryAlloy)
- CTA(s): Try for free, Learn More
- Voice notes: generic SEM. The credit offer carries the ad.
- Borrow / avoid for Nebius: Borrow a small free credit as the paid-search hook for self-serve inference.

### Entry: 14 | Baseten | LinkedIn Single Image Ad: pyannoteAI diarization 9.6x faster (voice AI)
- URL: https://www.linkedin.com/ad-library/detail/1550938934
- Date: ran Sep 10 to 29, 2026
- Audience / funnel stage: consideration (voice AI and audio builders, M&E-adjacent: dubbing, transcription, localization)
- Structure: 1. Problem statement for a named workload 2. Technique + result 3. "Here's how we did it" 4. Blog card
- Verbatim excerpts:
  > Speaker diarization is one of the hardest problems in voice AI and the best-performing models can be too slow and expensive to run at scale.
  > We combined quality-aware quantization with index-based clustering to get pyannoteAI's models running 9.6x faster at 3x the throughput.
  > How Baseten makes pyannote's diarization models 9.6x faster
  > Using quality-aware quantization, index-based clustering, and scheduling optimizations
- Proof devices: named model partner, speedup and throughput multiples, engineering how-to
- CTA(s): blog (baseten.co/blog/how-baseten-makes-pyannotes-diarization-models-96x-faster/)
- Voice notes: problem-first technical content ad. The ad is a promoted engineering blog post.
- Borrow / avoid for Nebius: A strong template for M&E audio (dubbing and localization): name the workload, name the model partner, give one speedup, and link the how-to.

### Entry: 14 | Baseten | LinkedIn and Google: "Inference Engineering" book + GLM 5.3
- URL: https://www.linkedin.com/ad-library/detail/1568279864 ; Google: https://adstransparency.google.com/?region=US&domain=baseten.co (70 ads)
- Date: LinkedIn ran Sep 17 to 28, 2026
- Audience / funnel stage: awareness (category creation) and developer adoption
- Structure: book ad: provocation + format + headline + Download. Search: model + "Try it Now" + sitelinks.
- Verbatim excerpts:
  > Inference engineering doesn't have a textbook yet. So we wrote one. 264 pages, free PDF and audiobook.
  > There's no textbook. Now there is.
  > LinkedIn model ads: "Opus 5-level agentic performance. 30% of the cost. Try GLM-5.3 now." / "DeepSeek-V4.1-Flash is live on Baseten Model APIs, day 0."
  > Google: "GLM 5.3 on Baseten - Try it Now" / "GLM-5.3 offers 3 thinking levels (low, high, max) -- built for sustained agentic workflows." Sitelinks: "Plans & Pricing", "All Models", "No GPU Management Needed", "Deploy Now"
- Proof devices: book as authority, a comparison to a closed model on cost
- CTA(s): Download (baseten.co/inference-engineering/), Try Model API
- Voice notes: witty and confident. It creates a category ("inference engineering") and claims authorship of it.
- Borrow / avoid for Nebius: Borrow the category-defining asset idea (for example, a practical guide to generative-media serving economics). Avoid "X-level performance at 30% of the cost" claims we cannot source.

### Entry: 14 | Nscale | LinkedIn Video Ad + report series ("AI Native Advantage")
- URL: https://www.linkedin.com/ad-library/detail/1556157564 (landing page: https://www.nscale.com/industries/ai-native)
- Date: ran Sep 11 to 28, 2026 (Nscale has 601 ads)
- Audience / funnel stage: awareness to consideration (AI-native companies)
- Structure: 1. "Not one-size-fits-all" reframe 2. Co-engineering promise 3. Headline 4. Learn more. The report variants lead with one stat each.
- Verbatim excerpts:
  > Your AI workload is not one-size-fits-all. Your infrastructure should not be either.
  > Nscale works alongside AI-native teams to understand their models, performance requirements, and operating constraints, then build toward what they need.
  > AI is your product. Your infrastructure should be built around it.
  > Report variants (list view): "Open-source models grew from 11% to 38% of enterprise token volume year on year." / "Up to 40% of GPU capacity goes unused." / "Inference workloads are projected to account for roughly two-thirds of all AI compute by 2026." Headlines: "Own your token economics - Read the new Nscale report" / "Full-stack control at scale - Read the report to learn more"
- Proof devices: third-party-style market stats (source not shown in the ad)
- CTA(s): Learn more; Read the report
- Voice notes: consultative, "alongside" language, a mirrored-sentence structure.
- Borrow / avoid for Nebius: Borrow "works alongside ... then build toward what they need", which is additive and consultative. Avoid stats without visible sourcing.

### Entry: 14 | Nscale | LinkedIn Thought Leader Ad (employee post promoted): HumanX Amsterdam booth talk
- URL: https://www.linkedin.com/ad-library/detail/1563623754
- Date: ran Sep 15 to 28, 2026 (event Sept 22)
- Audience / funnel stage: awareness and event traffic
- Structure: 1. Aphorism hook 2. Context 3. "I'll be at the booth" personal invite 4. Topics 5. Place, date, time with pins
- Verbatim excerpts:
  > Models made AI famous. Infrastructure will decide who can scale it.
  > On Day 1 of HumanX Amsterdam, I'll be at the Nscale booth at 11 AM with Beth Robinson exploring how these layers come together and why the next phase of AI will be shaped as much by the infrastructure underneath the model as the model itself.
  > We'll look at NVIDIA's five-layer AI stack, what it takes to build AI factories at scale, and why energy, networking, fleet operations, and sovereign infrastructure are becoming fundamental parts of the AI architecture.
- Proof devices: named presales architect, NVIDIA framework reference
- CTA(s): event link
- Voice notes: first person, human, event-driven.
- Borrow / avoid for Nebius: Borrow Thought Leader Ads (promoting an M&E specialist's own post) for NAB, IBC and SIGGRAPH booth traffic. They read as a person, not a brand.

### Entry: 14 | fal | Google Search Ad (model access)
- URL: https://adstransparency.google.com/?region=US&domain=fal.ai (95 ads)
- Date: observed 2026-09-28
- Audience / funnel stage: developer adoption
- Structure: model-name headline + catalogue-breadth line
- Verbatim excerpts:
  > Get MiniMax H3 Model API
  > Access 600+ production-ready image, video & audio models via one unified API.
- Proof devices: catalogue size
- CTA(s): implicit (click to model page)
- Voice notes: minimal and literal. It bids on model names people search for.
- Borrow / avoid for Nebius: fal wins M&E developer search by bidding on generative-media model names. Nebius cannot outbid that head-on. Target the serving-economics and capacity terms instead.
- Note: no fal advertiser was found in the LinkedIn Ad Library (the "fal" and "fal.ai" searches returned unrelated advertisers).

### Entry: 14 | AWS | LinkedIn ads: re:Invent 2025 for M&E leaders
- URL: https://www.linkedin.com/ad-library/detail/838106156 ; list: https://www.linkedin.com/ad-library/search?accountOwner=Amazon%20Web%20Services&keyword=media%20entertainment (55 ads)
- Date: late 2025 (re:Invent Dec 1 to 5, 2025)
- Audience / funnel stage: awareness to event registration (M&E executives)
- Structure: 1. Community promise 2. Marquee customer logos in text 3. Date and place 4. Register
- Verbatim excerpts:
  > Connect with media & entertainment leaders transforming the industry with AWS. Learn how Disney, Netflix, and Warner Bros. Discovery create breakthrough experiences using AWS Media Services. Build valuable partnerships within the largest M&E cloud community.
  > Headline: "Connect with cloud ops experts at AWS re:Invent"
  > Other list-view variants: "Join fellow media and entertainment leaders December 1-5 in Las Vegas." / "Transform content production, streaming, and monetization with cloud solutions." / eBooks: "Power Media Experiences with Machine Learning", "Transform Your Media Supply Chain"
- Proof devices: marquee logos, "largest M&E cloud community" (scale claim)
- CTA(s): Learn more / Register now
- Voice notes: corporate, logo-driven, localized into KR, IT, ES and DE.
- Borrow / avoid for Nebius: We cannot match the logo wall. Differentiate on burst capacity for the workloads those logos already run elsewhere (the additive frame).

### Entry: 14 | Google Cloud | LinkedIn ad: Believe (music) on Gemini Enterprise, France
- URL: https://www.linkedin.com/ad-library/detail/1524132484
- Date: ran Sep 1 to 29, 2026. 300k to 500k impressions, 100% France. Paid for by ESSENCE GLOBAL LIMITED (agency).
- Audience / funnel stage: awareness (French enterprise)
- Structure: 1. Named local customer + product 2. Scale of team 3. Outcome for artists 4. Headline card
- Verbatim excerpts:
  > Believe accompagne la transformation rapide de l'industrie musicale grâce à Gemini Enterprise.
  > Ses 2 000 experts s'appuient sur l'IA pour affiner les stratégies marketing et optimiser les opérations.
  > Découvrez Gemini Enterprise
- Proof devices: national-champion customer (Believe, alongside Carrefour and Valeo in sibling ads)
- CTA(s): Learn more (cloud.google.com/ai)
- Voice notes: in-language, one local hero customer per ad.
- Borrow / avoid for Nebius: Borrow in-market hero-customer ads for EU M&E (IBC audience) if we have a quotable EU customer.

### Entry: 14 | Oracle (OCI) | LinkedIn Thought Leader Ad: EU Sovereign Cloud (EVP post)
- URL: https://www.linkedin.com/ad-library/detail/1558440603
- Date: observed 2026-09-28 (Oracle also runs DACH and Benelux exec variants: https://www.linkedin.com/ad-library/search?accountOwner=Oracle&keyword=GPU)
- Audience / funnel stage: awareness (EU regulated enterprises)
- Structure: 1. "First" claim 2. How the story evolved 3. Three emoji-bulleted proof points 4. Principle statement 5. Read more
- Verbatim excerpts:
  > Nearly three years ago, Oracle did something no hyperscaler had done before -- we launched EU Sovereign Cloud, a dedicated sovereign public cloud built specifically for the European Union.
  > Capacity has grown by over 400% to meet demand, and we've now deployed Nvidia GPU shapes into EU Sovereign Cloud. This enables generative AI and inference workloads to run entirely within a sovereign environment.
  > Sovereignty in the cloud is not a compliance checkbox. It's an architecture decision, and one that needs to be made from day one.
- Proof devices: first-mover claim, growth percentage, 34 countries and 16 industries
- CTA(s): Read more (lnkd.in)
- Voice notes: executive first person, principle-led.
- Borrow / avoid for Nebius: The "X is not a checkbox, it is an architecture decision" construction is reusable for EU data residency in M&E (rights-managed content).

### Entry: 14 | Microsoft Azure | LinkedIn ads (list view only)
- URL: https://www.linkedin.com/ad-library/search?accountOwner=Microsoft%20Azure&keyword=AI%20infrastructure (93 ads)
- Date: observed 2026-09-28
- Audience / funnel stage: awareness
- Structure: event promo (Microsoft Azure Summit) + get-started-free
- Verbatim excerpts (list view):
  > Automate setup, manage infrastructure, and keep the work flowing with Azure. Get started for free.
  > Fragile systems are the last thing your scaling org needs right now
- Proof devices: none
- CTA(s): Get started for free; Summit registration
- Voice notes: generic. There was no M&E-specific Azure paid creative in these results.
- Borrow / avoid for Nebius: Nothing to borrow.

---

## 15. Social posts (X, YouTube)

### Entry: 15 | fal | X launch posts (ElevenLabs v4, Seedance US-hosted 4K, Kling 4.0)
- URL: https://x.com/fal ; posts https://x.com/fal/status/2104630460542325071 , https://x.com/fal/status/2104405575274487918 , https://x.com/fal/status/2104610811444609225
- Date: 2026-09-28
- Audience / funnel stage: developer adoption (generative media builders)
- Structure: 1. "[Model] now available on fal." 2. Capability sentence in creator language 3. Variant note 4. Reply post with "Try it here today" links
- Verbatim excerpts:
  > Eleven v4 and Eleven v4 Turbo are now available on fal.
  > ElevenLabs' most expressive text-to-speech, directed with inline audio tags like [whispers] and [laughs]. Emotion shifts mid-sentence, character voices and speech in 100 languages.
  > We're excited to share that US-hosted Seedance 2.0 now supports 1080p and 4K video generation on fal.
  > This follows the 1080p rollout for US-hosted Seedance 2.5 last week, bringing higher-resolution generation to fal customers on US-hosted infrastructure.
  > Kling 4.0 is coming soon to fal.
  > Try it here today!
- Proof devices: model-lab partner names, a "US-hosted" data-location claim for enterprise media buyers
- CTA(s): Try it here today (model-page links)
- Voice notes: high cadence (several launches a day), creator vocabulary (expressive, lip sync, narrative coherence), zero infra jargon.
- Borrow / avoid for Nebius: Note "US-hosted" as a proof point aimed at studios worried about where content is processed. Nebius can say the same thing about its own regions.

### Entry: 15 | Together AI | X posts (customer quote, open release, NVIDIA launch partner)
- URL: https://x.com/togethercompute ; https://x.com/togethercompute/status/2103150120221184155 , https://x.com/togethercompute/status/2102882216950763814 , https://x.com/togethercompute/status/2104562672335548595
- Date: 2026-09-23 to 2026-09-29
- Audience / funnel stage: developer adoption and consideration
- Verbatim excerpts:
  > "We discovered early on that it's really hard to reliably deploy AI in the real world. Frontier models are really strong, but they're really slow for real-time use cases."
  > See how @DecagonAI partners with Together to power its voice AI concierge.
  > We're releasing tev1-4B-experimental ... We're making it available on Together serverless at $0.042/M input & $0/M output. Also releasing the data recipe & a tutorial on how to finetune your own (Tev1 cost $17 to train!).
  > We are proud to be launch partners for NVIDIA Open Agent Safety Platform.
  > Qwen3.8-Flash is 40% off through the rest of the month, making now a perfect time to run your evals.
- Proof devices: customer pull-quote, a research release with its cost (the $17 post drew 1,284 likes, the top engagement in the set), NVIDIA launch-partner status
- CTA(s): sign-in links
- Voice notes: research-lab generosity (recipes, tutorials) plus promotions.
- Borrow / avoid for Nebius: The best-performing post gives something away with a specific, tiny cost number. Open recipes outperform promotions.

### Entry: 15 | CoreWeave | X event countdown and speaker shout-outs (Fully Connected)
- URL: https://x.com/CoreWeave ; https://x.com/CoreWeave/status/2104731013826175189 , https://x.com/CoreWeave/status/2104711554604372335
- Date: 2026-09-28 to 29
- Audience / funnel stage: community and expansion
- Verbatim excerpts:
  > #FullyConnected26 starts before the keynotes do. And we're kicking it off in style with Pioneer's Night.
  > Bring the question you'd normally save for the hallway. And stay for the DJ.
  > Congrats @drfeifei and the @theworldlabs team. She's on our Day 2 keynote stage at #FullyConnected26 on Thursday.
  > One Battle After Another...but it's one night only! (BattleBots night with Lukas Biewald)
- Proof devices: celebrity AI speaker (Fei-Fei Li, World Labs, a 3D world-model company relevant to games and VFX)
- CTA(s): attend
- Voice notes: playful, emoji-light, and it echoes the paid copy word for word. Low engagement (3 to 27 likes).
- Borrow / avoid for Nebius: Keep social and paid lines consistent, as they do. Expect low organic reach on event hype.

### Entry: 15 | Lambda | X posts (infrastructure thesis, community, research, podcast)
- URL: https://x.com/LambdaAPI ; https://x.com/LambdaAPI/status/2103561179029487947 , https://x.com/LambdaAPI/status/2104268664144847178 , https://x.com/LambdaAPI/status/2103469320076734904
- Date: 2026-09-24 to 28
- Verbatim excerpts:
  > AI compute is not becoming a commodity.
  > The industry is building vertically integrated infrastructure, reaching from software and networking to the physical sites and power that make large-scale compute possible.
  > The stakes are physical.
  > Lambda is coming to Mayes County, Oklahoma. The new data center will deploy closed-loop cooling to reduce water use, and Lambda will pay 100% of its energy costs.
  > Listen to the full conversation with @LambdaAPI's CTO below on the @FoundersInArms podcast
  > CVP (UC San Diego + Lambda, WACV 2026) fixes this ... SQA3D EM: 58.6 → 62.3
- Proof devices: capacity target (3 GW by 2030), community commitments, academic research numbers, third-party podcast appearances
- Audience / funnel stage: awareness (investors, community, researchers)
- CTA(s): read, listen
- Voice notes: contrarian one-liners ("is not becoming a commodity"), short-line stacking.
- Borrow / avoid for Nebius: The "good neighbor" data-center post is a template for community-license messaging. The founder-podcast circuit (earned media, amplified on owned social) is a touch Nebius could use for M&E leaders.

### Entry: 15 | Replicate | X launch posts (video models, promo pricing)
- URL: https://x.com/replicate ; https://x.com/replicate/status/2100589658073698466 , https://x.com/replicate/status/2104632869364588672
- Date: 2026-09-08 to 28
- Audience / funnel stage: developer adoption
- Verbatim excerpts:
  > Introducing P-Video-2-Pro, from @PrunaAI . Built on @MiniMax_AI H3, generate 5-second 480p/720p video in seconds. For the next week, its 50% off, starting at just $0.01/s.
  > The latest video model from @prunaai at the edge of the preference × speed and preference × price Pareto frontiers.
  > GPT Image 2.5 is live on Replicate. For precise image editing, sharper details, and higher multi-turn editing consistency.
- Proof devices: partner tagging, per-second price
- CTA(s): model links
- Voice notes: terse, partner-amplifying. Per-second video pricing is the hook.
- Borrow / avoid for Nebius: Per-second or per-asset pricing talks to media buyers better than per-GPU-hour does.
- Note: no Replicate advertiser was found in the LinkedIn Ad Library ("Replicate" returned "Replicant").

### Entry: 15 | Crusoe | X posts (validation, energy story, out-of-home)
- URL: https://x.com/CrusoeAI ; https://x.com/CrusoeAI/status/2103605719123570724 , https://x.com/CrusoeAI/status/2104683661656567814 , https://x.com/CrusoeAI/status/2103883318462718235
- Date: 2026-09-25 to 29
- Verbatim excerpts:
  > 512 Blackwell Ultra GPUs. 8 frontier models, 56B to 1T params. BF16, FP8, NVFP4. Every config met @NVIDIA Exemplar criteria on Crusoe Cloud
  > Crusoe was founded on a simple idea: bring compute where energy already exists, not the other way around.
  > Your commute just got a little more interesting. 📍 101, Bay Area (billboard post; the LinkedIn ad list also shows "Crusoe is live in Times Square! 🗽")
- Proof devices: NVIDIA validation, founding-myth line, OOH billboards (Highway 101, Times Square)
- Audience / funnel stage: awareness
- CTA(s): blog links
- Voice notes: triplet fragments again, consistent with Crusoe's paid voice.
- Borrow / avoid for Nebius: Note that OOH on Highway 101 plus Times Square is now part of the neocloud brand-war kit (Baseten wraps rideshare cars too). Relevant to NAB and SIGGRAPH city takeovers.

### Entry: 15 | Baseten | X posts at GTC (live keynote quote, stunt)
- URL: https://x.com/baseten ; https://x.com/baseten/status/2033622003018830198 , https://x.com/baseten/status/2033579070425047194 , https://x.com/baseten/status/2032486928344621206
- Date: 2026-03-13 to 16 (GTC week; the account has been quiet since)
- Verbatim excerpts:
  > Live from Jensen's keynote remarks at GTC: "The inflection point of inference has arrived. ..."
  > Need to hail a ride to or from the conference? Reply or repost with a picture of our Baseten-wrapped rideshare cars for a voucher.
  > Visit us at Booth #931 for swag, a demo, a signed copy of Inference Engineering -- and more.
- Proof devices: borrowing NVIDIA's CEO words as category validation, a physical stunt
- Audience / funnel stage: event traffic
- CTA(s): visit booth, repost for voucher
- Voice notes: live-tweet plus stunt.
- Borrow / avoid for Nebius: Quoting the keynote verbatim to validate your category is cheap and effective. The rideshare wrap is a memorable event stunt.

### Entry: 15 | CoreWeave | YouTube trade-press interview: IBC 2026 (Monique Bradshaw, Head of Product, M&E)
- URL: https://www.youtube.com/watch?v=1AUiR-A3Egk (uploaded by postPerspective, 2026-09-24, 2:34)
- Date: 2026-09-24
- Audience / funnel stage: awareness (post-production and VFX trade audience)
- Structure: 1. Self-introduction by M&E title 2. Why IBC 3. New product (Conductor for AI beta) 4. Trend observation 5. "Give it a spin"
- Verbatim excerpts (description, then auto-transcript):
  > CoreWeave highlighted its new Conductor for AI beta, offering on-demand LoRA training, inference, and API-driven compute built on its render/HPC platform.
  > I'm the head of product for media and entertainment at CoreWeave.
  > the easy button for someone to come in and do complex image generation and rendering without having to understand the complexity of a deeply technical back-end cloud infrastructure.
  > we've really moved from "Is AI happening? What does that mean?" to creative companies really doubling down and bringing AI fully into their workflows.
  > we have a product out in open beta called Conductor for AI, and you can find that at our website. And just come on in and give it a spin.
- Proof devices: M&E-titled spokesperson, trade-press placement
- CTA(s): try the beta
- Voice notes: plain spoken, "easy button" framing, no specs.
- Borrow / avoid for Nebius: Trade-press booth interviews (postPerspective) are cheap, and they are the channel CoreWeave uses to reach VFX buyers. Nebius should book these at NAB, IBC and SIGGRAPH with an M&E spokesperson.

### Entry: 15 | CoreWeave | YouTube trade-press interview: SIGGRAPH 2026 (Mac Moore, GM M&E)
- URL: https://www.youtube.com/watch?v=EsZLuwab3YY (postPerspective, 2026-07-29, 7:37)
- Date: 2026-07-29
- Audience / funnel stage: awareness to consideration (studios, post, creator economy)
- Verbatim excerpts (auto-transcript, lightly garbled by the captioner):
  > this year is this interesting inflection point of AI really becoming a production partner with a lot of the industry studios, participants, creator economy.
  > the value benefit of Conductor is that scheduling and orchestration of complex workloads in a very simple way. And doing that across multiple cloud providers.
  > allow Conductor to broker that work across CoreWeave, across AWS, or across GCP and get pre-flight information on what that work would entail in terms of compute horsepower needed, the cost of that and the time associated with that run all before all before the render actually takes place.
  > I think it goes well beyond post.
- Proof devices: an acquired M&E brand (Conductor, 2023) as credibility, agent/MCP integration
- CTA(s): implicit
- Voice notes: candid ("death of SaaS"), and it states the moat outright.
- Borrow / avoid for Nebius: CoreWeave's M&E pitch is multi-cloud brokering with pre-flight cost estimates. Nebius's additive stance is similar, so our copy should say what we add to a multi-cloud pipeline (capacity and serving economics) rather than compete for the orchestration layer.

---

## 16. Email and newsletters

### Entry: 16 | CoreWeave | "Justification letter" email template for Fully Connected 2026
- URL: https://cdn.prod.website-files.com/62ba1fb86485b6d5029975c4/6a16ffc07607ff99c465dc41_Fully%20Connected%202026_Justification%20Letter_CoreWeave.docx (linked from https://www.coreweave.com/fully-connected-2026 as "Download justification kit")
- Date: 2026 (event Sept 29 to Oct 1)
- Audience / funnel stage: conversion (attendee to budget approver)
- Structure: 1. To/From/Re memo header 2. The request 3. "Why I'm making this request" 4. What the conference covers (four tracks) 5. What I'll take away 6. Fill-in "Where it connects to our work" 7. The ask (cost) 8. What I expect to deliver (1 week, 60 to 90 days) 9. Case for approval
- Verbatim excerpts:
  > Re: Request to attend Fully Connected 2026
  > The event is built around one premise: most organizations aren't set up for what running AI in production actually requires.
  > Industry applications (physical AI, robotics, quantitative systems, media, and life sciences)
  > The conference is also structured for real exchange -- not vendor pitches -- with direct access to CoreWeave's product and engineering teams
  > Within one week of returning, I'll deliver a written summary of key takeaways and their relevance to our current priorities.
  > Two focused days at $899 is a high-return investment in our ability to build and scale AI successfully.
- Proof devices: attendance scale (2,000+), a deliverables commitment
- CTA(s): the attendee sends it to their manager
- Voice notes: written in the buyer's voice, with fill-in brackets. Note an internal inconsistency: the letter quotes "$899 at the early bird rate (deadline July 29) or $1,299 at standard pricing", while the live page lists Standard at $899.
- Borrow / avoid for Nebius: Borrow this for any Nebius M&E summit or workshop. Keep prices consistent across assets.

### Entry: 16 (gap note) | All | Newsletters and nurture email
- URL: n/a
- Date: checked 2026-09-28
- What was checked: public archives (milled.com, Substack, "view this email in your browser" searches) and the user's own Outlook for senders at coreweave.com, together.ai, lambda.ai and baseten. No competitor-authored newsletter archive or received email turned up.
- The closest substitute is CoreWeave's LinkedIn Message Ads (see Paid). They are sponsored InMail written as a one-to-one email (salutation token, question, offer, sign-off question), which is effectively its email nurture track run on LinkedIn.
- Borrow / avoid for Nebius: To collect real nurture emails, subscribe a monitored inbox to each competitor's newsletter and webinar forms.

---

## 9. Events and conference touches

### Entry: 9 | CoreWeave | Fully Connected 2026 (owned conference)
- URL: https://www.coreweave.com/fully-connected-2026
- Date: Sept 29 to Oct 1, 2026, Moscone South
- Audience / funnel stage: expansion and consideration (practitioners, execs, analysts, press)
- Structure: 1. Register hero 2. Stat band (tracks, breakouts, labs) 3. Keynote speakers (CoreWeave execs, NVIDIA's Ian Buck, Fei-Fei Li, Sarah Guo, Sean Evans of Hot Ones) 4. Six "Built for ..." pillars 5. "Make the case to your boss" kit 6. Persona cards (eight roles) 7. Pricing ($899; $0 for media and analysts) 8. Call for content 9. FAQ
- Verbatim excerpts:
  > Built for inspiration / Built for connection / Built for training / Built for learning / Built for discovery / Built for celebration
  > 2,000+ engineers, leaders, and executives in one room
  > Need to make the case to your boss?
  > CTO / VP engineering: You're making the infrastructure calls that determine whether your AI strategy succeeds or stalls.
  > Customer case studies with real, measurable outcomes
  > CTAs: "Register now" / "Download justification kit" / "See the agenda" / "Become a sponsor" / "Request access"
- Proof devices: speaker wall, attendance number, a sponsorship tier named after CoreWeave Ventures
- CTA(s): Register now
- Voice notes: anaphora ("Built for ..."), persona-by-persona second person.
- Borrow / avoid for Nebius: Borrow the persona cards and the boss-justification kit for any M&E owned event.

### Entry: 9 | CoreWeave (Conductor) | SIGGRAPH 2026 landing page
- URL: https://www.conductortech.com/siggraph-2026
- Date: July 19 to 23, 2026, Los Angeles
- Audience / funnel stage: consideration (VFX and animation studios)
- Structure: 1. "Conductor by CoreWeave - One Platform for AI & Render in the Cloud." 2. M&E thesis paragraph 3. Free exhibition pass code 4. ImagenWorlds thought experiment 5. Three benefit blocks 6. Meeting room + co-sponsored party 7. Contact
- Verbatim excerpts:
  > Conductor by CoreWeave - One Platform for AI & Render in the Cloud.
  > GenAI, GPU Rendering and Agentic Workflows are set to combine and transform VFX and media creation workflows and CoreWeave is leading that charge.
  > Get a SIGGRAPH 2026 Exhibition Pass using the code CORE5079 when you register for the event.
  > Tap into a virtually unlimited scale of NVIDIA GPUs and CPU compute that are highly optimized for rendering on-demand and at scale.
  > Post Perspective Party, co-Sponsored by CoreWeave ... "La Casita" @ Hotel Figueroa
  > CTAs: "Schedule a meeting with CoreWeave today." / "Register today" / "Contact Us for an Invitation"
- Proof devices: named DCC tools (Houdini, Nuke), trade-press co-sponsorship
- CTA(s): schedule a meeting, free pass code, party invite
- Voice notes: studio-native vocabulary ("run-away frames", "final frames").
- Borrow / avoid for Nebius: The free exhibition pass code is a cheap, high-yield SIGGRAPH and NAB tactic. So is co-hosting a party with a trade outlet (postPerspective).

### Entry: 9 | CoreWeave | NVIDIA GTC 2026 recap blog
- URL: https://www.coreweave.com/blog/from-nvidia-gtc-2026-to-production-what-coreweave-showed-and-why-it-matters
- Date: 2026 (post-GTC, March to April)
- Audience / funnel stage: consideration
- Structure: 1. Keynote framing 2. "What GTC made clear" 3. Elite Sponsor presence and "CoreWeave House" 4. Launches 5. "Patterns emerging across AI teams" (three themes) 6. Demo library 7. Closing line
- Verbatim excerpts:
  > As an Elite Sponsor, CoreWeave showed up big on the expo floor and at the CoreWeave House, with presentation, discussions, and fireside chats all focused on what it looks like when cloud infrastructure is purpose-built for AI.
  > teams are no longer talking about AI systems in terms of simple uptime or downtime. More often, they are dealing with degradation
  > AI is starting to behave less like a static pipeline and more like a loop
  > helping teams move faster, operate with more confidence, and stay ready for anything.
- Proof devices: sponsor tier, a "CoreWeave House" side venue, site banner "Three-time Platinum. Still the only one.", related post "CoreWeave Leads Cloud Providers in MLPerf® Inference v6.1 Performance with NVIDIA Blackwell Ultra"
- CTA(s): explore sessions and demos; on-demand webinars
- Voice notes: turns booth conversations into "patterns we heard", which is a strong recap device.
- Borrow / avoid for Nebius: Borrow "what we heard from customers at the booth" as the recap structure after NAB and IBC.

### Entry: 9 | Together AI | NVIDIA GTC 2026 event hub (Diamond Sponsor)
- URL: https://www.together.ai/events/nvidia-gtc-2026
- Date: Mar 16 to 19, 2026
- Audience / funnel stage: consideration and developer adoption
- Structure: 1. Sponsor tier badge 2. "Everything that happened at GTC, all in one place." 3. On-demand sessions with customer co-speakers (Cursor, Decagon) 4. GTC-timed news (Series C, YC cluster) 5. Upcoming events (The AI Conference, "The Science of Speed", "Together Table: AI Leaders" dinner at Carbone NYC)
- Verbatim excerpts:
  > Diamond Sponsor
  > Everything that happened at GTC, all in one place.
  > Get recaps and replays from the show floor and beyond, including on-demand sessions and everything we shipped for developers, engineers and researchers building on the AI Native Cloud.
  > Hard-won lessons from production inference at scale (Ce Zhang with Cursor)
- Proof devices: customer co-presenters, a funding announcement timed to the show
- CTA(s): Watch Session
- Voice notes: evergreen hub page that turns into a recap after the show.
- Borrow / avoid for Nebius: Build each show page as a before/after hub (preview, then replays), not a single-use page. Put customers on stage with us.

### Entry: 9 | Baseten | NVIDIA GTC 2026 event page
- URL: https://www.baseten.co/resources/event/nvidia-gtc/
- Date: Mar 16 to 19, 2026
- Audience / funnel stage: consideration
- Structure: 1. Join us 2. Platform paragraph 3. "Ways to connect" list: expo talk, partner dinner (Vultr), partner happy hour (Braintrust and AWS), booth with ice cream
- Verbatim excerpts:
  > Tuesday March 17, Join Baseten and Vultr at our AI Leaders Dinner
  > Wednesday March 18, Join Baseten, Braintrust & AWS for Happy Hour
  > Everyday Visit us at Booth #931 for a demo and SWAG and custom Humphry Slocombe Ice Cream!
- Proof devices: partner co-hosts, including a hyperscaler (AWS)
- CTA(s): Register Here
- Voice notes: an itinerary, not a pitch.
- Borrow / avoid for Nebius: A partner-co-hosted side-event stack (dinner, happy hour, booth) is the standard neocloud GTC playbook. Split costs with partners.

### Entry: 9 | Lambda | NVIDIA GTC 2026 preview (Platinum sponsor)
- URL: https://lambda.ai/blog/lambda-at-gtc-2026-an-early-preview
- Date: March 10, 2026
- Audience / funnel stage: consideration (frontier labs, enterprise AI leaders)
- Structure: 1. Sponsor tier and booth 2. "Why Lambda is at GTC" 3. Thesis 4. Superclusters bullets 5. Two live demos 6. Expert session 7. "When we say we're ready, we mean:" checklist
- Verbatim excerpts:
  > Built for AI. Ready for Superintelligence.
  > It's not a generic capacity. It's infrastructure, built with intent.
  > Deterministic performance / No noisy neighbors / Full control over security and compliance / Direct co-engineering with infrastructure experts
  > One shows what Lambda can sustain. The other shows how fast you can move. Both matter in production.
  > When we say we're ready, we mean:
- Proof devices: live dashboards at the booth (training loss, throughput, GPU utilization)
- CTA(s): book a meeting (lambda.ai/nvidia-gtc)
- Voice notes: declarative, with "not X, it's Y" contrasts.
- Borrow / avoid for Nebius: A live-telemetry booth demo is a strong proof device. For M&E, show a live render or video-generation queue with cost per asset.

### Entry: 9 | fal | GenMedia Conference 2026 (owned, M&E flagship)
- URL: https://www.genmediaconf.com/ (registration via https://fal.ai/events/genmedia-conference-2026-registration-zffjcto6)
- Date: September 24, 2026, San Francisco
- Audience / funnel stage: awareness and thought leadership (studios, creators, labs, VCs)
- Structure: 1. Interactive generative hero 2. Register / Email us 3. About (with last year's headliner) 4. Theme 5. Speaker wall (Hollywood + labs + fal team)
- Verbatim excerpts:
  > GMC 2026 is the defining event for generative media, bringing together the minds shaping the future of creativity, technology, and production, where frontier research meets real-world application at scale.
  > Following a landmark year headlined by Jeffrey Katzenberg, Founder of DreamWorks and Managing Partner at WndrCo, GMC has become the epicenter for the industry's most important conversations.
  > This Year's Theme: The New Original
  > Every creative in the room has a project that lives in a drawer.
  > Speakers include Taika Waititi (Filmmaker, Actor), Albert Cheng (Head of AI Studios, Amazon MGM Studios), Stephan Bugaj (SVP, GenAI Content & Technology, JioStar), Justine Moore (a16z), Jeffrey Kember (NVIDIA)
- Proof devices: Hollywood talent and studio executives, frontier-lab founders
- CTA(s): Register, Email us
- Voice notes: creative and emotional, not technical. "The New Original" is a theme, not a product.
- Borrow / avoid for Nebius: This is the M&E owned-event benchmark. Nebius will not out-glamour it. Being a sponsor or speaker there is probably worth more than hosting a rival event.

### Entry: 9 | Together AI | London community meetup with MiniMax (Luma invite)
- URL: https://luma.com/together-s3r6 (promoted via LinkedIn ad https://www.linkedin.com/ad-library/detail/1599811586)
- Date: Sept 16, 2026, London
- Audience / funnel stage: community and developer adoption
- Structure: 1. Location hook 2. Co-host model lab 3. Four questions attendees wrestle with 4. Named speakers 5. "Come for / stay for" close
- Verbatim excerpts:
  > London, we're coming your way 🇬🇧
  > Together AI & MiniMax are bringing together builders, researchers, and technical leaders for a community meetup: Open by design: The economics of AI in production.
  > • Where open models create real cost savings
  > Come for the technical conversation. Stay for the pizza, drinks, and good company 🍕🍻
  > Request to join: luma.com/together-s3r6
- Proof devices: model-lab co-host
- CTA(s): Request to join
- Voice notes: casual, question-led agenda.
- Borrow / avoid for Nebius: Co-host meetups with a video or audio model lab around "the economics of generative media in production".

### Entry: 9 | AWS | NAB Show 2026 (page + blog)
- URL: https://aws.amazon.com/media/nab-2026/ ; https://aws.amazon.com/blogs/media/aws-brings-ai-powered-scale-to-storytellers-at-nab-2026/
- Date: April 18 to 22, 2026
- Audience / funnel stage: awareness to consideration (broadcasters, streamers, studios, sports)
- Structure: 1. Tagline 2. Demos in four zones 3. Experiential stunt (Cloud Court Challenge with MLSE) 4. Amazon Entertainment Loft 5. Theater + Builder Lab 6. New service spotlight (Elemental Inference) 7. Session list with named customers
- Verbatim excerpts:
  > Create. Connect. Captivate.
  > From the stadium to the newsroom, AWS is empowering media and entertainment companies move beyond the boundaries of traditional workflows
  > The new fully managed service applies AI in parallel with live video encoding, enabling broadcasters and streamers to automate 16:9 vertical video creation in 6-10 seconds.
  > Discover the innovations media companies are already making with the cloud through 20+ AWS Theater sessions featuring Prime Video, AMC, Sinclair, Fan Duel, the National Basketball Association (NBA)
  > AI is no longer a horizon technology -- it's on the lot, in the edit suite, inside the pitch room, and embedded in the recommendation engine.
  > Women in Media: Walk the Floor
- Proof devices: named customers on stage (Fox, PGA TOUR), Amazon's own properties as proof, a hands-on demo stunt
- CTA(s): Schedule a meeting, Explore the demos, Register
- Voice notes: benefit-led and aspirational, with a "from X to Y" sweep.
- Borrow / avoid for Nebius: "It's on the lot, in the edit suite, inside the pitch room" is a strong concrete-place construction. Write M&E copy the same way, in terms of places in the workflow.

### Entry: 9 | AWS | IBC 2026 preview blog
- URL: https://aws.amazon.com/blogs/media/aws-at-ibc-2026-how-ai-is-transforming-the-way-media-gets-made/
- Date: late August 2026 (event Sept 11 to 14)
- Audience / funnel stage: awareness to consideration
- Structure: 1. Show context and attendance 2. Special events (breakfasts, Women in Media and Tech, Studios/Creators/Music breakfast) 3. Hands-on microdrama studio 4. Startups zone + co-sponsored IGNITE area with NVIDIA 5. Amazon properties loft 6. Theater and stage sessions 7. Book a meeting
- Verbatim excerpts:
  > At the AWS Stand (5.C90) in Hall 5, visitors can create their own microdrama with help from AI.
  > In minutes, guests become creators and each walk away with a personalized microdrama clip.
  > Prime Video, Amazon MGM Studios, Amazon Luna, and Twitch all run on the same AWS services available to every customer.
  > AWS is also co-sponsoring the IGNITE Startup area with NVIDIA
- Proof devices: "we run our own studios on it", named startups, named customer speakers (BBC, Untold Studios, Sony Pictures, Warner Bros. Discovery)
- CTA(s): Book a meeting
- Voice notes: an itinerary that doubles as proof.
- Borrow / avoid for Nebius: The microdrama demo (the visitor becomes the creator in minutes) is the M&E demo pattern to learn from. Visitors take home a personalized asset.

### Entry: 9 | AWS | GDC 2026 (Amazon for Games)
- URL: https://aws.amazon.com/gametech/events/gdc2026/
- Date: March 9 to 13, 2026, City View at Metreon
- Audience / funnel stage: consideration (game studios)
- Structure: 1. Unified Amazon presence off the show floor 2. "Agentic Arcade" 3. Developer Summit (seven sessions) 4. Session list with studios (EA SPORTS, Tencent)
- Verbatim excerpts:
  > Build, Run, and Grow Breakthrough Gaming Experiences
  > Experience our Agentic Arcade where you can build custom games leveraging AI agents
  > Real-Time Speech AI for Games with Tencent: Squad Comms, AI Teammates, and E-sports Commentary
- Proof devices: named studios
- CTA(s): Request meeting
- Voice notes: builder-oriented.
- Borrow / avoid for Nebius: AWS holds GDC off-floor in its own venue. A satellite venue is also the realistic option for Nebius.

### Entry: 9 | Google Cloud | NAB 2026 thought-leadership article
- URL: https://cloud.google.com/transform/media-at-the-speed-of-ideas-the-rise-of-the-agentic-production-environment-nab
- Date: April 16, 2026
- Audience / funnel stage: awareness (M&E executives)
- Structure: 1. Title + subhead 2. "From generative to agentic" 3. Four core areas, each with named customer bullets 4. "The foundation" (models, TPUs and G4, TPN security) 5. Booth invite
- Verbatim excerpts:
  > The media industry runs on stories -- from the creators who dream them to the audiences they inspire. But the biggest barrier to innovation has rarely been lack of imagination. It's the manual work required to bring those ideas to life.
  > For the past year, the media industry asked, "What is possible with AI?" Now, as we head into NAB Show 2026, the conversation has shifted from experimental pilots to production-scale execution.
  > Cadent saw a 35% increase in campaign Return on Ad Spend (ROAS) across their campaigns and saved 3,000 employee hours on internal manual tasks.
  > compliance with Trusted Partner Network (TPN) guidelines
- Proof devices: named customers with metrics (Cadent, Gray/Quickplay, MLB, CANAL+, Avid partnership), TPN compliance
- CTA(s): Visit the booth, Contact Sales
- Voice notes: executive essay, with every section anchored by a customer.
- Borrow / avoid for Nebius: TPN compliance is a named M&E trust signal. Check whether Nebius can claim it. "Pilots to production" is now a cliché used by AWS, Google and CoreWeave alike, so avoid it.

### Entry: 9 | Google Cloud | IBC 2026 programme page
- URL: https://show.ibc.org/google-cloud-programme
- Date: Sept 11 to 12, 2026
- Audience / funnel stage: awareness
- Structure: session list in the Showcase Theatre (Ad Manager, generative AI agents, personalization, production)
- Verbatim excerpts:
  > How M&E is Leveraging Generative AI and AI Agents
  > The industry is evolving at breakneck speed, and the key to keeping pace isn't just faster tools -- it's empowering the creatives and business user alike.
  > In an era of relentless demand for fresh content, the bottleneck is rarely the size of the idea -- it is the time it takes to bring it to life.
- Proof devices: sponsored programme blocks on the organizer's own site
- CTA(s): attend sessions
- Voice notes: repeats the NAB article's "the bottleneck isn't imagination" motif.
- Borrow / avoid for Nebius: Buying a sponsored session block on the show's own site gets you organizer-domain credibility.

### Entry: 9 | Google Cloud | GDC 2026 article ("Living Games")
- URL: https://cloud.google.com/transform/a-new-era-of-gaming-how-the-next-generation-of-play-is-being-redefined-by-ai-agents
- Date: March 11, 2026
- Audience / funnel stage: awareness (studio leadership)
- Verbatim excerpts:
  > The games industry is currently navigating its most transformative shift since the move from 2D to 3D graphics -- and it's being driven by AI agents.
  > With Google's industry-first, two-pronged indemnification, gaming developers are covered in both their training data and generated outputs.
  > "AI is not a replacement for human creativity -- we don't use it to write our games from the ground up." (Susan Cummings, CEO, 10Six Games)
- Proof devices: IP indemnification, named indie studios, a customer quote that reassures creatives
- CTA(s): Free trial ($300 credits)
- Voice notes: big-shift framing plus creative-safe reassurance.
- Borrow / avoid for Nebius: The IP-indemnity and "not a replacement for creativity" reassurance is table stakes for game-studio audiences. We need our own answer on content and IP handling.

### Entry: 9 | Microsoft (Azure) | IBC 2026 thought-leadership post
- URL: https://www.microsoft.com/en-us/microsoft-cloud/blog/media-and-entertainment/2026/09/08/how-ai-is-transforming-media-and-entertainment-through-orchestrated-intelligence/
- Date: September 8, 2026 (CVP Silvia Candiani)
- Audience / funnel stage: awareness (M&E executives)
- Structure: 1. The executive's question 2. Proprietary research stat (Work Trend Index) 3. Named concept ("orchestrating media intelligence") 4. Three frontier use cases with customers 5. "Open foundation" (connect, don't replace) 6. IBC call to action: "Start with one priority workflow"
- Verbatim excerpts:
  > Media and entertainment may have more to gain from AI than almost any industry, yet it is moving more slowly.
  > Only an estimated 10% of its workforce qualifies as Frontier Professionals, compared with 16% across industries and 28% in technology
  > Organizations can connect context and learning without replacing every specialized system already powering their operations.
  > Kantar reduced ad scoring from as long as an hour to a few minutes
  > I encourage leaders to come with one high-value workflow in mind
- Proof devices: first-party research, named customers (Galleri5, Kantar, Sanoma, Premier League), a customer quote
- CTA(s): come to the booth with one workflow
- Voice notes: consultative. "Without replacing" is additive language.
- Borrow / avoid for Nebius: Borrow the "come with one workflow" CTA for NAB and IBC meeting booking. Microsoft also frames itself as additive ("without replacing every specialized system"), so additive is not unique to us. Our proof has to be sharper.

---

## 17. Partner and co-marketing

### Entry: 17 | fal x AWS | IBC 2026 happy hour
- URL: https://fal.ai/events/fal-x-aws-ibc-happy-hour-wbjjhkl2
- Date: September 12, 2026, The Traveller near the RAI, Amsterdam
- Audience / funnel stage: awareness and relationship (M&E leaders)
- Structure: 1. Co-brand title 2. Who is invited 3. The topic 4. Scarcity + badge
- Verbatim excerpts:
  > Join fal and AWS for drinks, bites and conversation during IBC 2026!
  > We're bringing together leaders across media, entertainment, technology and AI for a relaxed evening at The Traveller, steps from the RAI.
  > Connect with fellow builders, creators and industry leaders exploring how generative AI is transforming creative workflows and what gets made next.
  > Space is limited and advance registration is required. Please bring your IBC badge for check-in.
- Proof devices: hyperscaler co-brand
- CTA(s): register
- Voice notes: social and light.
- Borrow / avoid for Nebius: The inference platform borrows the hyperscaler's IBC audience. Nebius can do the same the other way round: co-host with a generative-media model lab or a post house.

### Entry: 17 | AWS (with NVIDIA) | NVIDIA's IBC 2026 and NAB 2026 event pages
- URL: https://www.nvidia.com/en-us/events/ibc/ ; https://www.nvidia.com/en-us/events/nab/
- Date: IBC Sept 2026; NAB April 2026
- Audience / funnel stage: awareness
- Structure: NVIDIA event hub listing partner stands, sessions and startups. The only cloud co-headliner is AWS.
- Verbatim excerpts:
  > Join NVIDIA, AWS, and our ecosystem of startups shaping the future of media and entertainment in the Future Tech Ignite Zone at IBC 2026.
  > Discover how the next generation of startups are using NVIDIA and AWS technologies to build the future of the industry.
  > Opening Night at IBC With NVIDIA and AWS
  > NAB: "Join NVIDIA and AWS, along with our partners, for a forward-looking discussion on how AI is reshaping the sports landscape."
- Proof devices: NVIDIA co-brand and the Inception startup ecosystem
- CTA(s): visit, attend
- Voice notes: ecosystem language.
- Borrow / avoid for Nebius: No neocloud (CoreWeave, Lambda, Crusoe, Nscale, or Nebius) appears on NVIDIA's M&E show pages. The NVIDIA M&E co-marketing slot is effectively AWS's. It is an open lane for Nebius to pitch to NVIDIA's M&E team.

### Entry: 17 | Oracle (OCI) x Netskrt | Media over QUIC demo at IBC 2026 (partner-authored blog)
- URL: https://www.netskrt.io/blog/netskrt-oracle-demo-media-over-quic-at-ibc-2026
- Date: September 10, 2026
- Audience / funnel stage: consideration (streaming and CDN engineers)
- Structure: 1. Live-sports latency problem 2. Why MOQ 3. Partner's role 4. Oracle Video Edge role 5. "Coordinate" emphasis 6. Honest caveat on maturity
- Verbatim excerpts:
  > Live sports has become streaming's clearest reminder that latency is not a technical footnote.
  > Oracle Video Edge, or OVE, is designed to coordinate relay infrastructure across cloud providers, CDNs, and ISP networks so that independently operated environments can participate in a common delivery architecture.
  > The important word here is "coordinate."
  > MOQ is still an emerging standard, and important work remains around specifications, interoperability, deployment models, and broad commercial adoption.
- Proof devices: live demo at the show, partner voice rather than Oracle's own
- CTA(s): read more
- Voice notes: analogy-driven ("moving inventory from one central warehouse into regional distribution points") and candid about limits.
- Borrow / avoid for Nebius: Let the partner write the post. It reads as independent validation. The candid caveat builds trust.

### Entry: 17 | Lambda (with NVIDIA) | NVIDIA AI Infra Summit blog feature (DSX MaxLPS)
- URL: https://blogs.nvidia.com/blog/ai-infra-summit-vera-rubin-dsx-energy-efficiencies-tokens-per-watt-ai-factories/
- Date: Sept 15, 2026
- Audience / funnel stage: awareness (infra buyers, analysts)
- Verbatim excerpts:
  > AI cloud provider Lambda released results at the AI Infra Summit, providing the first validation of NVIDIA DSX MaxLPS on NVIDIA Blackwell servers.
  > Lambda ran 19 nodes within the same power budget typically allocated to 16 full-power nodes, increasing cluster-wide token throughput by 24% -- from about 4 million to 5 million tokens per second -- while improving performance per watt by 23%.
- Proof devices: "first validation" of a new NVIDIA technology, published on NVIDIA's own blog
- CTA(s): learn more about Lambda's results
- Voice notes: NVIDIA house style, with specific numbers.
- Borrow / avoid for Nebius: The "first to validate [new NVIDIA feature]" slot earns a paragraph on NVIDIA's blog. Keep a pipeline of these. Together AI and Lambda also both posted as launch partners for NVIDIA's Open Agent Safety Platform the same day (see Social).

---

## 18. Third-party validation used in touches

### Entry: 18 | CoreWeave | ClusterMAX 3.0 "Three-time Platinum" blog + site-wide banner
- URL: https://www.coreweave.com/blog/coreweave-becomes-the-only-provider-to-earn-three-consecutive-platinum-clustermax-tm-ratings
- Date: about 2026-09-23 (press coverage "5 days ago" on 2026-09-28)
- Audience / funnel stage: consideration to decision
- Structure: 1. Banner line 2. The claim (only provider, three times) 3. Pull-quote from Dylan Patel 4. "What Platinum means for customers" (five benefits) 5. "ClusterMAX 3.0 raised the bar" (test methodology) 6. Four capability deep-dives tied to what SemiAnalysis tested 7. Webinar CTA
- Verbatim excerpts:
  > Three-time Platinum. Still the only one. CoreWeave earns SemiAnalysis' highest ClusterMAX™ rating for the third consecutive time.
  > Only two providers earned Platinum and CoreWeave is the only cloud provider to achieve Platinum in all three major ClusterMAX evaluations
  > In high-performance AI computing, achieving a top benchmark score once proves you built a great cluster. Holding that title across three consecutive evaluation cycles ... proves you built an unmatched operating system.
  > "CoreWeave remains the operational benchmark for the industry." (Dylan Patel, SemiAnalysis)
  > SemiAnalysis reviewed 77 providers within a market landscape spanning 323 providers, incorporated feedback from more than 200 end users, and updated its criteria across 10 categories.
  > CoreWeave provisions roughly 10,000 GPUs per week
- Proof devices: analyst rating, analyst quote, explained methodology (burn-in, failure injection), an operational scale number
- CTA(s): Watch now (webinar)
- Voice notes: turns the rating into customer benefits, then explains the test so the reader trusts it.
- Borrow / avoid for Nebius: Nebius is the other Platinum. Borrow the structure: explain what the test measures, then map each test to a customer benefit. Do not copy "only", and do not frame Platinum as a win over CoreWeave. Frame it as what the rating means for an M&E workload.

### Entry: 18 | Crusoe | NVIDIA Exemplar Cloud validation on Blackwell Ultra (blog, promoted on X)
- URL: https://www.crusoe.ai/resources/blog/crusoe-earns-nvidia-exemplar-cloud-validation-on-blackwell-ultra
- Date: September 21, 2026
- Audience / funnel stage: consideration
- Structure: 1. Claim + scope (8 models, 13 precision configs, 512 GPUs, geothermal) 2. What Exemplar is 3. Model list 4. "Not a single benchmark on a favorable workload" 5. Blackwell Ultra specs 6. Energy story 7. What this means for AI teams
- Verbatim excerpts:
  > Crusoe Cloud has earned NVIDIA Exemplar Cloud validation for large-scale AI training on NVIDIA HGX B300, running 8 frontier models across 13 precision configurations on 512 NVIDIA Blackwell Ultra GPUs, powered entirely by geothermal energy in Iceland.
  > The NVIDIA Exemplar Cloud initiative sets a transparent benchmarking standard for cloud providers.
  > This breadth matters, showing it is not a single benchmark on a favorable workload.
  > it is an objective, NVIDIA-validated signal that training jobs will run efficiently and predictably on Crusoe, with no guesswork required.
- Proof devices: NVIDIA validation program, breadth across models and precisions, energy source
- CTA(s): Get started now
- Voice notes: pre-empts the "cherry-picked benchmark" objection.
- Borrow / avoid for Nebius: Borrow "not a single benchmark on a favorable workload" as a way to show breadth. Validation programs (Exemplar, MLPerf, ClusterMAX) are now stacked, and each gets its own ad, blog and X post.

---

## Cross-company patterns in this group

**Headline formulas that repeat**
- Fragment triplet with numbers: "512 GPUs. 5.75 million tokens per second. Standard Ethernet." (Crusoe); "Guided deployment, standardized cluster bring-up. Less overhead, more throughput." (CoreWeave); "1M context window. Three thinking effort levels." (Together).
- Customer metric first: "[Customer] cut [cost] [X]%." (Together); "[Customer] doubled iteration speed with [us]" (Lambda).
- Reframe then offer: "[Old way] made sense at one time. Now it's become a major liability." (CoreWeave SUNK).
- "Not X, it's Y" contrast: "It's not a generic capacity. It's infrastructure, built with intent." (Lambda); "Sovereignty ... is not a compliance checkbox. It's an architecture decision." (Oracle).
- Model availability: "[Model] is live on [Platform], day 0." (Baseten, Replicate, fal, Together).
- Mirrored sentences: "Your AI workload is not one-size-fits-all. Your infrastructure should not be either." (Nscale).

**Proof hierarchy seen in touches (strongest to weakest)**
1. Named customer + metric + mechanism (Together/Hedra, Lambda/Kodiak, Crusoe/Fireworks, Baseten/pyannote)
2. Third-party benchmark or rating, with the method explained (Crusoe MLPerf, CoreWeave ClusterMAX, Crusoe Exemplar)
3. NVIDIA association (sponsor tier: Elite, Diamond, Platinum; launch partner; "first to validate")
4. Scale numbers (GPUs a week, cluster sizes, GW targets)
5. Borrowed vendor specs (NVIDIA's "up to 9x" in CoreWeave search ads), which is the weakest and most generic

**Structural templates worth reusing**
- The sponsored-InMail nurture: salutation, diagnostic question, 30-minute on-demand offer, closing question, two buttons (CoreWeave).
- The benchmark post: headline number, "the findings underneath are more useful", three findings each with a buyer consequence, open-source proof (Crusoe).
- The event hub that becomes a recap page (Together), plus a boss-justification letter (CoreWeave), plus a free exhibition pass code (CoreWeave SIGGRAPH).
- The partner-co-hosted side-event stack at GTC: dinner, happy hour, booth stunt (Baseten, Together).
- The M&E show demo where the visitor makes something and takes it home (AWS microdrama at IBC, AWS Cloud Court at NAB).

**M&E-specific observations**
- The hyperscalers own M&E trade-show presence and NVIDIA's M&E co-marketing. Neoclouds are nearly absent from NAB and IBC except CoreWeave (Conductor, via trade press) and fal (a side event co-hosted with AWS).
- M&E buyers get customer-named, workflow-placed copy ("on the lot, in the edit suite"), not GPU specs. Trust signals are TPN compliance, IP indemnity, "US-hosted", and "AI is not a replacement for human creativity".
- Voice and audio AI (diarization, TTS, dubbing) is where inference platforms are running M&E-adjacent paid content (Baseten pyannote, fal ElevenLabs v4, Together Decagon voice).

**Conflicts with Nebius house style (clear, simple, powerful, evidence-led, no invented metrics, no em-dashes, additive not rip-and-replace)**
- Displacement headlines: "Kodiak chose Lambda over hyperscalers" and "Kodiak tried the hyperscalers" conflict with our additive stance. Microsoft ("without replacing every specialized system") and CoreWeave Conductor ("across CoreWeave, across AWS, or across GCP") are the additive models to follow.
- Unsourced superlatives and stats in ads ("The fastest output. The best token economics", Nscale's "Up to 40% of GPU capacity goes unused", Baseten's "Opus 5-level ... 30% of the cost"). Our rule: every number maps to an E-register source.
- Em-dashes are everywhere in competitor copy (CoreWeave InMail, Google IBC, AWS NAB, Oracle, the Baseten search ad). Our fragment-triplet style can deliver the same punch without them.
- Clichés to avoid because everyone uses them: "from experimentation to production" or "pilots to production" (AWS, Google, CoreWeave, Crusoe), "at scale", "purpose-built".
- Exclusivity claims ("Still the only one") are unavailable to us on ClusterMAX and would invite a response. Use "Platinum-rated" plus what the test measured.

## Gaps and notes
- Meta Ad Library: keyword and exact-phrase searches ("fal.ai", "CoreWeave") returned only unrelated consumer and F1-merchandise ads. No B2B creative from these companies was visible on Meta.
- LinkedIn: no fal or Replicate advertiser was found. Lambda's full list was not paged beyond the Kodiak set because of LinkedIn rate limiting (HTTP 429).
- Google Ads Transparency: only the newest four creatives per domain were read (as images). Run dates were not captured.
- Email and newsletters: no public archive or received email was found (see the 16 gap note).
- Podcasts and YouTube series: no owned podcast from these companies surfaced. Touches are guest spots (Lambda CTO on Founders in Arms, Crusoe CEO with The Atlantic) and trade-press booth interviews (CoreWeave on postPerspective). AWS runs live podcast streams from the NAB booth (page mention, not fetched).
- Not found for OCI or Azure: GDC, SIGGRAPH or NAB neocloud-style side events. OCI's IBC presence surfaced only through the Netskrt partner blog and IBC speaker listings.
