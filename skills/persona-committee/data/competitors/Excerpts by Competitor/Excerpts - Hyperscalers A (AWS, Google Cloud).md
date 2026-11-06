---
title: Excerpts - Hyperscalers A (AWS, Google Cloud)
created: 2026-09-28
tier: Hyperscaler
companies: [AWS, Google Cloud]
---

# Excerpts - Hyperscalers A (AWS, Google Cloud)

Note: [em-dash normalized]. Where a verbatim source contained an em-dash, it is rendered here as " -- ". Typographic (curly) quotes and apostrophes, and one en-dash ("Reactor-AWS"), are rendered as plain ASCII. Everything else inside quote blocks is copied character for character from the fetched page. Raw captures live in `scratchpad/raw/hyperscaler-a/` (session scratchpad). Fetch method: Firecrawl for the first 8 AWS pages, then direct HTML fetch with a local text converter once Firecrawl hit a shared rate limit. Animated counters on some AWS pages rendered as "0%" in the capture, so those numbers are only quoted where they also appear as plain text.

## Group summary

- **Both hyperscalers sell a full stack, and each claims its own silicon as the edge.** AWS pitches Trainium as "the best economics" and tells a "transistor to token" co-design story. Google pitches TPUs and AI Hypercomputer as "the agent-native infrastructure powering Google". Both still headline NVIDIA (P6e-GB300 UltraServers; A4X Max and A5X Vera Rubin), framed as "one size doesn't fit all" (Google) or "the highest GPU performance in Amazon EC2" (AWS).
- **"Agentic" is the 2026 organizing word for everything.** Industry pages, NAB/GDC/re:Invent content, analyst-badge posts and infra launches are all framed as moving from "experimentation" or "pilot" to "production". Google says it outright at NAB 2026: "The era of AI experimentation is over -- production-grade execution is here." Google also renamed Vertex AI to "Gemini Enterprise Agent Platform" at Next '26.
- **In M&E, both lead with the value chain, not the compute.** AWS's M&E page runs on the tagline "Create without limits. Distribute without boundaries. Monetize without compromise." Google's runs on "Reimagine the media and entertainment value chain", split into production, content value, personalization and productivity. GPU/TPU infrastructure is a supporting line, not the lead. The broadcaster, streamer and sports story (FOX, NBCU, WBD, MLB, F1, Paramount) dominates. Generative-media model builders appear mostly in AI-infra assets, not on the M&E industry pages.
- **Gen-media model builders are their best infra proof, and they name them.** AWS: Luma AI ("trains on 1,000 times more data than the largest LLMs"), TwelveLabs, Splash Music (54% lower training cost), Decart ("4x higher frame throughput and 2x better cost efficiency compared to top GPUs"), Stability AI, and Reactor (real-time world models). Google: Lightricks LTXV/LTX-2 (time-to-market up 50%, 40% more training steps per day), ElevenLabs on G4, and Freepik and LTX Studio on Veo. Google plays both sides: it hosts Lightricks as an infra customer and quotes LTX Studio as a Veo channel partner.
- **Proof hierarchy: named customer + number + named person, then analyst badge, then spec table.** Case studies open with a benefit band of three big numbers (Splash: 54% / 50% / 30,000+). Analyst badges are heavy and repeated: Gartner MQ Strategic Cloud Platform Services (AWS "16 years running", "highest on Ability to Execute"; Google "furthest for completeness of vision"), Gartner MQ AI Infrastructure and AI Application Development Platforms, Forrester Wave AI Infrastructure, IDC MarketScape for M&E (AWS), and IDC "353% improvement in ROI" (Google).
- **Voice.** AWS is feature-dense and benefit-titled, second person, and superlative ("broadest and deepest"). It leans on "up to" percentages. Google is more narrative and editorial (Hollywood-producer bylines, "Living Games", "Agents go to Hollywood"). It uses gaming metaphors ("refill their creative stamina bars", "Co-op mode") and more third-party-validated superlatives.
- **CTAs are sales-first for infra and industry pages.** AWS uses "Contact us", "Reserve ... for future use" and "please contact your AWS sales representative" for GB300. Google uses "Talk to an expert" and "Speak to an expert". Self-serve CTAs ("Get started with Trainium using AWS Neuron", "$300 in free credits") sit on product and developer pages. Events always have "Request meeting" / "Schedule a meeting".
- **Events are content engines.** NAB, IBC, GDC, re:Invent and Next each get an event page, a pre-show "what to see" blog with a day-by-day session list, a demo-showcase microsite (AWS IBC 2025: one page per demo with an architecture diagram), and a partner-ecosystem roundup (Google NAB 2026). Recap blogs follow.
- **Both explicitly endorse multicloud, which validates Nebius's additive stance.** AWS's 2026 Gartner post: "Meeting customers where they are, even when that means operating across multiple providers, is not a concession." Google's M&E FAQ: "ensuring you can leverage the best of all clouds without being locked in." Google still runs AWS-to-Google migration guides and a PONOS "migration from AWS" game story, and Splash's AWS case study brags about moving "2 PB of data from another cloud provider".

## AWS

### Positioning in one line (their own words, verbatim tagline + URL)
> AWS for Media & Entertainment: "Create without limits. Distribute without boundaries. Monetize without compromise." (https://aws.amazon.com/media/)

> AWS Trainium: "Purpose-built AI chips to deliver high performance and the best economics for AI training and inference at scale" (https://aws.amazon.com/ai/machine-learning/trainium/)

### Entry: 3 | AWS for Media & Entertainment (industry hub)
- URL: https://aws.amazon.com/media/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness to consideration (M&E executives, broadcast/streaming tech leads)
- Structure: 1. H1 + three-clause tagline 2. Dual CTA (Contact us / Grow your audience with AI on AWS) 3. Hero video "Create content. Connect workflows. Captivate audiences." 4. Benefits paragraph + three benefit cards 5. IDC MarketScape badge block with download 6. "Purpose-built services for M&E" carousel (18 services, Bedrock and AgentCore first) 7. Customer stories tabs (WBD, NBCU, FOX Sports, F1, Prime Video), one metric each 8. Partner carousel (17) with partner quotes 9. AWS Marketplace listings 10. Resources (Contact, Blog, more)
- Verbatim excerpts:
  > AWS for Media & Entertainment
  > Create without limits. Distribute without boundaries. Monetize without compromise.
  > AWS is the trusted cloud foundation for media and entertainment, empowering companies to create without limits, transform archives into revenue engines, deliver the highest quality video across every screen, and turn first-party data and AI into advertising revenue
  > Scale production globally with AI-powered workflows that reduce multi-month cycles to days.
  > IDC names Amazon Web Services (AWS) as a Leader in the 2025 MarketScape for Worldwide Media Production, Distribution, and Monetization Integrated Cloud Solutions. Download the report today.
  > NBCUniversal: Built One Platform on AWS. Estimated savings of $35M+ over 10 years with holistic forecasting across linear and digital.
  > Formula 1: Transformed fan engagement through Track Pulse for 820M+ global fans; ingested 4PB of archived footage with Media2Cloud.
  > FOX Sports: Uses AWS Elemental Inference to detect key moments from live sports broadcasts, extract video clips, and reformat for 9:16 vertical social platforms
  > CTA: "Contact us" / "Grow your audience with AI on AWS"
- Proof devices: IDC MarketScape Leader badge, five marquee logos each with one number, partner quotes (Accedo), service catalog
- CTA(s): Contact us; Grow your audience with AI on AWS; See all M&E partners
- Voice notes: Short parallel clauses (tricolon tagline). Benefit headlines in title case. The value chain is create / engage / monetize. No compute or GPU language anywhere on the page; AI appears as Bedrock and AgentCore.
- Borrow / avoid for Nebius: Borrow the "one customer, one number" story tabs and the value-chain framing of the tagline. Avoid the service-catalog carousel. Nebius should lead with the workload (training and serving media models), because it cannot win a catalog comparison.

### Entry: 3 | AWS for Games (industry hub)
- URL: https://aws.amazon.com/gametech/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness to consideration (studio CTOs, live-ops, backend)
- Structure: 1. H1 + subhead 2. Contact us / Get started here 3. Big intro paragraph with scale proof (16 years, Fortnite/Roblox/LoL, 300 partners, 750M gamers) 4. Three benefit cards 5. Latest news (GameLift 100M CCU, Miro + Bedrock) 6. Four-pillar solution taxonomy Build / Build / Run / Grow + Regulated Gaming 7. Customer carousel (Zynga, Epic, EA) + four customer cards (Scopely, Sony IE, Gearbox, WB Games) 8. Partner tier (Unreal, Unity, Perforce, Amplitude) 9. Training 10. Contact / Blog
- Verbatim excerpts:
  > Built for breakthrough gaming experiences
  > Leaders across the games industry rely on AWS' more than 16 years of games expertise to launch and run some of the world's biggest games including Fortnite, Roblox, and League of Legends.
  > 750 million gamers each month, around the world, play games built on AWS.
  > Launch day matters and a failure on day one can be catastrophic for a new game.
  > Epic Games went all in on AWS to deliver the storage, analytics, and scaling capabilities critical to its business, which had exploded with the release of Fortnite -- an online game that's seen over 15.3 million concurrent players during live events and over 110 million active players
  > Solution areas: "Cloud Game Development", "Game Content Creation", "Game Backend Infrastructure", "Player Acquisition, Engagement, & Monetization", "Regulated Gaming Technology"
- Proof devices: tenure (16 years), marquee titles, aggregate audience number (750M), concurrent-player numbers, partner ecosystem count (300+)
- CTA(s): Contact us; Get started here; Get started with training
- Voice notes: Confident, scale-first, fear-of-failure hook ("catastrophic"). Solution taxonomy follows the game lifecycle (build, run, grow).
- Borrow / avoid for Nebius: Borrow the lifecycle taxonomy for a Nebius gaming page (build assets / train models / serve in-game inference). Avoid the aggregate-audience brag, since Nebius has no equivalent and must not invent one.

### Entry: 2 | Amazon EC2 P6e UltraServers and P6 instances
- URL: https://aws.amazon.com/ec2/instance-types/p6/
- Date: observed 2026-09-28 (P6e-GB300 GA announced Dec 2, 2025)
- Audience / funnel stage: consideration to decision (ML infra leads)
- Structure: 1. H1 + one-line claim 2. Reserve / Get started CTAs 3. "Why" paragraphs with gen-over-gen multipliers 4. Launch video 5. Benefits (performance, Nitro security) 6. Features (GPU, networking, storage) 7. Instance and UltraServer spec tables 8. "Getting started" paths (SageMaker HyperPod, DLAMI, EKS/ECS, DGX Cloud, PCS) 9. Three-step onboarding
- Verbatim excerpts:
  > The highest GPU performance for AI training and inference
  > P6e-GB200 features over 20x the compute and over 11x the memory under NVIDIA NVLinkTM compared to P5en instances.
  > With close to 20TB of GPU memory per UltraServer, P6e-GB300 is ideal for AI models and use-cases at the trillion- parameter scale.
  > deploy them in generative and agentic AI applications such as content generation, enterprise copilots, and deep research agents.
  > CTA: "Reserve P6e UltraServers or P6 instances for future use" / "Get started with P6e UltraServers or P6 instances"
  > GB300 What's New post: "To get started with P6e-GB300 UltraServers, please contact your AWS sales representative." (https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-p6e-gb300-ultraservers-nvidia-gb300-nvl72-generally-available)
- Proof devices: gen-over-gen multipliers vs its own prior instance (P5en), spec tables, NVIDIA DGX Cloud availability
- CTA(s): Reserve for future use; Get started; contact sales for GB300
- Voice notes: Spec-heavy, every multiplier caveated ("FP4, without sparsity"). Superlative is scoped to "in Amazon EC2". No customer quotes on the page.
- Borrow / avoid for Nebius: Borrow the careful caveating of compute claims (precision, sparsity). Avoid multipliers against your own old SKUs. They signal generational progress, not a reason to choose a provider.

### Entry: 2 | Amazon EC2 P5 instances
- URL: https://aws.amazon.com/ec2/instance-types/p5/
- Date: observed 2026-09-28 (content largely from the 2023 launch)
- Audience / funnel stage: consideration
- Structure: 1. H1 + subhead 2. Get started / Reserve 3. "Why" paragraph with 4x and 40% claims 4. Four benefit cards 5. Features 6. Customer testimonials (Anthropic, AON, Cohere, Hugging Face) 7. Spec table 8. Getting started paths
- Verbatim excerpts:
  > They help you accelerate your time to solution by up to 4x compared to previous-generation GPU-based EC2 instances, and reduce cost to train ML models by up to 40%.
  > You can use P5, P5e, and P5en instances for training and deploying complex large language models (LLMs) and diffusion models powering generative AI applications. These applications include question answering, code generation, video and image generation, and speech recognition.
  > P5, P5e, and P5en instances in EC2 UltraClusters can deliver up to 20 exaflops of aggregate compute capability -- performance equivalent to a supercomputer.
  > Customer: "We expect them to deliver substantial price-performance benefits over P4d instances, and they'll be available at the massive scale required for building next-generation LLMs and related products." Tom Brown, Cofounder, Anthropic
- Proof devices: named-founder testimonials (still launch-era), "up to" percentages, aggregate exaflops
- CTA(s): Get started with P5 Instances; Reserve for future use
- Voice notes: Stale testimonials are left in place, and the section header still says "P4 instances". "Video and image generation" is named as a use case in the first paragraph.
- Borrow / avoid for Nebius: Avoid leaving launch-era quotes on live product pages. Refresh the proof. Borrow naming diffusion and video generation as a first-paragraph workload.

### Entry: 2 | AWS Trainium
- URL: https://aws.amazon.com/ai/machine-learning/trainium/
- Date: observed 2026-09-28 (Trainium3 era)
- Audience / funnel stage: consideration (cost-sensitive model builders)
- Structure: 1. H1 + economics promise 2. Get started with Neuron 3. "Why Trainium?" manifesto paragraph 4. Five benefits (economics, co-design, scale, resilience, developer fit) 5. Features (NeuronCore, HBM, collectives, EFA, UltraServers) 6. Neuron SDK by persona (ML engineers / researchers / performance engineers / MLOps) 7. Customer logo line + case cards (SplashMusic, Poolside, NetoAI, Claude Haiku) 8. Resources
- Verbatim excerpts:
  > AWS Trainium is a purpose-built AI chip designed for one goal: the best economics for high performance AI training and inference at scale.
  > The system that delivers the best training and token economics wins.
  > Every dollar saved in training is reinvested in the next iteration. Every token served at lower cost means more users, more interactions, more value per dollar.
  > A straight line from transistor to token.
  > At scale, failures are constants, not exceptions.
  > PyTorch, vLLM, HuggingFace, Ray -- they work without modification. Your existing code runs as-is. No porting, no friction.
  > Customers such as Anthropic, Databricks, Decart, Open AI, Ricoh, SplashMusic, Uber, and others, are realizing performance and cost benefits of Trainium instances and UltraServers.
  > Learn how SplashMusic reduced training time and costs by 50% using AWS Trainium
- Proof devices: logo line, case cards with single numbers, persona-based SDK section
- CTA(s): Get started with Trainium using AWS Neuron; Start customizing your models
- Voice notes: The most "written" AWS page. Short declaratives, aphorisms ("failures are constants, not exceptions"), economic framing (cost per token), persona segmentation.
- Borrow / avoid for Nebius: Borrow the persona-by-persona "how it works for you" section and the economics framing, which overlaps the Nebius serving-economics thesis. Avoid "no porting, no friction" claims without proof. Nebius's advantage is that NVIDIA code runs unchanged, so say that plainly.

### Entry: 2 | Amazon SageMaker HyperPod
- URL: https://aws.amazon.com/sagemaker/ai/hyperpod/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration to decision (training platform owners)
- Structure: 1. Problem-first H1 2. Subhead naming domain workloads (World Models etc.) 3. Logo bar "Trusted by..." 4. "Model development shouldn't be this hard" five pain cards 5. Cost stats band + Articul8 quote 6. Goodput stats band + Perplexity 7. Train-to-serve section 8. Inference stats 9. "Proven at Scale" customer carousel (Luma AI, TwelveLabs, Noetik) + four short quotes 10. Ray on HyperPod 11. FAQ
- Verbatim excerpts:
  > Ship models, we'll keep the training and inference GPUs working
  > Maximize every GPU hour building domain and specialized intelligence, from BioFMs and Physical AI to World Models and Sovereign AI.
  > 60-80% typical goodput on self-managed clusters. Every hardware failure = days of lost compute
  > Train for weeks. Maximize every hour. Never lose a run.
  > "3x accelerated model iteration cycles, 90% reduction in training pipeline failures, and zero manual intervention in workload distribution. The infrastructure has proved exceptionally resilient." Writer
  > "With SageMaker HyperPod's managed infrastructure and optimization libraries, we can reduce training time and costs by over 50%." Stability AI
  > FAQ: "This enables over 95% training goodput on clusters with thousands of accelerators."
  > FAQ: "HyperPod is the only managed training service that offers both Slurm and Kubernetes on the same cluster"
  > Luma AI built frontier visual models on Amazon SageMaker HyperPod
- Proof devices: pain-point statistic (60-80% goodput) followed by the product number, named customer quotes, gen-media logos (Luma, TwelveLabs, Stability AI)
- CTA(s): Get started with HyperPod; Learn in a workshop
- Voice notes: Conversational H1 ("we'll keep..."), pain-then-promise, "Every X. Every Y." cadence. Stats are displayed as animated counters (not captured by scraping).
- Borrow / avoid for Nebius: Borrow the "pain card with a stat, then our number" structure and the goodput framing. Nebius has its own reliability story, and ClusterMAX Platinum supports it. Avoid unsourced industry stats like "60-80% typical goodput" unless Nebius can cite a source.

### Entry: 2 | Amazon Bedrock
- URL: https://aws.amazon.com/bedrock/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration (app builders)
- Structure: 1. H1 + "production scale" subhead 2. Adoption number 3. Interactive demo + video 4. Capabilities tabs (model choice, agents, customization, safety, cost) 5. AgentCore block 6. More
- Verbatim excerpts:
  > The platform for building generative AI applications and agents at production scale
  > Amazon Bedrock powers generative AI for more than 100,000 organizations worldwide
  > Bedrock never stores or uses your data to train models
  > distilled models run up to 500% faster and cost up to 75% less, with minimal impact on accuracy.
  > CTA: "Get started with Amazon Bedrock" / "Explore interactive demo"
- Proof devices: adoption count, "up to" optimization percentages, data-privacy pledge
- CTA(s): Get started; Explore interactive demo
- Voice notes: Enterprise-reassurance tone (security, guardrails, never train on your data).
- Borrow / avoid for Nebius: Borrow an explicit data pledge in one sentence (relevant to studios' IP fears). Avoid the "hundreds of FMs" breadth claim, which is not Nebius's game.

### Entry: 11 | Amazon EC2 Capacity Blocks for ML pricing
- URL: https://aws.amazon.com/ec2/capacityblocks/pricing/
- Date: observed 2026-09-28 (page says next price update October 2026)
- Audience / funnel stage: decision (buyers of short-term reserved GPUs)
- Structure: 1. H1 2. "Why" one-liner 3. Pricing explanation (reservation fee + OS fee; supply-and-demand repricing) 4. Tables by UltraServer/instance with per-accelerator rate 5. Worked billing example
- Verbatim excerpts:
  > With Amazon EC2 Capacity Blocks for ML, you can reserve just the amount of accelerator capacity you need to run your machine learning workloads.
  > Reservation prices are updated regularly based on trends in supply and demand for EC2 Capacity Blocks.
  > u-p6e-gb200x72 ... $761.904 ($10.582 USD) ... 72 x B200
  > p6-b300.48xlarge ... US West (Oregon) ... $112.32 USD ($14.04 USD) ... 8 x B300
  > p5.48xlarge ... $41.528 USD ($5.191 USD) ... 8 x H100
- Proof devices: transparent per-accelerator-hour pricing, a worked example
- CTA(s): none prominent (pricing reference)
- Voice notes: Dry, precise. Shows the per-GPU rate in parentheses next to the instance rate.
- Borrow / avoid for Nebius: Borrow the "per accelerator" parenthetical so buyers can compare with GPU-cloud list prices. Note for sellers: AWS openly prices capacity by supply and demand, which is a talking point for Nebius price predictability, if true.

### Entry: 9 | AWS brings AI-powered scale to storytellers at NAB 2026 (pre-show blog)
- URL: https://aws.amazon.com/blogs/media/aws-brings-ai-powered-scale-to-storytellers-at-nab-2026
- Date: 2026-04-06
- Audience / funnel stage: awareness / event demand-gen
- Structure: 1. Scene-setting intro 2. Meeting + event-page CTAs 3. Booth highlights (agentic AI, Elemental Inference with a Gen-Z stat) 4. Activation (Cloud Court Challenge with MLSE) 5. Theater sessions list with named customers 6. Entertainment Loft 7. Women in Media walk 8. Day-by-day speaking sessions with exec names 9. Stay-up-to-date CTAs + further reading
- Verbatim excerpts:
  > AWS brings AI-powered scale to storytellers at NAB 2026
  > With agentic AI on AWS, customers can accelerate the creative process, understand and monetize video archives, distribute personalized content across multiple platforms, and more, all without manual coordination.
  > The new fully managed service applies AI in parallel with live video encoding, enabling broadcasters and streamers to automate 16:9 vertical video creation in 6-10 seconds.
  > Discover the innovations media companies are already making with the cloud through 20+ AWS Theater sessions featuring Prime Video, AMC, Sinclair, Fan Duel, the National Basketball Association (NBA), Graham Media, and a AI Studio Startup Spotlight
  > From the stadium to the newsroom, AWS provides the foundation to turn ideas into realities.
- Proof devices: named customers on stage, an owned product demo, third-party audience stat (Gen-Z mobile viewing), exec names and titles
- CTA(s): Schedule a meeting; 2026 NAB Show event page; Attendee Guide; Follow on LinkedIn
- Voice notes: Event-brochure prose, long sentences, many proper nouns. "Storytellers" framing.
- Borrow / avoid for Nebius: Borrow the "AI Studio Startup Spotlight" format. Nebius could host a gen-media model-builder spotlight at NAB/IBC. Avoid session-list sprawl. Lead with 2 or 3 things worth a meeting.

### Entry: 9 | AWS at NAB 2026 (event page)
- URL: https://aws.amazon.com/media/nab-2026
- Date: event April 19-22, 2026 (observed 2026-09-28)
- Audience / funnel stage: awareness to meeting booking
- Structure: 1. Dates/venue 2. Explore the demos 3. Tagline "Create. Connect. Captivate." 4. Four demo zones 5. Activation 6. Entertainment Loft 7. Theater + Builder Lab 8. Featured product (Elemental Inference) 9. Session cards
- Verbatim excerpts:
  > Create. Connect. Captivate.
  > Visit the AWS main booth in the West Hall and experience demos across four main areas: Content Creation, Media Lifecycle Management, Multi-Platform Distribution, and Revenue Generation.
  > Don't miss the Startup and Studio Spotlight on Wednesday where AI-production studios will share how they are using AI to optimize production and accelerate innovation.
- Proof devices: demo taxonomy mirrors the M&E value chain; customer-led sessions
- CTA(s): Explore the demos; Learn more (per session)
- Voice notes: Alliterative three-word tagline, imperative verbs.
- Borrow / avoid for Nebius: Borrow the booth-zone taxonomy that mirrors the value chain. For Nebius, the zones would be the model lifecycle: train, fine-tune, serve.

### Entry: 10 | Fox Corporation Names AWS its Preferred AI Cloud Provider
- URL: https://press.aboutamazon.com/aws/2026/7/fox-corporation-names-amazon-web-services-its-preferred-ai-cloud-provider
- Date: 2026-04-16 (NAB week)
- Audience / funnel stage: awareness / market signal
- Structure: 1. Dateline + "preferred AI Cloud provider" lead 2. What FOX is deploying (named services) 3. Customer exec quote 4. AWS GM quote 5. Milestone history since 2022 with numbers 6. Boilerplate
- Verbatim excerpts:
  > Fox Corporation ... today announced a strategic collaboration with Amazon Web Services (AWS), naming AWS as its preferred AI Cloud provider.
  > "Partnering with AWS as our preferred AI Cloud provider allows us to accelerate innovation across every part of our business," said Jeff Dow, EVP, Platform and Media Technology, Fox Corporation.
  > "By combining FOX's coveted content and reach with AWS's cloud and generative AI capabilities, we're enabling new ways to create, deliver and monetize content at scale." Samira Panah Bakhtiar, General Manager, Media & Entertainment, Games and Sports, AWS
  > FOX launched "Catch Up With Highlights" during the 2022 FIFA World Cup Qatar, using Amazon Media Replay Engine to autonomously publish 731 recap videos across 61 matches
- Proof devices: "preferred provider" designation, customer-issued release, historic metrics
- CTA(s): none (press)
- Voice notes: Customer-led release (FOX is the announcer). The timeline of prior wins turns one deal into a multi-year story.
- Borrow / avoid for Nebius: Borrow the "since 20XX" milestone paragraph to show relationship depth. Nebius should aim for "preferred GPU cloud for X workload" language that fits an additive, multi-cloud reality rather than "sole".

### Entry: 4 | Luma AI on AWS (Innovator page)
- URL: https://aws.amazon.com/solutions/case-studies/innovators/luma-ai
- Date: 2025
- Audience / funnel stage: consideration (gen-media model builders)
- Structure: 1. H1 2. Claim headline 3. One paragraph with the scale claim 4. Video 5. Bedrock partnership section with quote 6. Luma in Bedrock distribution section 7. About
- Verbatim excerpts:
  > Luma AI built frontier visual models on Amazon SageMaker HyperPod
  > Luma AI trains on 1,000 times more data than the largest LLMs, demanding an advanced, scalable solution.
  > Amazon SageMaker HyperPod delivers the reliability, performance, and efficiency needed to keep GPUs, networking, and storage working in perfect unison.
  > CJ noting that "it wouldn't be possible to build up a business like ours without a business like AWS."
  > Luma's high-quality visual AI models are now available on Amazon Bedrock, giving teams across design, prototyping, film production, and marketing direct access to advanced AI capabilities.
- Proof devices: a dramatic data-scale comparison (1,000x LLMs), named partnerships exec, a two-way relationship (infra customer plus Bedrock model supplier)
- CTA(s): Watch the video
- Voice notes: Short page; video carries the story. The "trains on 1,000x more data" line is the hook for video-model infra.
- Borrow / avoid for Nebius: Borrow the "video models are a harder infra problem than LLMs" framing, if Nebius can source it. It is a strong M&E-infra hook. Also note the two-way play: model builders become distribution partners (Bedrock). Nebius's equivalent is Token Factory.

### Entry: 4 | Seeing is understanding: TwelveLabs unlocks the full potential of video
- URL: https://aws.amazon.com/solutions/case-studies/twelvelabs-case-study
- Date: observed 2026-09-28 (references S3 Vectors, so 2025 or later)
- Audience / funnel stage: consideration
- Structure: 1. Title with a brand line 2. Overview of models 3. Video 4. About 5. Challenge / Opportunity / Solution / Outcome labeled sections 6. Architecture specifics (EKS, G6e, P5, S3, S3 Vectors) 7. CEO quotes 8. Services used
- Verbatim excerpts:
  > Video is the most complex form of unstructured data.
  > Amazon SageMaker HyperPod's built-in resiliency enabled the team to train models across thousands of GPUs without managing infrastructure failures manually.
  > For inference, TwelveLabs uses Amazon EC2 G6e Instances powered by NVIDIA L40S Tensor Core GPUs for cost-efficient, high-volume workloads, with the flexibility to deploy Amazon EC2 P5 instances powered by NVIDIA H100 Tensor Core GPUs for the most computationally intensive tasks on demand.
  > "Video understanding at scale isn't just about model performance -- it's about engineering the entire system," said Lee.
  > "Nearly 90% of the world's data is unstructured, a majority of it in video, yet most of it is unsearchable," said Lee.
- Proof devices: architecture detail by workload tier, CEO quotes, companion YouTube "From horse videos to HyperPod"
- CTA(s): services used links
- Voice notes: The Challenge / Opportunity / Solution / Outcome template is standard across AWS case studies. It has more technical depth than the Luma page but no hard outcome numbers.
- Borrow / avoid for Nebius: Borrow the "right GPU per tier" architecture story (L40S for volume, H100 for heavy work). It maps to Nebius's portfolio and serving-economics message. Avoid a case study with no quantified outcome.

### Entry: 4 | Reducing training time and costs by 50% using AWS Trainium with Splash Music
- URL: https://aws.amazon.com/solutions/case-studies/splash-music-case-study/
- Date: circa Oct 2025 (companion ML blog 2025-10-17)
- Audience / funnel stage: consideration to decision (audio / music model startups)
- Structure: 1. Outcome-as-title 2. One-sentence summary 3. Benefits band of three big numbers 4. Overview 5. Opportunity / Solution / Outcome 6. Two architecture figures 7. Pull quote 8. Services used
- Verbatim excerpts:
  > Splash Music is creating a new music format and reducing training costs by 54 percent by building HummingLM on AWS Trainium.
  > Benefits: "54%" reduction in training costs; "50%" reduction in training time; "30,000+" music creations and >730 million streams
  > "We wanted the robustness of AWS compute instances, but also a single solution for hosting, APIs, deployment, and security. AWS gave us that," says Prabhjeet Ghuman, principal architect at Splash.
  > Splash also migrated 2 PB of data from another cloud provider to Amazon Simple Storage Service (Amazon S3) ... The transfer was completed in 1 week
  > "We're a small team trying to do something massive," says Tracy Chan, CEO at Splash.
  > "Our top five creators are getting so many streams that they would be in the global top 100 if measured against mainstream music-streaming platforms," says Chan.
- Proof devices: benefits band, competitive-migration proof point (data moved from another cloud), accelerator-program tie-in, customer's business outcome (streams), not just infra outcome
- CTA(s): services used links
- Voice notes: Leads with the customer's creative mission ("AI-generated music should incorporate human creativity, not replace it"). This is the M&E sensitivity AWS handles well.
- Borrow / avoid for Nebius: Borrow the three-number benefits band and the pairing of an infra metric with an audience metric. Borrow the "human creativity, not replace it" framing for creative customers. Avoid "migrated from another cloud" as the headline. Nebius is additive, so frame it as "added capacity alongside".

### Entry: 4 | Exists: quick game creation with natural language on AWS
- URL: https://aws.amazon.com/solutions/case-studies/exists-case-study/
- Date: observed 2026-09-28 (beta Sep 2024)
- Audience / funnel stage: consideration (gen-AI game startups)
- Structure: benefits band (5 minutes; 4,500 users) then Overview / Opportunity / Solution / Outcome
- Verbatim excerpts:
  > Learn how Exists in the gaming industry is building an AI-powered solution on AWS that can use natural language text prompts to create 3D games in minutes.
  > "Game creation is a complicated process that requires heavy technical knowledge, good artistic capabilities, and huge teams," says Dr. Yotam Hechtlinger, CEO and founder of Exists.
  > A game creator can generate a fully working multiplayer game in less than 5 minutes.
- Proof devices: time-to-output metric, beta user count, stack narrative (Bedrock + SageMaker + GameLift)
- CTA(s): services used links
- Voice notes: Democratization theme ("zero game creation experience").
- Borrow / avoid for Nebius: Borrow "time to first playable" as a metric type for gaming stories. Avoid weak metrics like "4,500 beta users" as headline proof.

### Entry: 4 | AWS Trainium customers (quote wall)
- URL: https://aws.amazon.com/ai/machine-learning/trainium/customers/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: 1. H1 2. Customer quote cards (Anthropic, Poolside, Decart, Karakuri) 3. Partner quote cards (AGI House, Hugging Face, Red Hat, PyTorch) 4. Next steps
- Verbatim excerpts:
  > Decart: "Trainium's unique architecture -- efficient memory hierarchy and high-throughput AI engines -- proved ideal for Decart's real-time video models, driving full utilization of the hardware. Early testing shows up to 4x higher frame throughput and 2x better cost efficiency compared to top GPUs, with latency reduced from 40 ms to 10 ms. This performance enables live, dynamic, and interactive video generation at scale -- previously impractical on standard hardware." Dean Leitersdorf, Co-founder & CEO
  > Anthropic: "With almost a million Trainium2 chips training and serving Claude today, we're excited about Trainium3" James Bradbury, Head of Compute
- Proof devices: named quotes with head-to-head GPU comparison (Decart), scale (Anthropic's Project Rainier)
- CTA(s): Start building in the console
- Voice notes: Quotes carry all the claims; AWS stays out of direct "vs NVIDIA" statements in its own voice.
- Borrow / avoid for Nebius: Note for competitive: AWS is using a real-time video company to argue that custom silicon beats GPUs for gen-media inference. Nebius's counter should be evidence-led GPU serving economics, not a dismissal.

### Entry: 5 | Trainium3 UltraServers now available (About Amazon news)
- URL: https://www.aboutamazon.com/news/aws/trainium-3-ultraserver-faster-ai-training-lower-cost
- Date: 2025-12-02 (re:Invent)
- Audience / funnel stage: awareness
- Structure: 1. H1 + dek 2. "Key takeaways" bullets 3. Problem framing 4. Product section 5. Networking section 6. Customers 7. Trainium4 roadmap (NVLink Fusion) 8. Resources
- Verbatim excerpts:
  > Amazon EC2 Trn3 UltraServers powered by AWS's first 3nm AI chip help organizations of all sizes run their most ambitious AI training and inference workloads.
  > Customers including Anthropic, Karakuri, Metagenomi, NetoAI, Ricoh, and Splash Music are reducing training and inference costs by up to 50% with Trainium, while Decart is achieving 4x faster inference for real-time generative video at half the cost of GPUs
  > Training cutting-edge models now requires infrastructure investments that only a handful of organizations can afford
  > Trainium4 is being designed to support NVIDIA NVLink Fusion high-speed chip interconnect technology.
- Proof devices: "Key takeaways" box up front, customer roll-call, roadmap tease
- CTA(s): Learn more and get started today
- Voice notes: Consumer-news register (About Amazon), plain-English explanations of latency.
- Borrow / avoid for Nebius: Borrow the "Key takeaways" box at the top of launch posts. Avoid roadmap-teasing unannounced generations.

### Entry: 7 | A kernel-centric path to real-time video generation on Trainium (Amazon Science)
- URL: https://www.amazon.science/blog/a-kernel-centric-path-to-real-time-video-generation-on-trainium
- Date: 2026-09-25
- Audience / funnel stage: developer adoption / technical consideration (world-model and interactive-video builders)
- Structure: 1. Dek naming the problem 2. History hook (world models, Schmidhuber) 3. Customer (Reactor) voice on real-time requirements 4. Science team framing 5. Three hard problems (dynamic shapes, memory access, cache) 6. Kernel results in ms 7. Sharding strategy 8. Generalizability claim 9. Customer vision close
- Verbatim excerpts:
  > Using the Neuron Kernel Interface, a Reactor-AWS collaboration tackled the dynamic shapes, memory access patterns, and cache management that make real-time autoregressive diffusion hard
  > "It's about real time, it's about low latency, and it's about doing that as efficiently as you can at scale," Schmidtchen observed.
  > "In the work we did, the 3D-RoPE kernel went from five seconds to 1.8 milliseconds, cache copies from 23 milliseconds to 1.9 milliseconds per layer, and attention transposes were eliminated entirely by fusing them into the attention kernel," Wu noted.
  > Running Rolling Forcing on a single Trainium2 chip, the collaboration achieved real-time video generation -- a result the teams say generalizes across autoregressive diffusion models.
  > "In the not-so-far future, every pixel will be generated in real time, interactively," he said.
- Proof devices: before/after kernel timings, named scientists, customer CTO quotes, a generalizability claim
- CTA(s): none (editorial)
- Voice notes: Long-form science journalism, heavy but explained jargon, quote-driven.
- Borrow / avoid for Nebius: Borrow this format for Nebius engineering posts on video/world-model serving (before/after ms, customer co-authored). This is the most direct competitive asset for M&E real-time generation. Track it.

### Entry: 9 | Agentic AI headlines AWS re:Invent 2025 across Media and Entertainment
- URL: https://aws.amazon.com/blogs/media/agentic-ai-headlines-aws-reinvent-2025-across-media-and-entertainment/
- Date: 2025-11-19
- Audience / funnel stage: awareness / event demand-gen
- Structure: 1. Thesis paragraph 2. Registration CTA 3. Demo highlights 4. Live show (Sports Forum Live) 5. Attendee guides for M&E and Advertising 6. Day-by-day session codes with one-line descriptions
- Verbatim excerpts:
  > In media and entertainment (M&E), AI is accelerating workflows, unlocking new capabilities, and transforming how content is created, captured, and delivered. In advertising, AI is empowering companies and brands to engage audiences and monetize opportunities in new ways.
  > IND3327: AIOps revolution: How iHeart slashed incident response time by 60% with Bedrock AgentCore (breakout session)
  > IND380: Amazon Ads Creative Agent uses AI agents to democratize ad creation (breakout session)
- Proof devices: customer-titled sessions with metrics in the title
- CTA(s): Register; attendee guides (PDF)
- Voice notes: Catalog prose. Session titles carry the proof ("slashed ... by 60%").
- Borrow / avoid for Nebius: Borrow metrics inside session titles. Note that AWS pairs M&E with Advertising & Marketing as a sibling track.

### Entry: 9 | AWS for M&E IBC 2025 Demo Showcase: Generative AI
- URL: https://aws.amazon.com/media/events/ibc2025-demos/gen-ai/
- Date: IBC Sep 2025 (observed 2026-09-28)
- Audience / funnel stage: consideration (technical evaluators)
- Structure: 1. Solution-area H1 2. Service line 3. Per-demo blocks: problem sentence, what it does, "Powered by Amazon Bedrock", video, architecture diagram, related blog/workshop links
- Verbatim excerpts:
  > Generative AI: Apply generative AI and agentic AI to address the most complex M&E challenges
  > The generating highlights and trailers with agents demonstration uses natural language prompts to automatically generate trailers, promos, and highlight reels.
  > Broadcasters and streaming platforms face challenges with manual content compliance reviews.
  > Media companies and advertising platforms need accessible ways to help small businesses create television advertisements.
- Proof devices: architecture diagrams, open-source SDK references (Strands, MCP), workshop links
- CTA(s): Jump to demo; Enlarge diagram; related content
- Voice notes: Every demo opens with "[Audience] need [capability]", which is a consistent problem-first formula.
- Borrow / avoid for Nebius: Borrow the "demo microsite" pattern with an architecture diagram per use case for Nebius at IBC/NAB. The "[Audience] needs X" opener is easy to reuse.

### Entry: 9 | AWS GDC 2025 Highlights (recap blog)
- URL: https://aws.amazon.com/blogs/gametech/aws-gdc-2025-highlights
- Date: 2025-03-27
- Audience / funnel stage: awareness / post-event nurture
- Structure: 1. Attendance number 2. Product launch (GameLift Streams) 3. Customer sessions 4. Gen AI demos 5. Community (Women in Games) 6. Session list
- Verbatim excerpts:
  > Amazon GameLift Streams, the groundbreaking new capability, enables game streaming directly to players at 1080p and 60 fps without requiring downloads or installations made its debut at GDC.
  > Leveraging Amazon Nova, cutting-edge generative AI foundation models, these demonstrations illustrated how developers and studios of all sizes can streamline development, enhance player engagement, and unlock new monetization models.
  > Green Light: Unleashing Squid Game on Amazon GameLift detailed Netflix's successful launch of a fast-paced mobile game inspired by the hit show.
- Proof devices: named studios on stage (Epic, Netflix Games, Riot, Jackbox), attendance stat, photos
- CTA(s): Learn more about the demos
- Voice notes: Recap-report tone, image captions, community emphasis.
- Borrow / avoid for Nebius: Borrow the recap-with-customer-sessions format as a post-event nurture. Keep it shorter.

### Entry: 9 | Amazon for Games at GDC 2026 (event page)
- URL: https://aws.amazon.com/gametech/events/gdc2026
- Date: March 9-13, 2026
- Audience / funnel stage: awareness to meeting booking
- Structure: 1. Dates/venue + Request meeting 2. "Build, Run, and Grow" 3. Unified Amazon presence (AWS, Luna, Amazon Game Studios) 4. Agentic Arcade 5. Developer Summit 6. Session cards 7. Game Day
- Verbatim excerpts:
  > Build, Run, and Grow Breakthrough Gaming Experiences
  > Experience our Agentic Arcade where you can build custom games leveraging AI agents
  > Angry Birds meets GenAI: Transforming Rovio's Asset Creation with AWS
  > Real-Time Speech AI for Games with Tencent: Squad Comms, AI Teammates, and E-sports Commentary
- Proof devices: studio names in session titles (EA SPORTS, Rovio, Tencent)
- CTA(s): Request meeting; View the AWS Developer Summit sessions
- Voice notes: Playful session titles ("Angry Birds meets GenAI").
- Borrow / avoid for Nebius: Borrow the hands-on "build it at the booth" activation (Agentic Arcade). It turns an infra story into something people can touch.

### Entry: 7 | AI-assisted game production: From static concept to interactive prototype
- URL: https://aws.amazon.com/blogs/gametech/ai-assisted-game-production-from-static-concept-to-interactive-prototype/
- Date: 2025-11-21
- Audience / funnel stage: developer adoption
- Structure: 1. Problem (late validation in game dev) 2. What AI enables (bullets) 3. The demo (Agentic Arcade) 4. Four agent stations 5. Technical architecture 6. How to apply the patterns
- Verbatim excerpts:
  > Game development often begins long before anything is playable.
  > This shifts polish and interactivity earlier in the development cycle, enabling teams to make better-informed creative decisions before committing significant engineering resources.
  > Agentic Arcade is organized around four stations that mirror a professional game studio workflow.
- Proof devices: reference architecture, a demo turned into a reusable pattern
- CTA(s): apply these patterns (in-text)
- Voice notes: Practitioner voice. It mirrors studio roles (Director, Artist, Developer, Playtester agents).
- Borrow / avoid for Nebius: Borrow the "event demo becomes a tutorial blog" recycling.

### Entry: 18 | AWS named a Leader in the 2026 Gartner MQ for Strategic Cloud Platform Services, 16 years running
- URL: https://aws.amazon.com/blogs/migration-and-modernization/aws-named-a-leader-in-gartners-2026-strategic-cloud-platform-services-magic-quadrant-16-years-running/
- Date: 2026-09-04
- Audience / funnel stage: consideration / executive reassurance
- Structure: 1. Badge claim with tenure 2. Gartner quotes (definition of Leader) 3. "Where AWS is delivering value" three pillars 4. Pivot to a product (AWS Transform) 5. Customer numbers 6. Key takeaways 7. Get the report
- Verbatim excerpts:
  > For the 16th consecutive year, Gartner has recognized Amazon Web Services (AWS) as a Leader ... and once again placed AWS highest on the Ability to Execute axis.
  > Amazon Web Services (AWS) is the longest-running Leader in this Magic Quadrant.
  > They need the security, governance, and operational tooling to move agents from prototype to production.
  > Meeting customers where they are, even when that means operating across multiple providers, is not a concession. It is a commitment to solving the real problem.
- Proof devices: Gartner badge, tenure, axis placement, verbatim Gartner definitions (compliant usage), customer metrics
- CTA(s): Download the full 2026 Gartner Magic Quadrant
- Voice notes: Exec first person ("When I talk to customers"). The badge is used as a springboard into a product pitch.
- Borrow / avoid for Nebius: Borrow the "badge, then three reasons, then one product, then report CTA" structure for ClusterMAX Platinum. The multicloud line is useful external validation for Nebius's additive positioning.

### Entry: 4 | Generative AI Customer Stories (hub)
- URL: https://aws.amazon.com/ai/generative-ai/customers/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: hero story video, then tabbed "Building differentiated experiences" (Data Foundations / Migration / Security / Infrastructure), story cards, video series
- Verbatim excerpts:
  > AWS gives customers the most choice and flexibility, ensuring they can quickly build cost-friendly, transformative experiences with strong data foundations, security, and infrastructure.
  > Training visual models with one,000x more data than largest LLMs
- Proof devices: story cards by pillar (Omnicom for marketing, Luma for infrastructure)
- CTA(s): Connect with a specialist
- Voice notes: The hub has a visible typo ("one,000x", "6eight7,600"), a sign of automated number-to-word rendering.
- Borrow / avoid for Nebius: Avoid automated copy transforms on proof numbers. Proofread every metric.

### Entry: 15 | Customer-amplified social: SplashMusic composes smarter with AWS Trainium (LinkedIn)
- URL: https://www.linkedin.com/posts/tracypatrickchan_splashmusic-composes-smarter-with-aws-trainium-activity-7384692083791626240-rpR4
- Date: about Oct 2025 (shown as "11mo")
- Audience / funnel stage: awareness (founder network)
- Structure: customer CEO reposts the AWS YouTube customer video with one line
- Verbatim excerpts:
  > Randeep S. Bhatia repping how Amazon Web Services (AWS) is helping us innovate at Splash!
  > SplashMusic composes smarter with AWS Trainium | Amazon Web Services
- Proof devices: customer-as-messenger
- CTA(s): link to the video
- Voice notes: Casual, emoji, first person from the customer.
- Borrow / avoid for Nebius: Borrow the practice of producing a short customer video designed for the customer to post. Also observed: an AWS games exec's LinkedIn post, "Less than 2 weeks to GDC 2026! Check out the presence me and my Amazon Web Services (AWS) colleagues will have at the conference!" (https://www.linkedin.com/posts/chrism_aws-for-games-at-gdc-2026-activity-7431894558822543360-BZia). The employee-amplification pattern links to the event page.

### Entry: 19 | AWS Generative AI Accelerator (not fetched, from search snippet and case study)
- URL: https://aws.amazon.com/startups/accelerators/generative-ai (page returned no content to the fetcher)
- Date: 2026 cohort (search snippets report a June to July 2026 application window)
- Audience / funnel stage: developer adoption (early-stage gen-AI startups)
- Structure: not captured
- Verbatim excerpts (from the fetched Splash Music case study, which references the program):
  > Splash joined the AWS Generative AI Accelerator program, an 8-week hybrid program that supports generative and agentic AI startups. This connected Splash to the AWS Generative AI Innovation Center
- Search-snippet (not fetched, from search snippet): up to $1M in AWS credits; 8-week program; no equity.
- Proof devices: alumni become case studies (Splash)
- CTA(s): apply (not captured)
- Voice notes: n/a
- Borrow / avoid for Nebius: Note the loop from program to case study to keynote. AWS turns accelerator alumni into gen-media proof points within a year.

## Google Cloud

### Positioning in one line (their own words, verbatim tagline + URL)
> Google Cloud for media and entertainment: "Streamline content production and personalize audience experiences with groundbreaking multimodal AI models, Google-quality search, and a secure data platform that protects valuable IP." (https://cloud.google.com/solutions/media-entertainment)

> AI Hypercomputer: "Train, serve and operate your AI applications on the agent-native infrastructure powering Google." (https://cloud.google.com/solutions/ai-hypercomputer)

### Entry: 3 | Google Cloud for media and entertainment (industry hub)
- URL: https://cloud.google.com/solutions/media-entertainment
- Date: observed 2026-09-28
- Audience / funnel stage: awareness to consideration
- Structure: 1. H1 + value-prop subhead 2. Talk to an expert 3. Hero feature (Wizard of Oz at Sphere) 4. Gated report promo (2026 AI Agent Trends) 5. "Reimagine the media and entertainment value chain" tabs: Enhance content production / Unlock the value of content / Personalize audience experiences / Enhance enterprise productivity. Each tab has a customer video, named solutions and product links. 6. "Uniquely positioned" four differentiators 7. Partner ecosystem 8. Customer carousel (FOX Sports, Spotify, Globo, WBD, MLB, Sphere, Snap, etc.) 9. Resources (blogs, reports) 10. Products 11. "Why M&E trust Google Cloud" (MPA, TPN) 12. FAQ (responsible AI, data, multicloud, migration time)
- Verbatim excerpts:
  > Google Cloud for media and entertainment
  > Streamline content production and personalize audience experiences with groundbreaking multimodal AI models, Google-quality search, and a secure data platform that protects valuable IP.
  > Solution names: "Create Assist", "Localization", "Archive Modernization", "Live Production", "Virtual Studio", "Direct-to-Consumer Streaming", "Metadata Enrichment", "Media Search"
  > Localization automates and streamlines the production of captions, subtitles, and dubbing, making it easy to adapt content for global audiences.
  > Virtual Studio enables virtualized post-production and rendering, empowering teams to collaborate quickly, seamlessly, and more securely across the globe, while minimizing costs and complexity.
  > Learn how Warner Bros. Discovery built an AI captioning tool and saw a 50% reduction in costs, and an 80% reduction in the time to manually caption a file
  > Snap has deployed the multimodal capability of Gemini within their "My AI" chatbot and has since seen over 2.5x as much engagement
  > we work with customers to configure their cloud services to support Motion Picture Association (MPA) best practices, and we are the first hyperscale office suite to achieve TPN Gold+ Certification.
  > FAQ: "Customers always own their data. When using Gemini Enterprise Agent Platform your proprietary data used for fine-tuning is kept private and is not used to train Google's foundation models."
  > FAQ: "ensuring you can leverage the best of all clouds without being locked in."
  > Close: "Let's start building your tomorrow, today."
- Proof devices: flagship creative showcase (Sphere), a customer per tab, security certifications (MPA, TPN Gold+), gated research, IP-protection FAQ
- CTA(s): Talk to an expert; Download the report; Read now; Watch now
- Voice notes: Polished and editorial. It names specific M&E workflows (captions, dubbing, archive, virtual studio) rather than services. The M&E trust vocabulary (MPA, TPN) is used fluently.
- Borrow / avoid for Nebius: Borrow the named-workflow solution taxonomy and the M&E trust block (TPN/MPA, if Nebius qualifies). Borrow the FAQ answering "who owns my data / is it used to train". Nebius must not claim TPN without evidence.

### Entry: 3 | Google Cloud for games (industry hub)
- URL: https://cloud.google.com/solutions/games
- Date: observed 2026-09-28
- Audience / funnel stage: awareness to consideration
- Structure: 1. H1 "Living games" subhead 2. Talk to an expert 3. EA hero 4. Thought-leadership feature (agents) 5. Three tabs: Transform player experiences / Accelerate game development / Drive efficient operations 6. "Uniquely positioned to support living games" four differentiators 7. Customer grid (Capcom, EA, NCV, Bandai Namco, NACON, PONOS, Tencent, Embark) 8. Resources (reports, "Co-op mode" partners) 9. Products (GKE, Spanner, Agones) 10. Trust
- Verbatim excerpts:
  > Explore the future of living games with Google Cloud. Deliver exceptional player experiences with AI, creating worlds that come alive to delight players and keep them coming back for more.
  > Leverage AI for game development to rapidly iterate on ideas, generate assets quickly, and automate testing.
  > Train and deploy AI models faster and more efficiently with Google Cloud's flexible infrastructure or simpler, managed options
  > Powering everlasting love for the game
  > PONOS: Migrating the popular game "The Battle Cats" to Google Cloud, achieving modernization while minimizing impact on users ... Learn about PONOS' large-scale migration from AWS to Google Cloud
  > AI meets the games industry: Why are 90% of developers are already using AI to innovate?
- Proof devices: marquee Japanese and Western publishers, a competitive-migration story, owned coined term ("living games"), gated survey report
- CTA(s): Talk to an expert; Read now; Download now
- Voice notes: Coins and repeats a category term ("living games") across page, blogs and GDC. Gaming metaphors throughout.
- Borrow / avoid for Nebius: Borrow the idea of one coined, repeated category frame. It must be grounded in an existing internal source per house rules, not invented. Avoid publicizing competitive migrations. Nebius is additive.

### Entry: 2 | AI Hypercomputer
- URL: https://cloud.google.com/solutions/ai-hypercomputer
- Date: observed 2026-09-28 (post Next '26)
- Audience / funnel stage: consideration (infra buyers, CFO angle)
- Structure: 1. H1 + agent-native subhead 2. Speak to an expert 3. News rail (Futurum CFO report, Gartner MQ AI Infrastructure) 4. Three job sections: Smarter, faster training / Responsive, efficient inference / Flexible, open, reliable operations, each with 3 metric-led cards 5. Capacity consumption models 6. Agent-ready systems (trust, energy, IP security) 7. Customer stories with "spark" AI Q&A prompts (WPP, Puma, Toyota, LG, MLB) 8. Analyst insights (IDC, Gartner, Forrester) 9. Tutorials and docs
- Verbatim excerpts:
  > Train, serve and operate your AI applications on the agent-native infrastructure powering Google.
  > See why Google was named Leader in Gartner Magic Quadrant for AI Infrastructure ... Read the report to see why AI Hypercomputer is positioned furthest for execution and vision.
  > Develop LLMs 36% faster and squeeze up to 97% productivity ( Goodput) out of every accelerator using TPU 8t
  > We also know that one size doesn't fit all, so we partner closely with NVIDIA to deliver the latest GPUs
  > Save up to 91% on batch or fault-tolerant jobs with Spot VMs, up to 50% on jobs with a flexible start date using Dynamic Workload Scheduler, and up to 50% off when you sign up for committed use discounts.
  > Google Cloud supports 9 out of 10 top AI labs and 70 percent of funded AI startups.
  > WPP has significantly optimized humanoid robot training by leveraging Google Cloud's G4 VMs and NVIDIA Isaac Sim, reducing reinforcement learning cycles from 24 hours to less than one hour. ... for the film and marketing industries.
  > This IDC report explores the real customer impact of AI Hypercomputer for AI workloads. Read the full report to see customer data illustrating a 353% improvement in ROI
  > Google received the highest score of all vendors in the Current Offering category and received the highest possible score in 16 out of 19 evaluation criteria (Forrester Wave AI Infrastructure Solutions, Q4 2025)
- Proof devices: three analyst firms, lab-adoption share stat, goodput percentage, consumption-model discounts, customer videos, energy and grid pledges
- CTA(s): Speak to an expert; Read the report; Take the course / tutorial
- Voice notes: The job-to-be-done structure (train / serve / operate) with a number on every card. It names a CFO audience explicitly.
- Borrow / avoid for Nebius: Borrow the train / serve / operate structure with one proof number per card, and the "capacity, your way" consumption section. Nebius's ClusterMAX Platinum can sit where Google places its analyst badges.

### Entry: 2 | Tensor Processing Units (TPUs)
- URL: https://cloud.google.com/tpu
- Date: observed 2026-09-28
- Audience / funnel stage: consideration to developer adoption
- Structure: 1. H1 + subhead 2. News / dev hub CTAs 3. Intro + "decade of TPUs" 4. Benefits 5. Versions (TPU 8t, 8i, Ironwood, Trillium) with status 6. Software stack (JAX, TorchTPU, OpenXLA, MaxText, Tunix, vLLM) 7. Customer stories (Citadel, Nuro, Lightricks) 8. Workload guides 9. Docs
- Verbatim excerpts:
  > Train, tune, and deploy advanced AI on purpose-built accelerators
  > They are the engine behind Gemini and Google's flagship billion-user products, including Search, Photos, and Maps.
  > With up to 1 million TPU chips in a single cluster, TPUs maximize goodput
  > TPU 8i ... provides an 80% performance-per-dollar improvement over previous generations for low-latency inference for large MoE models.
  > Lightricks has significantly accelerated the training of its 13-billion-parameter generative video models by migrating its codebase to JAX on Google Cloud TPUs, increasing daily training steps by 40%.
- Proof devices: "we run Google on it", scale ceiling, gen-media customer, open-source stack
- CTA(s): Get the latest TPU news; Visit the TPU developer hub
- Voice notes: The "powers Gemini/Search" credibility transfer is used repeatedly.
- Borrow / avoid for Nebius: Nebius can't borrow "we run our own billion-user products". Its credibility transfer has to come from customers and third-party ratings instead.

### Entry: 2 | Gemini Enterprise Agent Platform (formerly Vertex AI)
- URL: https://cloud.google.com/vertex-ai
- Date: observed 2026-09-28 (renamed at Next '26, April 2026)
- Audience / funnel stage: consideration (developers, platform teams)
- Structure: rename banner, H1, free-credit CTA, highlights, features, model catalog, open platform
- Verbatim excerpts:
  > All the power of Vertex AI you know and love, now within Gemini Enterprise Agent Platform.
  > Innovate, build, and deploy enterprise ready agents
  > New customers get up to $300 in free credits to try Agent Platform and other Google Cloud products.
  > Choose from Google's latest multimodal models like Gemini 3.7 Flash, third-party models like Anthropic's Claude Model Family, and open models like Gemma in Model Garden.
- Proof devices: model breadth, free credits
- CTA(s): Try Agent Platform free; Contact sales
- Voice notes: Rebrand managed with reassurance ("you know and love").
- Borrow / avoid for Nebius: Note for sellers: M&E buyers will still say "Vertex". Use both names in competitive material.

### Entry: 11 | Compute Engine VM instance pricing
- URL: https://cloud.google.com/compute/gpus-pricing (served the VM pricing page)
- Date: observed 2026-09-28
- Audience / funnel stage: decision
- Structure: promo banner, machine-family chooser by optimization goal, pricing overview, discount models (Spot, CUDs, flexible CUDs), FAQ
- Verbatim excerpts:
  > Accelerator-optimized: Ideal for massively parallelized Compute Unified Device Architecture (CUDA) compute workloads, such as machine learning (ML) and high performance computing (HPC).
  > Spot prices are variable and can change up to once every day, but provide discounts of up to 91% off of the corresponding default price for many machine types, GPUs, TPUs, and Local SSDs.
  > When you commit to GPU or Local SSD resources, you must also reserve those resources and attach those reservations to your commitment.
- Proof devices: discount percentages
- CTA(s): Pricing calculator; Get started for free
- Voice notes: Reference-doc register. GPU list prices are not on the main page (they are on sub-pages and in the calculator).
- Borrow / avoid for Nebius: Nebius's transparent on-page GPU pricing is a differentiator against this maze. Say so in comparison content, and cite the hyperscaler pages as they are.

### Entry: 4 | Lightricks' LTXV: open source AI video generation, powered by Google Cloud
- URL: https://cloud.google.com/customers/lightricks-ltxv
- Date: observed 2026-09-28 (LTXV era, 2025)
- Audience / funnel stage: consideration (video-model builders)
- Structure: 1. H1 2. Results dek 3. Market context with third-party projection 4. Customer intro with scale 5. Pull quote 6. Challenge 7. Results (speed, TPU memory, Trillium) with quotes 8. Support section 9. Open-source philosophy 10. Company facts (industry, products)
- Verbatim excerpts:
  > Lightricks' LTXV: The first open source AI video generation model, powered by Google Cloud
  > "Creating LTXV, our AI-powered text-to-video model, required the world's best data storage, processing, and infrastructure solutions. Google Cloud was the clear choice" Ofir Bibi, VP Research, Lightricks
  > TPU's immense memory capacity enabled Lightricks to feed multiple video frames into a single chip, allowing the model to be trained on longer videos, which significantly enhanced motion consistency.
  > "turning a six-month project into four, and accelerating our time-to-market by 50%," Bibi says.
  > "Google Cloud handled DevOps for us, letting us focus on core engineering. ... we were able to operate with just 50% of the team we'd typically need at the start."
  > "Our close relationship with Google Cloud's engineers has proven to be an invaluable asset for us."
  > Industry: Media & Entertainment, Technology
- Proof devices: time-to-market, team-size savings, a technical "why" (memory lets you fit more frames, which improves motion consistency), engineer-access quote
- CTA(s): Get started for free
- Voice notes: Repeats the same quote twice (inline and as a pull quote). Superlatives come from the customer, not Google.
- Borrow / avoid for Nebius: Borrow the technical causal chain (hardware property, then model-quality outcome). That is the most persuasive pattern for video-model builders. Borrow the "hands-on engineers" proof. The Nebius equivalent is solution-architect support.

### Entry: 7 | How Lightricks trains video diffusion models at scale with JAX on TPU
- URL: https://cloud.google.com/blog/products/media-entertainment/how-lightricks-trains-video-diffusion-models-at-scale-with-jax-on-tpu
- Date: 2025-11-11
- Audience / funnel stage: developer adoption
- Structure: 1. Customer co-bylines 2. Google PM framing intro 3. "In their own words" story: creator's challenge, hitting the wall, why JAX worked 4. Stack diagram 5. CTA to JAX community
- Verbatim excerpts:
  > Training large video diffusion models at scale isn't just computationally expensive -- it can become impossible when your framework can't keep pace with your ambitions.
  > Many existing models felt like a "prompt and pray" experience, offering little control and long rendering times that stifled creativity.
  > These changes delivered linear scaling that translates to 40% more training steps per day -- directly accelerating model development and time to market.
  > our team's productivity skyrocketed, doubling the number of pull requests we could merge in a week.
- Proof devices: customer-authored post, engineering metrics (steps/day, PRs/week)
- CTA(s): Reach out via GitHub; jaxstack.ai
- Voice notes: Customer first person. Filed under the "Media & Entertainment" blog category, so gen-media infra counts as M&E at Google.
- Borrow / avoid for Nebius: Borrow the customer-bylined engineering post, and file gen-media infra stories under M&E. Unusual metrics like PRs merged per week read as authentic.

### Entry: 17 | Building the agentic future: Google Cloud's M&E partner ecosystem (NAB 2026)
- URL: https://cloud.google.com/blog/products/media-entertainment/agentic-media-and-entertainment-is-here-see-how-our-ecosystem-helps-build-it
- Date: 2026-04-16
- Audience / funnel stage: awareness / partner-led consideration
- Structure: 1. Thesis 2. Mission 3. Four value-chain sections (production; content value; global reach; reliability), each with 2 to 4 partners and one line of proof 4. Booth CTA 5. Report promo
- Verbatim excerpts:
  > As we gather in Las Vegas for NAB Show 2026, the industry conversation has shifted. We are no longer asking if AI works; we're now focused on how it scales. The era of AI experimentation is over -- production-grade execution is here.
  > At Google Cloud, we believe no studio or broadcaster should have to build this future in isolation.
  > Avid: With the launch of Content Core on Google Cloud, Avid is delivering a truly cloud-native studio.
  > Backlight ... Customers see up to 50% shorter production cycles and save up to 60% on storage
  > From the cameras, to the cloud, to the viewers' screens, these partners represent the future of a more creative, efficient, and agentic media industry.
- Proof devices: partner logos organized by value chain (Avid, Backlight, Ateme, Perfect Memory, Vionlabs, Bitmovin, Harmonic, Zixi), partner metrics
- CTA(s): Visit booth #W2731; Read the report
- Voice notes: Thesis-first, then roll-call. "From X to Y" subheads throughout.
- Borrow / avoid for Nebius: Borrow the "ecosystem by value-chain stage" post for Nebius partners (ISVs building on Nebius). "No studio should have to build this in isolation" is a good additive frame.

### Entry: 9 | Media at the speed of ideas: The rise of the agentic production environment (NAB 2026)
- URL: https://cloud.google.com/transform/media-at-the-speed-of-ideas-the-rise-of-the-agentic-production-environment-nab
- Date: 2026-04-16
- Audience / funnel stage: awareness (M&E executives)
- Structure: 1. Human hook (stories and manual work) 2. From pilots to production 3. Generative vs agentic definition 4. Imagined agent examples 5. Four areas with customer news (Avid, CANAL+, Gray/Quickplay, MLB, NBCU, Cadent) 6. "The foundation" four capabilities 7. Booth CTA
- Verbatim excerpts:
  > The media industry runs on stories -- from the creators who dream them to the audiences they inspire. But the biggest barrier to innovation has rarely been lack of imagination. It's the manual work required to bring those ideas to life.
  > Generative AI helps creatives produce content. Agentic AI goes further, reasoning through multi-step goals and using specialized tools to solve complex problems, always with human oversight.
  > Groupe CANAL+ ... are also providing their production partners and creative teams with Veo to generate scenes impossible to produce using traditional methods.
  > Cadent saw a 35% increase in campaign Return on Ad Spend (ROAS) across their campaigns and saved 3,000 employee hours
  > Infrastructure built for AI: From TPUs to the latest G4 instances, media companies can choose the custom chips that match their workloads, whether that's for live sports or breaking news.
  > Enterprise-grade security: We protect media companies' most valuable assets with Media & Entertainment security protocols and compliance with Trusted Partner Network (TPN) guidelines.
- Proof devices: news-hook customer announcements, ad-tech ROAS metric, security compliance
- CTA(s): Contact Sales; Visit booth
- Voice notes: Executive-essay voice. "Always with human oversight" reassures creatives. Infra is one of four foundation bullets.
- Borrow / avoid for Nebius: Borrow the opening that credits creatives' imagination and blames manual work. It respects the audience. Borrow the "human oversight" reassurance.

### Entry: 4 | The AI magic behind Sphere's 'The Wizard of Oz' experience
- URL: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/sphere-wizard-of-oz/
- Date: 2025-04-08
- Audience / funnel stage: awareness (industry-wide, press)
- Structure: 1. Cultural hook (Technicolor myth) 2. Scale of the project and team 3. Producer quote 4. Google Hollywood-veteran quote 5. Three technical hurdles (super resolution, outpainting, performance generation) 6. Fine-tuning on archives 7. Rights-holder collaboration (Warner Bros.) 8. CEO "leap of faith" close
- Verbatim excerpts:
  > "The Wizard of Oz" may not be the first film to be reconceptualized with AI, but it may soon be known for that, too.
  > "We realized that we really needed to do it with AI." (Jane Rosenthal, producer)
  > Not a line of new dialogue was added nor a note of new music was sung in enriching this classic for Sphere.
  > "We're starting with the original four-by-three image on a 35mm piece of celluloid -- it's actually three separate, grainy film negatives; that's how they shot Technicolor," Hays says.
  > Every change, Hays notes, was made in close collaboration with Warner Bros., to ensure continuity with the spirit of the original.
- Proof devices: iconic IP, Hollywood-credentialed spokespeople, craft respect, rights-holder sign-off
- CTA(s): none (editorial, Keyword blog)
- Voice notes: Magazine feature writing with puns ("Follow the yellow brick code"). Emphasizes preservation over replacement.
- Borrow / avoid for Nebius: Borrow the "respect the original / human craft" framing and the rights-holder collaboration line when telling studio stories. Avoid puns in serious B2B assets.

### Entry: 9 | A new era of gaming: next generation of play redefined by AI agents (GDC 2026)
- URL: https://cloud.google.com/transform/a-new-era-of-gaming-how-the-next-generation-of-play-is-being-redefined-by-ai-agents
- Date: 2026-03-11
- Audience / funnel stage: awareness to consideration (studio leaders)
- Structure: 1. Big-shift thesis 2. Callback to "Living Games" 3. Three promises (developer experience, transform play, protect IP) 4. Customer and partner vignettes, each with quote and trailer (10Six, Antstream, Atlas, Dreamlands, Elisa, Parallel) 5. Close + booth + POC CTA
- Verbatim excerpts:
  > The games industry is currently navigating its most transformative shift since the move from 2D to 3D graphics -- and it's being driven by AI agents.
  > Developers can automate repetitive tasks like playtesting and code generation -- driving down cost pressures that have surged 90% since 2017.
  > With Google's industry-first, two-pronged indemnification, gaming developers are covered in both their training data and generated outputs.
  > "AI is not a replacement for human creativity -- we don't use it to write our games from the ground up. Instead, we taught Gemini how we write to help turn our creative visions into reality." Susan Cummings, CEO, 10Six Games
  > "The games development industry has been stuck in a paradigm where AI means 'type a prompt, get an output.' That's useful for exploration, but it breaks down in production," said Ben James, founder of Atlas.
  > This agentic approach allows studios to prototype ideas that once took months and $100,000 for a fraction of the cost
  > At Google Cloud, we're helping game companies refill their creative stamina bars
  > Ready to build? Start your AI-powered POC at cloud.google.com/solutions/games.
- Proof devices: startup roster with trailers, IP indemnification, marketplace listings, a cost statistic
- CTA(s): Visit GDC Booth #1227; Start your AI-powered POC; Tweet this quote
- Voice notes: Gamer idiom, big historical framing, many customer quotes that pre-empt the "AI replaces artists" objection.
- Borrow / avoid for Nebius: Borrow customer quotes that address the creative-replacement fear head-on. IP indemnification is a Google-specific weapon Nebius cannot match. Prepare an honest seller answer.

### Entry: 18 | Google Named a Leader in the Gartner MQ for AI Application Development Platforms (mid-cycle update)
- URL: https://cloud.google.com/blog/products/ai-machine-learning/google-named-a-leader-in-the-gartner-magic-quadrant
- Date: 2026-05-13
- Audience / funnel stage: consideration
- Structure: 1. Update note 2. Badge plus axis placement 3. Platform rename context 4. Three principles, each with a customer quote (L'Oreal, Payhawk, Burns & McDonnell) 5. Report CTA
- Verbatim excerpts:
  > In this update, Google is a Leader, positioned highest in Ability to Execute and ranked #1 ranking across the three use cases assessed in the associated Critical Capabilities report.
  > Governance as default, not an afterthought
  > In our opinion, the mid-cycle update published last week reflects continued momentum.
- Proof devices: Gartner badge plus Critical Capabilities ranking, customer quotes per principle
- CTA(s): report download (implied)
- Voice notes: Uses Gartner-compliant hedges ("In our opinion", "In our view").
- Borrow / avoid for Nebius: Borrow the compliant hedging when citing any third-party rating, including ClusterMAX. Borrow "principle, then customer quote" pairing.

### Entry: 18 | Google is a Leader in the Gartner MQ for Strategic Cloud Platform Services (2025)
- URL: https://cloud.google.com/blog/products/compute/google-is-a-leader-in-gartner-magic-quadrant-for-scps
- Date: 2025-08-08
- Audience / funnel stage: consideration / executive reassurance
- Structure: 1. Badge + milestone 2. Three advantages 3. Five principles with product proof 4. Report CTA
- Verbatim excerpts:
  > For the eighth consecutive year, Gartner has named Google a Leader in the Gartner Magic Quadrant for Strategic Cloud Platform Services. This year, however, marks a major milestone: Google is now positioned furthest for completeness of vision.
  > Google, like in 2024, is again ranked #1 for AI/ML in the 2025 Gartner Critical Capabilities for Strategic Cloud Platform Services.
  > Rapid Storage ... 5x lower latency for random reads and writes compared to other leading hyperscalers
- Proof devices: badge, axis, Critical Capabilities rank, comparative storage claim
- CTA(s): See the results
- Voice notes: Exec-bylined (Brad Calder, Amin Vahdat). Each AWS and Google badge post picks the axis it wins (AWS: Execute; Google: Vision).
- Borrow / avoid for Nebius: Borrow "pick the dimension you win and name it precisely" (for example, ClusterMAX tier plus the specific criteria).

### Entry: 5 | What's next in Google AI infrastructure: Scaling for the agentic era (Next '26)
- URL: https://cloud.google.com/blog/products/compute/ai-infrastructure-at-next26
- Date: 2026-04-22
- Audience / funnel stage: awareness to consideration
- Structure: 1. Thesis (answering to acting) 2. Agentic workload explainer 3. Bulleted announcement list 4. Sections: TPU 8t/8i, A5X Vera Rubin, Axion/CPU, Virgo Network, storage, GKE 5. Customer proof inline (Thinking Machines)
- Verbatim excerpts:
  > AI is evolving from answering questions to reasoning and taking action.
  > In the agentic era, a single intent triggers a chain reaction.
  > We know that one size doesn't fit all. Different customers have different workloads, different requirements, and different use cases. So, we also partner deeply with NVIDIA
  > Google Cloud Managed Lustre now delivers 10 TB/s of bandwidth -- a 10x improvement over last year and up to 20x faster than other hyperscalers.
  > GKE Agent Sandbox with Google Axion N4A offers up to 30% better price-performance than agent workloads on other hyperscalers.
  > Google Cloud is proud to be a founding contributor to llm-d alongside Red Hat, IBM Research, CoreWeave, and NVIDIA, uniting around a clear, industry-defining vision: any model, any accelerator, any cloud.
- Proof devices: "vs other hyperscalers" comparatives, open-source consortium membership, customer result
- CTA(s): deep-dive links
- Voice notes: Explains why the workload changed before listing SKUs. Direct comparative claims against "other hyperscalers" without naming them.
- Borrow / avoid for Nebius: Borrow the "workload changed, so infrastructure must change" opener for serving-economics content. Note that Google names CoreWeave as a fellow llm-d contributor.

### Entry: 17 | Google Cloud and NVIDIA expand AI innovation across industries at GTC 2026
- URL: https://cloud.google.com/blog/products/compute/google-cloud-ai-infrastructure-at-nvidia-gtc-2026
- Date: 2026-03-16
- Audience / funnel stage: consideration
- Structure: 1. Thesis 2. Bulleted announcements (infra, software, ecosystem) 3. G4 VMs section with four customer quotes 4. Fractional G4 (1/2, 1/4, 1/8 GPU) 5. NVIDIA exec quote 6. Vera Rubin 7. Dynamo + GKE
- Verbatim excerpts:
  > Now with G4 VMs powered by NVIDIA Blackwell, we're pushing our multimodal models even further -- faster inference, better reliability, instant replies across languages. Mati Staniszewski, Cofounder, ElevenLabs
  > After transitioning to G4 VMs, we achieved a 50% reduction in processing latency and 6x increase in throughput just by updating our Terraform scripts. Alfonso Acosta, Head of Engineering, Imgix
  > 1/4 GPU: Optimized for mainstream workloads, including mid-range creative design, video transcoding, and real-time data visualization.
  > "With Google Cloud, we're introducing fractional G4 VMs powered by NVIDIA RTX PRO 6000 to let customers right-size GPU capacity and maximize ROI." Ian Buck, NVIDIA
- Proof devices: NVIDIA exec co-quote, customer quote wall (audio AI, image processing), "first in the industry" claim for fractional vGPU
- CTA(s): section links
- Voice notes: Co-marketing timed to a partner event. Creative and video workloads are called out for the RTX PRO class.
- Borrow / avoid for Nebius: Borrow timing launches to GTC with an NVIDIA exec quote, which Nebius can also secure. Watch for fractional RTX PRO 6000 as a competitive offer for rendering, transcoding and creative workloads.

### Entry: 10 | Thinking Machines Expands Use of Google Cloud AI Hypercomputer
- URL: https://www.googlecloudpresscorner.com/2026-04-22-Thinking-Machines-Expands-Use-of-Google-Cloud-AI-Hypercomputer
- Date: 2026-04-22
- Audience / funnel stage: awareness / market signal
- Structure: dateline, agreement, hardware plus metric, stack services, customer quote, Google quote, NVIDIA quote, since-when line, boilerplate
- Verbatim excerpts:
  > In early testing, Thinking Machines saw training and serving speed increase 2X with A4X Max VMs, compared to prior generation GPUs.
  > "By leveraging A4X Max and the AI Hypercomputer integrated stack, Google Cloud got us running at record speed with the reliability we demand," said Myle Ott, Founding Researcher, TML.
  > Thinking Machines began working with Google Cloud in 2025.
- Proof devices: frontier-lab logo, three-party quote structure (customer, Google, NVIDIA)
- CTA(s): none
- Voice notes: Standard PR Newswire template.
- Borrow / avoid for Nebius: Borrow the three-quote structure (customer, Nebius, NVIDIA) for capacity deals.

### Entry: 8 | 2026 AI Agent Trends in Media and Entertainment (gated report)
- URL: https://cloud.google.com/resources/content/ai-agent-trends-media-entertainment-2026
- Date: 2026 (observed 2026-09-28)
- Audience / funnel stage: awareness / lead capture
- Structure: H1, subhead, long form (name, email, phone, title, company, country, state, opt-in), five-bullet teaser
- Verbatim excerpts:
  > Five trends shaping the media and entertainment industry in 2026
  > Agents for every employee: Empowering individuals to achieve peak productivity.
  > Agents for every workflow: Connecting your processes with grounded agentic systems.
  > Agents for scale: Upskilling talent will be the ultimate driver of business value.
- Proof devices: annual franchise (2025 AI Trends for M&E preceded it)
- CTA(s): Get the report
- Voice notes: Parallel "Agents for X" list.
- Borrow / avoid for Nebius: Borrow the annual-franchise idea (a yearly M&E AI infrastructure outlook). Avoid a long gated form for top-of-funnel.

### Entry: 8 | 2025 ROI of AI in media and entertainment (gated report)
- URL: https://cloud.google.com/resources/content/roi-of-ai-media-entertainment
- Date: 2025
- Audience / funnel stage: consideration / lead capture
- Structure: H1, subhead, form, three-bullet "what you get" teaser
- Verbatim excerpts:
  > How AI agents are helping captivate audiences
  > Based on a survey of 471 senior leaders from media and entertainment organizations, this report unpacks the stats to give you an up-to-the-minute snapshot of how gen AI and agentic AI are delivering value today.
  > The AI agent ROI checklist: 7 steps to help you build your AI agent plan.
- Proof devices: survey sample size, a practical checklist
- CTA(s): Get the report
- Voice notes: The sample size is stated upfront.
- Borrow / avoid for Nebius: Borrow the stated sample size and checklist deliverable if Nebius commissions research. Never publish a survey number without the sample.

### Entry: 8 | Future of AI: Perspectives on generative media for startups (gated report)
- URL: https://cloud.google.com/resources/content/future-of-ai-genmedia
- Date: 2026 (announced at Next '26 as "New gen media report")
- Audience / funnel stage: awareness (gen-media founders)
- Structure: H1, subhead, form, five-bullet teaser
- Verbatim excerpts:
  > Industry leaders' perspectives on the future of generative media -- and what it means for your startup.
  > The rising value of the human element: Why authentic storytelling, creative taste, and unique lived experiences will become your ultimate defensible moat in an automated world.
  > How the media landscape is shifting: From the evolution of static text to the rise of bi-directional media, interactive 3D worlds, and deeply personalized audiovisual content.
- Proof devices: founder and investor voices
- CTA(s): Get the report
- Voice notes: Aimed squarely at the gen-media startup ICP, which is Nebius's core M&E buyer.
- Borrow / avoid for Nebius: A direct competitive asset for Nebius's gen-media ICP. Consider a Nebius equivalent built on customer interviews.

### Entry: 19 | Google for Startups: AI program (up to $350,000)
- URL: https://cloud.google.com/startup/ai
- Date: observed 2026-09-28
- Audience / funnel stage: developer adoption
- Structure: 1. Banner promoting a gen-media technical guide 2. H1 + credit amount 3. Eligibility 4. Credit schedule by year 5. Expert access 6. Google models 7. Gen-media guide + report 8. Customer quote
- Verbatim excerpts:
  > Turn your idea for generative media into reality with our latest technical guide.
  > Receive up to $350,000 in Cloud credits, resources to accelerate your startup journey, dedicated support and enablement, and the best of Google's open AI ecosystem.
  > Year 1: 100% up to $100,000 USD in Google Cloud credits ... For AI-first startups: 100% up to $250,000 USD in Google Cloud credits
  > This technical guide provides a blueprint for building creative and multimodal applications for everything from ad localization platforms to video editing apps.
  > Note: Third-party models are billed directly and are not covered by the program credits.
- Proof devices: credit amount, schedule transparency
- CTA(s): Apply now for the AI program
- Voice notes: The startup program page leads with generative media, which shows the ICP is explicitly gen-media.
- Borrow / avoid for Nebius: Nebius competes for the same founders. Transparent credit schedules and a gen-media technical guide are the bar.

### Entry: 12 | Compare AWS and Azure services to Google Cloud
- URL: https://cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison
- Date: last updated 2024-12-03
- Audience / funnel stage: consideration (architects evaluating a switch or multicloud)
- Structure: intro, free-credit CTA, filterable service mapping table
- Verbatim excerpts:
  > This table lists generally available Google Cloud services and maps them to similar or comparable offerings in Amazon Web Services (AWS) and Microsoft Azure.
  > New customers also get $300 in free credits to run, test, and deploy workloads.
- Proof devices: neutral mapping table (docs-as-comparison)
- CTA(s): create an account
- Voice notes: Neutral and non-combative.
- Borrow / avoid for Nebius: Borrow the neutral "service mapping" format (for example, "what you use on a hyperscaler and its Nebius equivalent") as an additive onboarding aid, not a knock-off.

### Entry: 12 | Cloud migrations made easy: a guide to migrating from AWS to Google Cloud
- URL: https://cloud.google.com/blog/products/infrastructure-modernization/aws-to-google-cloud-migration-guides
- Date: 2025-01-27
- Audience / funnel stage: consideration to decision
- Structure: 1. Empathy framing 2. Multicloud also counts as migration 3. Free-credit CTA 4. Index of guides by service family
- Verbatim excerpts:
  > More and more customers deploy their workloads on Google Cloud. But what if your workloads are sitting in another cloud?
  > And what if you don't want to migrate all your workloads? Even if you're not moving everything to Google Cloud, adopting a multicloud approach is still a migration.
  > a well-executed multicloud strategy lets you maintain flexibility, avoid vendor lock-in, and improve system resilience.
- Proof devices: depth of guide library
- CTA(s): Get started for free; guide links
- Voice notes: Soft-sell, and it reframes partial moves as legitimate.
- Borrow / avoid for Nebius: Borrow "you don't have to move everything" framing. It is exactly Nebius's additive position. Retitle it for Nebius as "add GPU capacity alongside your cloud".

### Entry: 5 | Veo 3 available for everyone in public preview (on Vertex AI)
- URL: https://cloud.google.com/blog/products/ai-machine-learning/veo-3-available-for-everyone-in-public-preview-on-vertex-ai
- Date: 2025-06-26 (editor's note later added for the Agent Platform rename)
- Audience / funnel stage: awareness to developer adoption (creative platforms, agencies)
- Structure: 1. Rename note 2. Story hook 3. Availability 4. "Why this matters" three capabilities 5. Sample prompt with video 6. Customer quotes (Freepik, LTX Studio, Pencil) 7. Guardrails + CTA
- Verbatim excerpts:
  > A great story doesn't just tell you, it shows you.
  > Veo 3 is your partner for creating near-cinematic quality generative video, moving beyond novelty to narrative-driven creation.
  > "Veo 3 is the single greatest leap forward in practically useful AI for advertising since genAI first broke into the mainstream in 2023." Will Hanschell, co-founder and CEO, Pencil
  > Veo 3 on Vertex AI is built for scalable enterprise use with crucial guardrails like safety filter controls and SynthID to ensure responsible deployment for any use case.
- Proof devices: the prompt shown verbatim with output, platform-partner quotes (Freepik, LTX Studio), watermarking
- CTA(s): Try it on Vertex AI Media Studio
- Voice notes: Storytelling register for creatives. Shows the prompt itself.
- Borrow / avoid for Nebius: Note that Google's first-party models compete with the gen-media companies Nebius serves. Nebius's neutral-infra stance ("we don't compete with our customers' models") is a legitimate contrast if stated factually.

### Entry: 5 | Introducing Veo 3.1 Lite and a new Veo upscaling capability
- URL: https://cloud.google.com/blog/products/ai-machine-learning/veo-3-1-lite-and-a-new-veo-upscaling-capability-on-vertex-ai
- Date: 2026-04-03
- Audience / funnel stage: developer adoption
- Structure: 1. One-line launch 2. Tiered model chooser (3.1 / Fast / Lite) 3. Upscaling feature 4. Get started
- Verbatim excerpts:
  > We are introducing Veo 3.1 Lite, Google's most cost-effective video model on Vertex AI.
  > Veo 3.1 Lite: This is our most cost-effective model, empowering businesses to build high-volume video applications and rapidly iterate and scale.
  > the new Veo upscaling capability allows you to enhance your videos up to 1080p and 4K, regardless of whether they were generated by Veo, another AI model, or a traditional camera.
- Proof devices: good / better / best tiering
- CTA(s): Vertex AI API; Media Studio
- Voice notes: Very short, and "choose the right model for your workload" framing.
- Borrow / avoid for Nebius: Borrow the three-tier "match the model to the workload" chooser for GPU selection guidance (for example, H200 vs B200 vs RTX PRO for video serving).

### Entry: 5 | 260 things we announced at Google Cloud Next '26 (recap)
- URL: https://cloud.google.com/blog/topics/google-cloud-next/google-cloud-next-2026-wrap-up
- Date: 2026-04-24
- Audience / funnel stage: awareness
- Structure: attendance stats, headline themes, then a numbered list of 260 announcements by area
- Verbatim excerpts:
  > Google Cloud Next '26 took place this week in Las Vegas, and the energy was incredible as we welcomed over 32,000 leaders, developers, and partners to explore the Agentic Era with us.
  > Google Cloud's AI Infrastructure offers the industry's widest variety of compute options and new innovations at every layer of the AI Hypercomputer
  > 140. Capcom worked with Google Cloud to build agents that improve the gameplay experience, freeing developers for creative work.
- Proof devices: sheer volume (260), attendance
- CTA(s): per-item links
- Voice notes: Bylined by the marketing and product-marketing VPs, so this is marketing's own scoreboard format.
- Borrow / avoid for Nebius: A numbered "everything we shipped" list works for a small company too (quarterly). Keep it tight.

## Cross-company patterns in this group

**Headline formulas**
- Tricolon imperatives: "Create without limits. Distribute without boundaries. Monetize without compromise." / "Create. Connect. Captivate." / "Build, Run, and Grow". AWS uses these heavily for M&E and Games.
- "From X to Y" subheads (Google NAB): "From manual tasks to intelligent assistants", "From static archives to active assets".
- Outcome-as-title case studies: "Reducing training time and costs by 50% using AWS Trainium with Splash Music".
- Conversational promise H1: "Ship models, we'll keep the training and inference GPUs working".
- Era framing: "the agentic era", "The era of AI experimentation is over", "most transformative shift since the move from 2D to 3D".

**Proof hierarchy (as observed, strongest first)**
1. Named customer + quantified outcome + named executive quote (Splash 54%, Lightricks 50% time-to-market, Decart 4x / 2x, WBD 50% / 80%).
2. Iconic creative showcase (Sphere Wizard of Oz; FOX preferred-provider release).
3. Analyst badges with precise axis claims (Gartner SCPS: AWS "highest on Ability to Execute", Google "furthest for completeness of vision"; Gartner AI Infrastructure; Forrester Wave; IDC MarketScape M&E; IDC ROI study).
4. Adoption and scale stats ("9 out of 10 top AI labs", "750 million gamers", "more than 100,000 organizations").
5. Spec tables and gen-over-gen multipliers.
6. Security and trust certifications for M&E (MPA best practices, TPN Gold+; Google uses these, AWS M&E page does not surface them).

**Recurring phrases**
- "at scale", "production scale", "from pilot to production", "agentic", "purpose-built", "up to X%", "without compromise", "human oversight", "human creativity, not replace it", "protect your IP", "one size doesn't fit all".

**Structural templates that repeat**
- Industry page: hero + tagline, then value-chain tabs (each with one customer video, 3 to 5 named solutions, product links), then "why us" differentiators, customer carousel, partner ecosystem, gated reports, trust/compliance block, FAQ.
- Case study: title with outcome, benefits band (3 numbers), then Challenge / Opportunity / Solution / Outcome, architecture figure, pull quote, services used.
- Event cycle: event page with "Request meeting", pre-show blog with day-by-day sessions, demo microsite (one page per demo with architecture), partner roundup, recap blog, employee LinkedIn amplification.
- Launch post: thesis on why the workload changed, bullet list of announcements, per-product sections, customer quote, NVIDIA exec quote when relevant.
- Analyst-badge post: badge + axis, verbatim analyst definition, three reasons, pivot to one product, download CTA.

**M&E-specific observations for Nebius**
- Both hyperscalers split M&E into value-chain stages (production, content/archive value, distribution/streaming, monetization/advertising, personalization). Neither industry page positions GPU compute for gen-media model builders as a solution area. That audience is served from AI-infra pages (HyperPod, Trainium, TPU) and startup programs. **This is the white space for Nebius:** an M&E page that treats "train and serve media models" as a first-class solution area.
- The gen-media model builders they showcase (Luma, TwelveLabs, Splash, Decart, Reactor, Lightricks, ElevenLabs, Freepik) are Nebius's ICP. Expect price-performance arguments from custom silicon (Trainium, TPU) against GPUs.
- Google's IP indemnification for training data and outputs, and TPN/MPA alignment, are the trust weapons in studio deals.
- Advertising and marketing is treated as a sibling vertical to M&E at both (AWS re:Invent tracks, Cadent/WPP/Omnicom stories).

**Conflicts with Nebius house style (clear, simple, powerful, evidence-led, no invented metrics, no em-dashes, additive not rip-and-replace)**
- Em-dashes are pervasive in both companies' copy. They must be normalized if any line is ever quoted.
- "Up to X%" claims without a stated baseline are the norm. Nebius should state baselines and sources.
- Unsourced industry stats (HyperPod "60-80% typical goodput", Google "cost pressures that have surged 90% since 2017"). They are tempting to copy, but Nebius must only use register-backed numbers.
- Competitive-migration stories (PONOS "migration from AWS to Google Cloud", Splash moving "2 PB of data from another cloud provider") conflict with the additive stance. The multicloud lines ("not a concession", "you don't have to move everything") are the ones to echo.
- Coined category terms ("Living Games", "agent-native", "AI Hypercomputer") work for them. Per house rules, Nebius must ground any named concept in an existing internal source rather than invent one.
- Stale proof left live (P5 page still headed "P4 instances"; AWS customer hub typos "one,000x"). The lesson is to proofread every metric and date-stamp testimonials.

**Gaps (asset types not captured for this group)**
- 14 Paid ads: not captured (the ad libraries need interactive tools).
- 16 Email / newsletter: not captured.
- 13 Docs-as-marketing: only indirectly (AI Hypercomputer tutorials list, AWS P6 "getting started" paths). No dedicated quickstart was fetched.
- 6 Benchmark post: no standalone MLPerf post was fetched. Benchmark-style numbers appear inside the Amazon Science kernel post and launch posts.
- Google's gated M&E reports were captured at the landing-page level only (the content sits behind forms).
- AWS Generative AI Accelerator page returned no content, so it is described from the case study and search snippets.
