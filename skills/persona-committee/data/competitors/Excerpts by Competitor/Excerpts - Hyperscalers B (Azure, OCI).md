---
title: Excerpts - Hyperscalers B (Azure, OCI)
created: 2026-09-28
tier: Hyperscaler
companies: [Microsoft Azure, Oracle Cloud Infrastructure (OCI)]
---

# Excerpts - Hyperscalers B (Azure, OCI)

Note: [em-dash normalized]. Where a verbatim quote contained an em-dash, it has been replaced with " -- ". Everything else inside quote blocks is copied character for character from Firecrawl markdown scrapes saved in `scratchpad/raw/hyperscaler-b/`. One LinkedIn post was read through WebFetch (Firecrawl does not support LinkedIn) and is flagged in its entry. Formatting conventions: curly apostrophes and quotes from the source are shown as straight ASCII quotes; "..." marks an omission inside a quote; " / " joins separate adjacent lines (stat tiles, kicker lines, table cells) that appear together on the page.

## Group summary

- **Microsoft Azure sells scale by association with frontier labs.** Its AI-infrastructure story is "the infrastructure used by OpenAI", told through firsts ("first at-scale production cluster", "first hyperscale cloud to power on" Vera Rubin) and big datacenter numbers (Fairwater, "planet-scale AI superfactory", 120,000 fiber miles). Proof arrives as named-lab partnerships (OpenAI, Anthropic's $30B commitment) and NVIDIA executive quotes rather than customer workloads.
- **Oracle OCI sells price-performance and "largest".** Nearly every OCI asset leads with a superlative ("largest AI supercomputer in the cloud", "up to 131,072 GPUs", "16 zettaFLOPS") or a price multiple against AWS and Azure ("2.3X", "13X", "220%"). OCI publishes more head-to-head comparison and pricing assets than anyone else in this group. Each one has a dated footnote.
- **In M&E, the two go opposite ways.** Microsoft's M&E story is almost all apps, agents and data ("orchestrated media intelligence", Copilot, Foundry, sports leagues, ad agencies) with GPUs in the background. OCI's M&E industry page is legacy SaaS (billing, ERP, set-top boxes). Its real M&E infrastructure proof sits on AI ISV and customer pages: Suno, Twelve Labs, Hedra, Luma, Inworld, Soniox, Gemelo.ai.
- **OCI owns the generative-media GPU customer roster; Azure owns the enterprise M&E logo wall.** OCI stories are short: one quote, one metric, one video (Twelve Labs "5X to 10X training efficiencies"). Azure's are long and packed with product lists (Premier League, NFL, NBA, Kantar, Dentsu, Galleri5).
- **Benchmarks are used differently.** Azure ran an *unverified* MLPerf-harness run, had Signal65 observe it, and headlined "1.1 million tokens/s", with a long legal footnote. OCI ran *verified* MLPerf Training v6.0 FLUX.1, a text-to-image benchmark it explicitly ties to "Media, advertising, e-commerce, and design teams". That is the closest thing to a generative-media benchmark in either company's marketing.
- **Egress is OCI's M&E weapon.** A dedicated M&E report ("The Egress Dilemma") argues that 4K/8K, VFX and rendering data movement creates "bill shock". It pitches OCI's 10 TB free egress and $0.0085/GB, and it explicitly promotes a multicloud "data-fluid" strategy with Azure and GCP interconnects.
- **Voice.** Azure is corporate and exec-bylined (CVP Silvia Candiani, Scott Guthrie). Its sentences are long, it favors abstract nouns ("Frontier Firm", "orchestration layer"), and every stat is paired with a responsible-AI caveat. OCI writes spec-sheet prose and comparison copy with numbered reasons. It names AWS directly and wraps everything in heavy legal and forward-looking disclaimers.
- **CTAs.** Azure: "Get started with Azure", "Start free", "Get the TEI study", "Watch the demo". OCI: "Talk to sales", "Speak to an AI expert", "Try Oracle Cloud Free Tier", "Request a bill comparison", "Estimate your costs".
- **Events.** Microsoft runs M&E thought leadership into IBC (2025 and 2026) and NAB, and a full Xbox/PlayFab program at GDC 2026. OCI shows up at IBC 2026 and NAB 2026 with streaming and broadcast-workflow sessions (MOQ, TAMS) and partner demos, not AI infrastructure.

## Microsoft Azure

### Positioning in one line (their own words, verbatim tagline + URL)
> Power groundbreaking AI innovation with optimal performance and efficiency on purpose-built AI infrastructure.

https://azure.microsoft.com/en-us/solutions/high-performance-computing/ai-infrastructure

For M&E specifically:
> Turn AI ambition into measurable business results across content creation, operations, and monetization with a trusted, interoperable platform.

https://www.microsoft.com/en-us/ai/media-entertainment

### Entry: 3 | Microsoft for media and entertainment (industry page)
- URL: https://www.microsoft.com/en-us/ai/media-entertainment
- Date: observed 2026-09-28 (cites a Forrester TEI dated December 2025)
- Audience / funnel stage: awareness to consideration (M&E business and technology execs)
- Structure: 1. Top banner to the M&E insights blog 2. Hero headline, subhead, two CTAs (video, TEI study) 3. News carousel (agentic campaigns, Copilot for media, NFL) 4. "Build on the Connected Media Platform" overview with three pillars (Create, Run and deliver, Grow revenue) 5. Three AI use cases with "Watch the demo" 6. Customer quote carousel (Premier League, LaLiga, Dentsu, Tampa Bay Buccaneers, Kantar, NBA), each with a product list 7. Partner carousel in three tabs (Adobe, Avid, Ateme, Bitmovin, MediaKind, WSC Sports, Unity...) 8. Product carousel 9. Resources (Forrester TEI, report, GitHub repo, click-through demos) 10. Next steps
- Verbatim excerpts:
  > Microsoft for media and entertainment
  > Turn AI ambition into measurable business results across content creation, operations, and monetization with a trusted, interoperable platform.
  > Bring AI into the tools and media stack your teams already run. Microsoft connects familiar tools, the broader media ecosystem, and a unified data layer with enterprise security, governance, and IP protection built in by default.
  > Accelerate ideation, pre-production, post, and asset preparation by bringing AI into creative tools and workflows teams already use, while keeping authorship, creative control, and IP protected.
  > Orchestrate localization, packaging, QC, rights, and fulfillment across tools, clouds, and partners with agentic workflows that reduce manual handoffs and improve delivery reliability.
  > "The Premier League Companion will sit on top of 300,000 articles, 30 years of match stats, and 9,000 videos -- bringing fans contextual, real-time insights powered by Microsoft's AI and cloud technologies." (Alexandra Willis, Premier League)
  > "On average, people are saving 1.8 hours per week and some people are saving up to ten hours per week." (Johanna Lloyd, Kantar)
  > Explore Forrester's TEI study to understand the projected economic impact and business value of Microsoft AI for media and entertainment organizations.
  > CTAs: "Watch the video", "Get the TEI study", "Watch the demo", "Read the story", "Try Click-Through Demos"
- Proof devices: sports and agency logo carousel, named-exec quotes each tied to a product stack, commissioned Forrester TEI, partner ecosystem (11+ ISVs per tab), GitHub repo.
- CTA(s): Get the TEI study; Watch the demo; Explore solutions.
- Voice notes: benefit-first, outcome words ("measurable", "reliably", "intelligently"). The repeated "tools teams already use" line signals that no rip-and-replace is required. Almost no infrastructure detail, and "GPU" never appears.
- Borrow / avoid for Nebius: Borrow the three-pillar lifecycle (create / deliver / monetize) and the "IP protected, creative control" reassurance. Avoid the product-list-per-quote clutter. Their gap is compute for model builders, which is exactly Nebius's lane.

### Entry: 3 | How AI is transforming media and entertainment through orchestrated intelligence (vertical thought-leadership blog)
- URL: https://www.microsoft.com/en-us/microsoft-cloud/blog/media-and-entertainment/2026/09/08/how-ai-is-transforming-media-and-entertainment-through-orchestrated-intelligence/
- Date: 2026-09-08 (IBC 2026 lead-in)
- Audience / funnel stage: awareness (M&E C-suite)
- Structure: 1. Exec byline (CVP, Worldwide Telco, Media & Entertainment) 2. Problem framed with first-party research stats (Work Trend Index) 3. Named concept "orchestrating media intelligence" 4. Three frontier use cases, each with a named customer and metric (Galleri5, Kantar, Sanoma, Premier League) 5. "An open foundation" (additive positioning) 6. "Start with one priority workflow" plus IBC invite 7. Link to companion technical blog
- Verbatim excerpts:
  > How AI is transforming media and entertainment through orchestrated intelligence
  > Media and entertainment may have more to gain from AI than almost any industry, yet it is moving more slowly. Only an estimated 10% of its workforce qualifies as Frontier Professionals, compared with 16% across industries and 28% in technology
  > At Microsoft, we call this orchestrating media intelligence: moving from isolated AI assistance to agent-led workflows that connect people, trusted data, and specialized systems across the media lifecycle.
  > Collective Artists Network's Galleri5 illustrates the potential. The company reports that its AI-native workflows can reduce movie production timelines from approximately three years to three months, accelerate time to market for television shows by 5 to 10 times, and lower movie production costs by 60 to 70% compared with traditional VFX and live-action workflows.
  > After rebuilding its Link AI creative effectiveness platform on Azure, Kantar reduced ad scoring from as long as an hour to a few minutes
  > "The old world of spending months on a handful of ads is gone. The new imperative is creating and evaluating hundreds or thousands of personalized versions quickly for different digital platforms." (Ashok Kalidas Ph.D., Chief AI Scientist, Kantar)
  > Organizations can connect context and learning without replacing every specialized system already powering their operations.
  > Bring one meaningful business challenge, and together we can explore and design a governed workflow that moves from AI experimentation to trusted, measurable impact.
- Proof devices: first-party research stats (Work Trend Index), customer-reported metrics carefully attributed ("The company reports that..."), a named customer quote, audience testing stat (Sanoma, 70%).
- CTA(s): Explore the Work Trend Index; Learn how other media companies are orchestrating; join at IBC; Read the companion technical blog.
- Voice notes: long, measured sentences. The coined concept is repeated ("orchestration", "Frontier"). Every bold claim is hedged with "reports" or "can". The close is heavy on responsible AI ("Innovation and responsibility must advance together").
- Borrow / avoid for Nebius: Borrow the "customer reports X" attribution discipline and the "start with one workflow" CTA. Also borrow the additive line "without replacing every specialized system". Avoid coined jargon ("Frontier Professionals") that Nebius has no source for.

### Entry: 7 | Inside Orchestrated Media Intelligence: The Technology Behind Connected Media Workflows
- URL: https://techcommunity.microsoft.com/blog/telecommunications-industry-blog/inside-orchestrated-media-intelligence-the-technology-behind-connected-media-wor/4553782
- Date: 2026-09-08
- Audience / funnel stage: consideration (M&E technical architects)
- Structure: 1. "What orchestration changes" 2. Four-step reference pattern (outcome, data layer, models and agents, governance) with a Southworks QC example 3. Lifecycle walkthrough (creation, delivery, audience) with named partners 4. Design principles bullet list 5. Pilot-to-production path 6. Link back to exec blog
- Verbatim excerpts:
  > The technical challenge is not to replace those systems with one monolithic platform. It is to create an orchestration layer that can carry context, policy, and learning across them.
  > Human approval remains explicit for decisions involving creative intent, rights, brand, privacy, security, or material business impact.
  > Galleri5's AI Studio, powered by Microsoft Foundry, unifies multimodal capabilities across video generation, visual effects, 3D world building, storyboarding, asset generation, shot tracking, and post-production.
  > NVIDIA accelerated computing on Microsoft Azure provides the performance required for demanding generation, rendering, and visual-effects workloads.
  > Test for reliability, quality, latency, cost, and safe failure, not only model performance.
- Proof devices: named partner examples (Southworks, Skyline, NAGRAVISION, MediaKind, Protiviti), reference architecture pattern. No metrics.
- CTA(s): read the companion exec blog.
- Voice notes: architect-to-architect. Numbered pattern and imperative design principles. This is the only place in the M&E set where GPUs ("NVIDIA accelerated computing") appear, in a single clause.
- Borrow / avoid for Nebius: Borrow the paired exec blog plus technical companion format for launches. Avoid burying compute in one clause; Nebius should lead with it.

### Entry: 9 | Microsoft at IBC 2025: Accelerating the frontier of media and entertainment with AI
- URL: https://www.microsoft.com/en-us/microsoft-cloud/blog/media-and-entertainment/2025/09/09/microsoft-at-ibc-2025-accelerating-the-frontier-of-media-and-entertainment-with-ai/
- Date: 2025-09-09
- Audience / funnel stage: awareness (IBC attendees, M&E execs)
- Structure: 1. "Frontier Firm" framing plus a stat 2. Four-bullet definition of a Frontier Firm in M&E 3. McKinsey quote 4. Customer roll call in three themed sections (workflows, creators, fan engagement), about 20 named brands 5. Partner roll call (Adobe, MediaKind/DAZN, IPV...) 6. "Join us at IBC 2025" CTA 7. Footnote on an upcoming commissioned Forrester TEI
- Verbatim excerpts:
  > We are already seeing 90% of our strategic media and entertainment customers are leveraging Microsoft and partner cloud and AI solutions to accelerate their journey toward becoming Frontier Firms.
  > WPP's T&Pm agency revolutionized creative workflows by using Microsoft Azure OpenAI and Sora to rapidly prototype and scale personalized video content
  > Pixar Animation Studios democratized high-fidelity rendering for global creators by leveraging Microsoft Azure HPC, enabling anyone -- from students to professionals -- to participate in its RenderMan® Challenge with scalable cloud compute power.
  > Dentsu implemented Microsoft Azure AI Foundry and Azure OpenAI Services to build a predictive analytics copilot that supports media insights, cutting analysis time by 80% and overall time to insight by 90%.
  > Join the movement. Join us at IBC 2025, attend sessions, check out demos, and meet with Microsoft executives who are accelerating frontier creativity with AI.
- Proof devices: sheer logo volume (NFL, NBA, Premier League, MLS, Pixar, WPP, Penguin Random House, Universal), analyst quote (McKinsey), commissioned TEI footnote, a vendor-stat claim (90%).
- CTA(s): Join us at IBC 2025; a presence document link (aka.ms/MicrosoftIBC2025).
- Voice notes: a roll call of customers, each named with a product and a verb ("revolutionized", "transformed"). Superlative-heavy verbs, few numbers.
- Borrow / avoid for Nebius: Borrow the show-anchored "customer roll call" as an IBC/NAB pre-show post. Avoid "revolutionized/transformed" verbs without metrics.

### Entry: 4 | Collective Artists Network (Galleri5): Redefining Storytelling with AI-Powered Content Creation
- URL: https://www.microsoft.com/en-in/aifirstmovers/FY26CollectiveArtistsNetwork
- Date: observed 2026-09-28 (FY26 "AI first movers" series)
- Audience / funnel stage: consideration (studios, generative-media builders)
- Structure: 1. Headline 2. Three to four paragraph narrative of what Galleri5 built on Azure AI Foundry 3. Landmark projects named 4. Founder quote
- Verbatim excerpts:
  > Redefining Storytelling with AI-Powered Content Creation
  > Galleri5's AI Studio, powered by Azure AI Foundry, integrates multi-modal pipelines for video generation, VFX, and 3D world building, enabling creators to move from concept to screen at unprecedented speed.
  > This partnership powers landmark projects such as "Mahabharat: Ek Dharmayudh" which is the world's first fully AI-generated series and "Hanuman: The Eternal", the world's first AI-generated feature film.
  > This is not just about faster production; it's about building the AI Operating System for Media and Marketing, from India to the world.
  > "At Collective Artists Network, we've always believed in building technology that amplifies human creativity, not replaces it." (Vijay Subramaniam, Founder & Group CEO)
- Proof devices: named landmark titles, "world's first" claims (customer's), founder quote. No infrastructure metrics on this page; the 3 years to 3 months figure appears in the Sept 2026 blog.
- CTA(s): none on page.
- Voice notes: grand, promotional, "world's first" repeated. Human-creativity reassurance in the quote.
- Borrow / avoid for Nebius: This is the most direct Azure competitor story for AI-native studios. Nebius should counter with GPU-level proof (throughput, time to train), which this story lacks. Avoid unverified "world's first" claims.

### Entry: 4 | Dev to Dev Q&A: How Pixel Lab tuned Azure AI to remix Coldplay's fan experience
- URL: https://www.microsoft.com/en/customers/story/23944-pixel-lab-azure-ai-foundry
- Date: 2025-05-19
- Audience / funnel stage: developer adoption
- Structure: 1. Challenge / solution / outcome summary boxes 2. Narrative 3. Artist quote (Coldplay) 4. Q&A with three developers, with pull-quotes 5. Product list, org size, country
- Verbatim excerpts:
  > Dev to Dev Q&A: How Pixel Lab tuned Azure AI to remix Coldplay's fan experience
  > "We weren't just building a tool -- we were creating an artistic collaboration between Coldplay's visuals, their music, and the fan's own input. That meant designing AI to feel like a creative partner, not just an algorithm."
  > "Using Azure Functions (Flex Consumption plan), we ensured back-end processes could handle thousands of simultaneous requests without breaking."
  > "And finally, always design for scale. Even if it starts as an experiment, think through concurrency, caching, and how your services will respond under load."
- Proof devices: celebrity brand (Coldplay), artist quote, developer quotes, product list.
- CTA(s): discover more about Pixel Lab.
- Voice notes: conversational Q&A. The developer voice is more credible than marketing voice.
- Borrow / avoid for Nebius: Borrow the "Dev to Dev Q&A" format for Nebius generative-media customers (engineers explaining the pipeline). It fits AI-native studios well.

### Entry: 5 | Microsoft Azure delivers the first large scale cluster with NVIDIA GB300 NVL72 for OpenAI workloads
- URL: https://azure.microsoft.com/en-us/blog/microsoft-azure-delivers-the-first-large-scale-cluster-with-nvidia-gb300-nvl72-for-openai-workloads/
- Date: 2025-10-09
- Audience / funnel stage: awareness (AI builders, press, investors)
- Structure: 1. Bold "first" claim with capacity number 2. NVIDIA VP quote 3. "From GB200 to GB300" spec bullets 4. "Building for AI supercomputing at scale" (rack, fabric, cooling, software) 5. "Looking ahead" with a promise of benchmarks 6. Link to NVIDIA
- Verbatim excerpts:
  > Microsoft Azure delivers the first large scale cluster with NVIDIA GB300 NVL72 for OpenAI workloads
  > Microsoft delivers the first at-scale production cluster with more than 4,600 NVIDIA GB300 NVL72, featuring NVIDIA Blackwell Ultra GPUs connected through the next-generation NVIDIA InfiniBand network.
  > The massive scale clusters with Blackwell Ultra GPUs will enable model training in weeks instead of months
  > "This co-engineered system delivers the world's first at-scale GB300 production cluster, providing the supercomputing engine needed for OpenAI to serve multitrillion-parameter models." (Ian Buck, NVIDIA)
  > Building infrastructure for frontier AI requires us to reimagine every layer of the stack -- computing, memory, networking, datacenters, cooling, and power -- as a unified system.
  > Stay tuned for more updates and performance benchmarks as Azure expands production deployment of NVIDIA GB300 NVL72 globally.
- Proof devices: "first" claim, GPU count, named frontier lab (OpenAI), NVIDIA exec quote, spec bullets (130 TB/s NVLink, 37TB fast memory, 1,440 PFLOPS FP4).
- CTA(s): Power groundbreaking AI innovation with Azure AI Infrastructure; Read more from NVIDIA.
- Voice notes: two named execs, "first" in the headline, spec bullets, promise of benchmarks later (teaser sequencing).
- Borrow / avoid for Nebius: Borrow the launch then benchmark then GA sequencing (Oct 9 launch, Nov benchmark, Nov 18 GA). Avoid "weeks instead of months" without a source.

### Entry: 6 | Breaking the Million-Token Barrier: The Technical Achievement of Azure ND GB300 v6
- URL: https://techcommunity.microsoft.com/blog/azurehighperformancecomputingblog/breaking-the-million-token-barrier-the-technical-achievement-of-azure-nd-gb300-v/4466080
- Date: November 2025
- Audience / funnel stage: consideration (ML infrastructure engineers, analysts)
- Structure: 1. Headline claim as subtitle 2. Method (Llama2 70B from MLPerf Inference v5.1, 18 VMs, one NVL72) 3. Results table (aggregate, per-node min/max/median) 4. Per-GPU comparison vs GB200 and H100 5. Third-party observer quote (Signal65) 6. Micro-benchmarks (GEMM, HBM, CPU-GPU) 7. Config table 8. "How to replicate the results" step-by-step 9. MLPerf "unverified" legal footnote
- Verbatim excerpts:
  > Azure ND GB300 v6 Virtual Machines with NVIDIA GB300 NVL72 rack-scale systems achieve unprecedented performance of 1,100,000 tokens/s on Llama2 70B Inference, beating the previous Azure ND GB200 v6 record of 865,000 tokens/s by 27%.
  > This means that Azure ND GB300 v6 VMs deliver 5× higher throughput per GPU than the previous-generation ND H100 v5
  > They concluded that this record "of over 1.1 million tokens per second on a single Azure rack is more than a benchmark record; it is a definitive proof point that the performance required for large-scale, transformative AI is now available as a reliable, efficient, and resilient utility".
  > Our benchmarks show that ND GB300 v6 achieves 2.5x more GEMM TFLOPS per GPU than the ND H100 v5.
  > Unverified MLPerf® v5.1 Inference Closed Llama 2 70B offline. Result not verified by MLCommons Association.
- Proof devices: round-number headline metric, third-party observer (Signal65), data tables, reproducibility recipe, prior-record comparison.
- CTA(s): replicate the results (docs-as-marketing).
- Voice notes: engineer-authored, number-dense, bold for key figures. It uses an MLPerf harness while disclaiming verification.
- Borrow / avoid for Nebius: Borrow the "how to replicate" section and the third-party observer. Avoid headline numbers from unverified MLPerf runs; Nebius's house style should lead with verified results only.

### Entry: 5 | Azure ND GB300 v6 now Generally Available - Hyper-optimized for Generative and Agentic AI workloads
- URL: https://techcommunity.microsoft.com/blog/azurehighperformancecomputingblog/azure-nd-gb300-v6-now-generally-available---hyper-optimized-for-generative-and-a/4469475
- Date: 2025-11-18
- Audience / funnel stage: decision (existing Azure HPC/AI customers)
- Structure: 1. GA statement recapping the Oct 9 cluster 2. Three "enables customers to" bullets 3. Benchmark recap 4. Rack spec bullets with multipliers vs GB200 5. Orchestration (CycleCloud, Slurm, Batch, AKS) 6. Learn more links
- Verbatim excerpts:
  > We have now deployed tens of thousands of GB300 GPUs for production customer workloads and expect to scale to hundreds of thousands.
  > Deploy trillion-parameter models with unprecedented throughput.
  > Up to 1,440 petaflops (PFLOPS) of FP4 Tensor Core performance. (1.5x ND GB200 v6)
  > With tools such as CycleCloud Workspace for Slurm, users can create and configure clusters without prior expertise
- Proof devices: deployment scale, generation-over-generation multipliers, benchmark recap.
- CTA(s): Learn More & Get Started.
- Voice notes: plain GA template; "unprecedented" and "unmatched" appear as filler.
- Borrow / avoid for Nebius: Borrow the "(1.5x previous gen)" inline multiplier next to each spec. Avoid filler superlatives.

### Entry: 7 | Infinite scale: The architecture behind the Azure AI superfactory
- URL: https://blogs.microsoft.com/blog/2025/11/12/infinite-scale-the-architecture-behind-the-azure-ai-superfactory/
- Date: 2025-11-12
- Audience / funnel stage: awareness (frontier labs, press, investors)
- Structure: 1. Announcement (Atlanta site) plus the coined term "AI superfactory" 2. Design thesis (flat network, fungibility) 3. Sections: density of compute, power, accelerators and networking, planet scale 4. "Putting it all together" 5. Exec bio (Scott Guthrie)
- Verbatim excerpts:
  > ...to create the world's first planet-scale AI superfactory.
  > Fairwater is a departure from the traditional cloud datacenter model and uses a single flat network that can integrate hundreds of thousands of the latest NVIDIA GB200 and GB300 GPUs into a massive supercomputer.
  > The speed of light is now a key bottleneck in our ability to tightly integrate accelerators, compute and storage with performant latency.
  > The Atlanta site was selected with resilient utility power in mind and is capable of achieving 4×9 availability at 3×9 cost.
  > Relying on a broad ethernet ecosystem and SONiC ... also helps us avoid vendor lock-in and manage cost
  > we delivered over 120,000 new fiber miles across the US last year
- Proof devices: physical scale numbers (140kW per rack, 120,000 fiber miles), engineering specifics, exec byline.
- CTA(s): find out more (link).
- Voice notes: engineering storytelling with memorable lines ("speed of light is now a key bottleneck"). Sustainability detail (closed-loop water) is included as a trust device.
- Borrow / avoid for Nebius: Borrow the one memorable physics line and the sustainability detail. Nebius cannot out-scale this, so position as additive burst and greenfield capacity alongside it, not a head-to-head on size.

### Entry: 5 | Inside the world's most powerful AI datacenter (Fairwater Wisconsin)
- URL: https://blogs.microsoft.com/blog/2025/09/18/inside-the-worlds-most-powerful-ai-datacenter/
- Date: 2025-09-18
- Audience / funnel stage: awareness (general and business press)
- Structure: 1. Wave-of-investments intro (Wisconsin, Norway, UK) 2. "What is an AI datacenter?" explainer 3. Construction stats 4. Football-team analogy for training
- Verbatim excerpts:
  > Today in Wisconsin we introduced Fairwater, our newest US AI datacenter, the largest and most sophisticated AI factory we've built yet.
  > Constructing this facility required 46.6 miles of deep foundation piles, 26.5 million pounds of structural steel, 120 miles of medium-voltage underground cable and 72.6 miles of mechanical piping.
  > In fact, it will deliver 10X the performance of the world's fastest supercomputer today
  > Think of it like a professional football team's practice. Each GPU is a player running a drill
- Proof devices: construction-material numbers, 10X superlative, analogy for lay readers.
- CTA(s): none prominent.
- Voice notes: explainer for non-technical readers. Uses analogy.
- Borrow / avoid for Nebius: Borrow tangible physical numbers for datacenter launches (Nebius has its own sites). Avoid the unsourced "10X the world's fastest supercomputer".

### Entry: 17 | Microsoft's strategic AI datacenter planning enables seamless, large-scale NVIDIA Rubin deployments
- URL: https://azure.microsoft.com/en-us/blog/microsofts-strategic-ai-datacenter-planning-enables-seamless-large-scale-nvidia-rubin-deployments/
- Date: 2026-01-05 (CES 2026)
- Audience / funnel stage: consideration (customers planning next-gen capacity)
- Structure: 1. NVIDIA launch hook (CES) 2. "Building with purpose" 3. "Proven experience" (GB200/GB300 firsts) 4. "Systems approach" 5. Rubin spec bullets with "Azure has already incorporated..."
- Verbatim excerpts:
  > Microsoft's long-range datacenter strategy was engineered for moments exactly like this, where NVIDIA's next-generation systems slot directly into infrastructure that has anticipated their power, thermal, memory, and networking requirements years ahead of the industry.
  > We unveiled the first and largest implementations of both NVIDIA GB200 NVL72 and NVIDIA GB300 NVL72 platforms
  > NVIDIA Vera Rubin Superchips will deliver 50 PF NVFP4 inference performance per chip and 3.6 EF NVFP4 per rack, a five times jump over NVIDIA GB200 NVL72 rack systems.
- Proof devices: NVIDIA roadmap riding, track record of firsts, readiness checklist.
- CTA(s): Learn more about Azure AI infrastructure.
- Voice notes: "readiness" narrative that piggybacks on the partner's launch news cycle.
- Borrow / avoid for Nebius: Borrow the "we're ready for the next NVIDIA generation" post timed to NVIDIA keynotes (CES, GTC). Only claim readiness items that can be proven.

### Entry: 9 | Microsoft at NVIDIA GTC: New solutions for Microsoft Foundry, Azure AI infrastructure and Physical AI
- URL: https://blogs.microsoft.com/blog/2026/03/16/microsoft-at-nvidia-gtc-new-solutions-for-microsoft-foundry-azure-ai-infrastructure-and-physical-ai/
- Date: 2026-03-16
- Audience / funnel stage: awareness to consideration
- Structure: 1. Partnership framing 2. "What's new at NVIDIA GTC" three bullets 3. Foundry agents section 4. Infrastructure section (Vera Rubin first) 5. Physical AI 6. "From innovation to impact" 7. Video embed
- Verbatim excerpts:
  > New Azure AI infrastructure optimized for inference-heavy, reasoning-based workloads, including the first hyperscale cloud to power on next-generation NVIDIA Vera Rubin NVL72 systems
  > In less than a year, we've deployed hundreds of thousands of liquid-cooled Grace Blackwell GPUs across our global datacenter footprint
  > Inference AI workloads are reshaping cost, performance and system design requirements.
- Proof devices: "first hyperscale cloud" qualifier, deployment count, partner video.
- CTA(s): links to Foundry Agent Service, GitHub repo.
- Voice notes: a three-bullet "what's new" summary up top is the scannable device.
- Borrow / avoid for Nebius: Borrow the three-bullet "What's new at <event>" opener. Note the careful qualifier "first hyperscale cloud", which leaves room for neoclouds like Nebius.

### Entry: 10 | Microsoft, NVIDIA and Anthropic announce strategic partnerships
- URL: https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
- Date: 2025-11-18
- Audience / funnel stage: awareness (press, investors, enterprise buyers)
- Structure: 1. Three italic kicker lines 2. Deal terms 3. Technology partnership 4. Model availability in Foundry 5. Investment amounts 6. CEO video
- Verbatim excerpts:
  > Anthropic to scale Claude on Azure / Anthropic to adopt NVIDIA architecture / NVIDIA and Microsoft to invest in Anthropic
  > Anthropic has committed to purchase $30 billion of Azure compute capacity and to contract additional compute capacity up to one gigawatt.
  > This partnership will make Claude the only frontier model available on all three of the world's most prominent cloud services.
- Proof devices: dollar commitment, gigawatt capacity, three-CEO video.
- CTA(s): watch the video.
- Voice notes: extremely short. Three kicker lines do the work.
- Borrow / avoid for Nebius: Borrow the three-kicker-line format for Nebius capacity or customer deals.

### Entry: 2 | Azure AI infrastructure (product page)
- URL: https://azure.microsoft.com/en-us/solutions/high-performance-computing/ai-infrastructure
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: 1. Hero plus "Get started with Azure" 2. Four value cards (any size, silicon to systems, reliable and secure, seamless integration) 3. Products tab (GPU VMs, networking, storage, security, management) and use-case tab by persona (model builders, solution builders, model consumers) 4. NVIDIA and AMD partnership 5. Customer quote carousel (HyperCinema, NBA, Harvey, OriGen) 6. Resources 7. Account CTA
- Verbatim excerpts:
  > Azure AI infrastructure
  > Power groundbreaking AI innovation with optimal performance and efficiency on purpose-built AI infrastructure.
  > From silicon to software, our systems-approach optimizes every layer of the technology stack -- giving you unparalleled AI performance.
  > With over 60 datacenter regions, more than any other cloud provider, Azure meets the needs of users worldwide.
  > Your data is yours, never used to train other models.
  > Build, train, and deploy AI models on the same infrastructure used by OpenAI.
  > "As a live in-person experience platform, time is our enemy. We win by combining powerful compute, efficient models, and smart creative approaches." (Conrad Blight, Chief Sales Officer, HyperCinema)
  > Pay as you go or try Azure free for up to 30 days.
- Proof devices: "used by OpenAI", region count, customer quote carousel with an M&E brand first (HyperCinema), NVIDIA/AMD partnership.
- CTA(s): Get started with Azure; Watch the video; Read the story.
- Voice notes: generic benefit copy, persona segmentation (builders vs consumers).
- Borrow / avoid for Nebius: Borrow persona tabs (model builders / solution builders / model consumers), which map well to M&E model makers vs studios. Borrow the "your data is never used to train other models" trust line if true for Nebius.

### Entry: 2 | Microsoft Foundry (product page)
- URL: https://azure.microsoft.com/en-us/products/ai-foundry
- Date: observed 2026-09-28
- Audience / funnel stage: consideration to developer adoption
- Structure: 1. Hero plus two CTAs 2. "The AI app and agent factory" tagline 3. Six tabs (Models, Agent Service, Knowledge and Tools, Observability and trust, Local and edge), each with Explore links 4. Use cases
- Verbatim excerpts:
  > Microsoft Foundry is the enterprise AI platform to build, ground, and govern AI apps and agents at scale.
  > The AI app and agent factory
  > Open by design, intelligent by default, and trusted by architecture.
  > Access over 11,000 foundational, open, reasoning, multimodal, and industry-specific models, spanning OpenAI, Anthropic, Meta, Google, xAI, Hugging Face, and frontier models including the new MAI multimodal family.
  > CTAs: "Get started with Azure", "Build with Foundry", "See Foundry in action"
- Proof devices: model count, named model providers.
- CTA(s): Build with Foundry.
- Voice notes: triadic tagline ("Open by design, intelligent by default, and trusted by architecture").
- Borrow / avoid for Nebius: A triadic tagline structure is useful for Nebius Token Factory copy. Avoid model-count arms races.

### Entry: 12 | Azure vs. AWS
- URL: https://azure.microsoft.com/en-us/pricing/azure-vs-aws/
- Date: observed 2026-09-28
- Audience / funnel stage: decision (enterprise IT evaluating clouds)
- Structure: 1. VMware migration banner 2. Hero plus "Start free" 3. "Pay less with Azure" (Windows/SQL licensing, Principled Technologies report) 4. "More than 95 percent of Fortune 500" 5. Trust / hybrid / build / future-ready blocks
- Verbatim excerpts:
  > See why organizations all over the world recognize Azure over Amazon Web Services (AWS) as the most trusted cloud for enterprise and hybrid infrastructure
  > Meet your mission-critical requirements up to 5 times faster while paying up to 93 percent less than with AWS RDS.
  > More than 95 percent of Fortune 500 companies use Azure
- Proof devices: commissioned third-party benchmark (Principled Technologies), Fortune 500 stat, compliance counts.
- CTA(s): Start free; Read the Principled Technologies report.
- Voice notes: the comparison is almost entirely about Microsoft licensing (Windows, SQL). There is no AI or GPU comparison.
- Borrow / avoid for Nebius: Azure does not publish a GPU comparison page, which leaves a gap. Nebius should avoid "vs" pages that read as displacement, in keeping with its additive stance.

### Entry: 19 | Microsoft for Startups
- URL: https://www.microsoft.com/en-us/startups
- Date: observed 2026-09-28
- Audience / funnel stage: developer adoption
- Structure: 1. Hero with credit amount bolded 2. "Get started now" 3. Startup logo wall 4. Spotlight video (D-ID) 5. Blog carousel 6. Credits guide 7. Founder videos
- Verbatim excerpts:
  > For startups ready to build fast, scale smart, and sell more
  > Access cutting-edge AI models, developer tools, and up to $150,000 in credits, backed by Microsoft's global customer network, enterprise-grade security, and privacy you can trust.
- Proof devices: credit amount, logo wall (Pinecone, Weights & Biases, BRIA), D-ID avatar spotlight (generative media).
- CTA(s): Get started now; Unlock your Microsoft startups benefits.
- Voice notes: triadic hero ("build fast, scale smart, and sell more"). "Sell more" hints at co-sell access.
- Borrow / avoid for Nebius: Borrow the "and sell more" angle (go-to-market help, not only credits) for any Nebius startup program.

### Entry: 5 | GDC 2026: Introducing Foundation Mode for PlayFab
- URL: https://developer.microsoft.com/en-us/games/articles/2026/03/gdc-2026-introducing-foundation-mode-for-playfab/
- Date: 2026-03-11
- Audience / funnel stage: developer adoption (game studios)
- Structure: 1. Headline plus one-line value 2. "Cross-platform is the new standard" problem framing 3. "What is Foundation Mode?" 4. Seven service pillars bullets 5. Three-step get started 6. GDC booth and Discord office hours 7. "Build once. Launch everywhere." close
- Verbatim excerpts:
  > Ship your game to Xbox and get cross-platform game services for all your players, on every platform, included at no cost as part of the Xbox publishing agreement.
  > Games with cross-play retain better, monetize better, and grow larger communities.
  > The question isn't whether you can afford to build cross-platform. It's whether you can afford not to.
  > No Azure subscription or payment instrument required.
  > PlayFab powers some of the largest games, serving millions of players around the world every day.
  > Build once. Launch everywhere.
- Proof devices: "no cost" offer, scale claim (millions of players), named platform list.
- CTA(s): request preview access; visit the Xbox Lobby Lounge; Discord office hours.
- Voice notes: punchy, second person, rhetorical reversal line, short closing slogan.
- Borrow / avoid for Nebius: Borrow the rhetorical reversal and short slogan close for gaming-studio copy. Note that Microsoft's gaming pitch is backend services bundled with Xbox publishing, not GPUs for game AI. Nebius can be additive here (model training and inference for game AI).

### Entry: 9 | Microsoft Game Dev at GDC 2026: Build for What's Next
- URL: https://developer.microsoft.com/en-us/games/events/gdc/2026/
- Date: GDC March 9 to 13, 2026 (observed 2026-09-28)
- Audience / funnel stage: awareness to developer adoption
- Structure: 1. Event theme headline plus paragraph 2. YouTube keynote 3. "Where You'll Find Us" (Xbox Lounge, first Xbox Dev Summit) 4. Featured content cards (Project Helix, PlayFab, multi-device) 5. Session schedule
- Verbatim excerpts:
  > GDC 2026: Build for What's Next
  > Xbox and Microsoft celebrate Game Developers Conference 2026 by sharing how we're giving developers the freedom to create and play on any device, with anyone, anywhere.
  > This year, for the first time, we are hosting the Xbox Dev Summit in West Hall Room 3001/3003, where we'll be presenting six sponsored sessions
- Proof devices: first-party studio speakers (Activision, Bethesda, Blizzard, King), 25 years of Xbox history.
- CTA(s): Learn more; sign up for newsletter (community pin).
- Voice notes: celebratory, developer-first.
- Borrow / avoid for Nebius: A GDC hub page (sessions plus booth plus content cards) is the template if Nebius shows up at GDC.

### Entry: 18 | Forrester TEI for Microsoft AI in media and entertainment (analyst usage)
- URL: https://www.microsoft.com/en-us/ai/media-entertainment (citation) and https://www.microsoft.com/en-us/microsoft-cloud/blog/media-and-entertainment/2025/09/09/microsoft-at-ibc-2025-accelerating-the-frontier-of-media-and-entertainment-with-ai/ (footnote)
- Date: study dated December 2025 (study itself not fetched)
- Audience / funnel stage: decision (business case)
- Structure: 1. Hero CTA "Get the TEI study" 2. Resources card 3. Disclosure footnote
- Verbatim excerpts:
  > New Technology: The Projected Total Economic Impact™ Of Microsoft's AI Solutions For Media And Entertainment Organizations is a Forrester Consulting New Technology Total Economic Impact study, commissioned by Microsoft, December 2025.
  > An upcoming commissioned Total Economic Impact™ study of Microsoft's Gen AI and Agentic AI Solutions for media and entertainment organizations conducted by Forrester Consulting, 2025.
- Proof devices: commissioned analyst ROI study, promoted as a hero-level CTA and teased months ahead at IBC.
- CTA(s): Get the TEI study.
- Voice notes: disclosure is explicit ("commissioned by Microsoft").
- Borrow / avoid for Nebius: A vertical-specific commissioned ROI study is a strong decision-stage asset. Nebius's equivalent third-party proof is ClusterMAX Platinum, used with the same explicit sourcing.

### Entry: 15 | Scott Guthrie LinkedIn post on Fairwater Atlanta (exec social)
- URL: https://www.linkedin.com/posts/guthriescott_excited-to-share-more-about-our-second-fairwater-activity-7394435386976006144-WUE9
- Date: November 2025 (about 10 months before observation)
- Audience / funnel stage: awareness
- Structure: 1. "Excited to share" opener 2. What it is 3. How it connects 4. What it enables 5. One-line summary
- Verbatim excerpts (read via WebFetch, which returns text through a small model; treat wording as near-verbatim):
  > Excited to share more about our second Fairwater site, part of Microsoft's next-generation Azure AI datacenter network.
  > Fairwater provides a single platform to power the entire AI lifecycle.
- Proof devices: exec voice, reuse of blog language. WebFetch reported 258 reactions and 15 comments.
- CTA(s): link to blog.
- Voice notes: the exec reposts blog language nearly unchanged.
- Borrow / avoid for Nebius: Exec social posts that echo the launch blog are standard. Nebius execs could add one personal line to lift engagement.

## Oracle Cloud Infrastructure (OCI)

### Positioning in one line (their own words, verbatim tagline + URL)
> Run the most demanding AI workloads faster, including frontier model training and inference, agentic AI, scientific computing, and recommender systems, anywhere in our distributed cloud.

https://www.oracle.com/ai-infrastructure/

Price-led companion line:
> Oracle Cloud Infrastructure charges 50% less for compute, 70% less for block storage, 80% less for networking

https://www.oracle.com/cloud/economics/

### Entry: 3 | Media & Entertainment | Industries | Oracle
- URL: https://www.oracle.com/media-entertainment/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness to consideration (M&E business operations, finance, pay-TV)
- Structure: 1. Top promo to the egress report 2. Tabbed solutions (Digital Experience, Digital Home Service, Finance Transformation, Smart Media Production Planning, Talent) with four benefit headers each 3. Demo videos 4. Seven product cards (CDP, Billing, Food and Beverage, Data Lake, IoT, Regions, ERP) 5. Premier League quote 6. Logo strip (Premier League, Stallion, Grupo Globo, Elsevier)
- Verbatim excerpts:
  > Learn how Oracle's low egress pricing transforms media and entertainment cloud strategies
  > Oracle's Smart Media Production Planning solution helps entertainment studios and broadcasters efficiently manage studio crews and the end-to-end content production journey within the media enterprise.
  > Move, build, and run all your global media workloads on a secure, high-performance environment with Oracle Cloud Regions.
  > "Oracle Cloud was the obvious choice for Premier League to be able to give fans worldwide a game-changing new experience." (Richard Masters, Premier League Chief Executive)
- Proof devices: Premier League quote, logo strip, demo videos.
- CTA(s): Read the report (PDF); Explore [product].
- Voice notes: dated SaaS copy (blockchain crew marketplace, set-top boxes). No generative AI or GPU content on the M&E page at all.
- Borrow / avoid for Nebius: OCI's M&E page does not connect to its generative-media GPU customers (Suno, Hedra, Twelve Labs). That disconnect is an opening: Nebius's M&E page should put model-maker proof front and center.

### Entry: 8 | The Egress Dilemma: A Major Cost for Media & Entertainment (report PDF)
- URL: https://www.oracle.com/a/ocom/docs/industries/media-entertainment/dilemma-major-cost-me-strategy.pdf
- Date: copyright 2025
- Audience / funnel stage: consideration (M&E CTO, CFO, post-production and streaming ops)
- Structure: 1. Title and subtitle 2. TOC 3. Market-size framing 4. "The Egress Dilemma" with five M&E data-movement pain points (file transfer, post collaboration, CDN, rendering/HPC, MAM) 5. "Unpredictable costs" (bill shock, repatriation) 6. OCI's differentiated egress pricing (free tier, rates, intra-region, FastConnect, Azure/GCP interconnect) 7. Comparative advantage (data-fluid, predictability, bursty workloads, global pricing) 8. Regional price table 9. Conclusion with four benefit bullets
- Verbatim excerpts:
  > The Egress Dilemma: A Major Cost for Media & Entertainment
  > How Oracle's Low Egress Pricing Transforms Media & Entertainment Cloud Strategies
  > M&E workflows -- from film production and animation to broadcasting and streaming services -- rely on moving massive files like 4K/8K video, uncompressed audio, and visual effects (VFX) assets.
  > These unforeseen egress charges can inflate cloud expenses, leading to "bill shock." Industry analysis suggests these fees can make up 10-15% of a company's total cloud bill.
  > High egress costs from traditional cloud providers have even prompted some media organizations to move their data back to on-premises systems, a trend known as data repatriation.
  > OCI offers a substantial 10 TB per month of free outbound data transfer per regional zone
  > For data from North America, Europe, and the UK, the rate is just $0.0085 per GB.
  > OCI's low egress costs enable a "data-fluid" cloud strategy. M&E companies can move content seamlessly between on-premises systems, OCI, and other clouds for specific tasks.
  > Studios can rapidly provision thousands of nodes for a rendering farm and then scale down immediately, paying only for the resources consumed.
- Proof devices: published price points, regional rate table, "industry analysis" stat (unsourced), market-size stat.
- CTA(s): Call +1.800.ORACLE1 or visit oracle.com.
- Voice notes: problem-agitate-solve structure written in M&E vocabulary (VFX, MAM, CDN, dailies). It never names a competitor, and the multicloud stance is explicit.
- Borrow / avoid for Nebius: This is the strongest M&E-native asset in the group. Borrow the pain-point taxonomy and the "data-fluid / multicloud hub" additive framing. Avoid unsourced stats ("Industry analysis suggests..."). Nebius must cite every figure.

### Entry: 8 | Media and Entertainment: Unlock Endless Possibilities (industry playbook PDF)
- URL: https://www.oracle.com/a/ocom/docs/oracle-industry-playbook-media-and-entertainment.pdf
- Date: copyright 2026
- Audience / funnel stage: awareness (M&E execs, SI partners)
- Structure: 1. Cover 2. Industry context 3. Four key imperatives 4. Forces shaping the industry (challenges) 5. Clickable "Vision of success" with six sections
- Verbatim excerpts:
  > Unlock Endless Possibilities
  > Incumbents quickly found themselves challenged by streaming platforms, gaming companies, and the ever-changing preferences of consumers.
  > They need technology that allows them to rein in skyrocketing content costs, maximize profits across channels, and win the battle for creative and production talent.
  > It's full 'stream' ahead for those who want to win the awards.
- Proof devices: none quantitative in the fetched portion.
- CTA(s): interactive navigation.
- Voice notes: pun-driven ("full 'stream' ahead"), generic imperatives.
- Borrow / avoid for Nebius: Avoid puns and generic imperatives. The "imperatives then challenges then vision" skeleton is fine as structure for a seller playbook.

### Entry: 4 | Suno generates beautiful songs with Oracle Cloud
- URL: https://www.oracle.com/customers/suno-ai/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration (generative-audio and music model builders)
- Structure: 1. Customer logo 2. Founder quote 3. Two-minute video 4. One-paragraph story 5. Additional resources links
- Verbatim excerpts:
  > "The primary value of partnering with Oracle is we are backed by a provider that can scale for our explosive growth. OCI Supercluster comes with all of the management bells and whistles, whether that's for users, disks, GPUs, or instances. OCI takes a tremendous amount of worry off the table." (Mikey Shulman, Founder and CEO, Suno)
  > There's a tune in your head, but you're not a musician or composer? Describe it to Suno and watch latest generative AI technology write the words, fill in the notes, and create a three-minute song
  > Now, Suno's customers don't miss a beat.
- Proof devices: founder quote, video, logo.
- CTA(s): Talk to sales.
- Voice notes: very short. Pun close ("don't miss a beat"). No metric.
- Borrow / avoid for Nebius: Borrow the quote-plus-video micro-story format for fast customer publishing. Nebius should add one verified metric where OCI has none.

### Entry: 4 | Using OCI, Twelve Labs trains video models to understand videos like humans do
- URL: https://www.oracle.com/customers/1482185690908-using-oci,-twelve-labs-trains-video-foundation-models-to-understand-videos-like-humans-do/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration (video foundation-model builders)
- Structure: 1. Logo 2. CEO quote with metric 3. Video 4. Story paragraph (problem: video training needs huge compute; solution: GPU nodes plus RDMA; result: 5X to 10X) 5. Links
- Verbatim excerpts:
  > "By training on Oracle Cloud Infrastructure, I would say we gained 5X to 10X training efficiencies, which allowed us to go to market at a faster pace than we had expected." (Jae Lee, CEO and Co-founder, Twelve Labs)
  > The unique challenge of training multimodal AI models is that they learn by watching many hours of video content, and thus require an incredible amount of compute resources.
  > Twelve Labs trains the models using Oracle Cloud Infrastructure AI Infrastructure, with performant GPU node configurations and CPU memory storage, clustered using a low-latency RDMA network.
- Proof devices: CEO-voiced metric ("I would say"), named infrastructure features.
- CTA(s): Talk to sales.
- Voice notes: the metric is hedged in the customer's own voice, which lets Oracle use a soft number.
- Borrow / avoid for Nebius: Borrow the "why this workload is compute-hungry" sentence, which educates and justifies at once. Avoid soft "I would say" metrics as headline proof.

### Entry: 4 | IN10 Media enhances streaming platform performance and reduces costs with OCI
- URL: https://www.oracle.com/customers/in10-media/
- Date: observed 2026-09-28
- Audience / funnel stage: decision (streaming and broadcast ops)
- Structure: 1. Logo 2. Exec quote with cost metric 3. Story paragraph with scale (180 million viewers) and results 4. Product links
- Verbatim excerpts:
  > "We are realizing 28 to 30 percent cost savings with Oracle compared to other cloud providers. Beyond the savings, the ease of operations has empowered our tech and DevOps teams to stay ahead of the curve."
  > After selecting Oracle Cloud Infrastructure (OCI), IN10 lowered costs by 30% and became 50% more efficient with fully automated disaster recovery
- Proof devices: cost-savings percent vs "other cloud providers", audience scale.
- CTA(s): Talk to sales.
- Voice notes: numbers first, comparison against unnamed clouds.
- Borrow / avoid for Nebius: Borrow the "numbers in the quote" pattern. Avoid "vs other cloud providers" framing that implies displacement.

### Entry: 4 | AI ISVs (customer roster page)
- URL: https://www.oracle.com/artificial-intelligence/ai-isvs/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration (AI-native companies)
- Structure: 1. Intro 2. Logo wall of 25 AI companies 3. One-paragraph card per company with a use-case headline, several with metrics
- Verbatim excerpts:
  > Oracle Cloud Infrastructure (OCI) has a broad selection of ISVs that offer AI services and capabilities to help customers accelerate the development and deployment of production-ready AI, including large language model training for generative AI applications.
  > Hedra is a leading AI video creation company enabling the fast and controllable creation of character videos. ... the company is leveraging OCI to train the industry's premier multimodal audio-to-video foundation model, Character-2.
  > Gemelo.ai creates next-generation text-to-speech, voice-to-voice, and voice cloning systems on OCI
  > Inworld uses advanced AI to build generative characters whose personalities, thoughts, memories, and behaviors are designed to mimic the deeply social nature of human interaction.
  > With OCI's high performance AI infrastructure, Together AI has provided up to a 3X performance improvement at up to 8X lower cost than competing cloud services.
  > With OCI's high-performance AI infrastructure, MosaicML has seen up to 50% faster performance and cost savings of up to 80% compared to other cloud providers.
- Proof devices: logo wall dense with generative-media companies (Suno, Luma, Hedra, Twelve Labs, Gemelo.ai, Inworld, Reka, Backflip), "up to" metrics.
- CTA(s): Learn more per company.
- Voice notes: a card per logo, each with a verb-led use-case header ("Power AI-driven gameplay for video games and immersive experiences", "Bring characters to life with AI").
- Borrow / avoid for Nebius: This is the page that most directly competes with Nebius for M&E model makers. Borrow the use-case headers by M&E sub-vertical (music, video understanding, character video, voice, game AI). Avoid "up to" metrics without a source.

### Entry: 10 | AI Innovators Worldwide Choose Oracle for AI Training and Inferencing
- URL: https://www.oracle.com/news/announcement/ai-innovators-worldwide-choose-oracle-for-ai-training-and-inferencing-2025-06-18/
- Date: 2025-06-18
- Audience / funnel stage: awareness (press, AI builders)
- Structure: 1. Headline plus subhead naming four customers 2. Framing paragraph 3. Oracle EVP quote 4. One paragraph plus CEO quote per customer (Fireworks AI, Hedra, Numenta, Soniox) 5. Resources
- Verbatim excerpts:
  > Fireworks AI, Hedra, Numenta, and Soniox experience accelerated performance and cost efficiency with Oracle Cloud Infrastructure
  > "Among AI innovators, OCI has rapidly become the destination of choice for training and inferencing needs of all sizes," said Chris Gandolfo
  > Fireworks AI uses OCI Compute bare metal instances accelerated by NVIDIA Hopper GPUs and OCI Compute with AMD MI300X GPUs to help it serve over two trillion inference tokens daily on its platform
  > "Creating expressive character videos at scale requires immense computational power and efficient multimodal processing," said Michael Lingelbach, founder and CEO, Hedra. ... "This enabled us to release our latest model, Character-3, and content creation platform, Hedra Studio, quickly and without a hitch."
  > Soniox uses OCI Compute bare metal instances accelerated by NVIDIA Hopper GPUs to train its model to seamlessly recognize and understand speech across 60 languages in real-time
- Proof devices: multi-customer roundup, CEO quotes, workload scale (two trillion tokens daily).
- CTA(s): Learn more links.
- Voice notes: the "customer cohort" press release bundles several small wins into one news item.
- Borrow / avoid for Nebius: Borrow the cohort press release ("M&E model makers choose Nebius") to turn several small logos into one news moment.

### Entry: 15 | Hedra CEO post on X thanking OCI (customer social amplification)
- URL: https://x.com/mjlbach/status/1933237678964908506
- Date: 2025-06-12
- Audience / funnel stage: awareness
- Structure: 1. Compute-need statement 2. Thanks to @Oracle OCI 3. Mission line
- Verbatim excerpts:
  > Bringing Character-3 and Hedra Studio to life at scale takes serious compute. Thanks to @Oracle OCI, we were able to launch both quickly and efficiently.
  > Our goal has always been to make high-quality content creation radically easier and seeing creators push the limits with just an image, a voice, and an idea reminds me why we're building this.
- Proof devices: customer founder voice, timed six days before Oracle's cohort press release.
- CTA(s): none.
- Voice notes: casual and grateful. Low engagement (6 likes), but it seeds third-party proof.
- Borrow / avoid for Nebius: Borrow the choreography: customer founder posts first, then the vendor press release quotes them.

### Entry: 10 | Oracle Unveils Next-Generation Oracle Cloud Infrastructure Zettascale10 Cluster for AI
- URL: https://www.oracle.com/news/announcement/ai-world-oracle-unveils-next-generation-oci-zettascale10-cluster-for-ai-2025-10-14/
- Date: 2025-10-14 (Oracle AI World)
- Audience / funnel stage: awareness (frontier labs, press, investors)
- Structure: 1. Headline plus two subheads 2. Dateline paragraph (16 zettaFLOPS, Stargate) 3. Evolution from 2024 4. Oracle EVP quote 5. OpenAI VP quote 6. NVIDIA VP quote 7. Acceleron RoCE feature bullets 8. Availability 9. Disclaimers
- Verbatim excerpts:
  > Largest AI supercomputer in the cloud delivers 10X the amount of zettaFLOPS of peak performance
  > OCI Zettascale10 connects hundreds of thousands of NVIDIA GPUs across multiple data centers to form multi-gigawatt clusters that deliver up to an unprecedented 16 zettaFLOPS of peak performance.
  > OCI Zettascale10 is the fabric underpinning the flagship supercluster built in collaboration with OpenAI in Abilene, Texas, as part of Stargate.
  > "The highly scalable custom RoCE design maximizes fabric-wide performance at gigawatt scale while keeping most of the power focused on compute." (Peter Hoeschele, OpenAI)
  > Higher reliability: Helps customers maintain the stability of AI jobs by eliminating data sharing across planes. This shifts traffic away from unstable or congested planes, which keeps training jobs running and avoids costly checkpoint restarts.
  > OCI is now taking orders for OCI Zettascale10, which will be available in the second half of next calendar year
- Proof devices: three-company quote stack (Oracle, OpenAI, NVIDIA), peak-FLOPS superlative, feature bullets framed as "Helps customers...".
- CTA(s): watch the keynote; learn more.
- Voice notes: superlative headline, "bold label: helps customers..." bullets, forward-looking disclaimer.
- Borrow / avoid for Nebius: Borrow the "Bold feature: Helps customers X by Y" bullet grammar, which ties each spec to an outcome. Avoid peak-FLOPS headlines for products a year from availability.

### Entry: 9 | OCI redefines top-level AI performance with Zettascale10 and Acceleron (Oracle AI World roundup)
- URL: https://www.oracle.com/cloud/ai-world-oci-roundup/
- Date: 2025-10-16
- Audience / funnel stage: awareness
- Structure: 1. Headline plus deck 2. Event dateline 3. Zettascale10 explained for lay readers (RDMA, RoCE glossary) 4. Acceleron section with CEO keynote quote 5. Multicloud Universal Credits 6. Wrap-up 7. Related content
- Verbatim excerpts:
  > 800,000-GPU superclusters, new high-speed Ethernet-based connection, and ultra-flexible software licensing transform OCI into the ultimate AI performance platform.
  > "Acceleron is the foundation for all our I/O security and acceleration functions," said Oracle CEO Clay Magouyrk during his keynote at AI World. "Customers will see higher peak performance with lower cost, better ease of use, and increased security."
  > "With 37 multicloud regions now live across AWS, Azure, and Google Cloud, and the coming launch of Oracle Multicloud Universal Credits, we're giving customers more choices and flexibility than ever"
- Proof devices: keynote quotes, GPU counts, multicloud region count.
- CTA(s): View more Oracle Connect articles.
- Voice notes: an in-house "journalism" format (Oracle Connect) that explains jargon inline.
- Borrow / avoid for Nebius: Borrow the event-roundup article that explains networking jargon for business readers.

### Entry: 2 | AI infrastructure | Oracle (product page)
- URL: https://www.oracle.com/ai-infrastructure/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: 1. Hero plus "Speak to an AI expert" 2. GB200 racks video 3. Resource cards (webinar, blog, ebook, ESG analyst report) 4. NVIDIA co-innovation 5. "Why run on OCI" (performance and value, HPC storage, sovereign AI) 6. Supercluster scale stat 7. Customer quote carousel (Cognition, Cohere, floLIVE, Veritone) 8. Tabbed compute / networking / storage specs 9. News and blogs 10. Use cases 11. Logo wall (Palantir, Stanford, Databricks, Suno, Inworld...)
- Verbatim excerpts:
  > Use Oracle Cloud Infrastructure (OCI) Supercluster for up to 131,072 GPUs for performance at zettascale.
  > Boost AI training with OCI's unique GPU bare metal instances and ultrafast RDMA cluster networking that reduce latency to as little as 2.5 microseconds. Get up to 220% better pricing on GPU VMs than with other cloud providers.
  > Up to 131,072 GPUs, 8X more scalability
  > "OCI provides the best supercomputing on the face of the planet, plus the database that dramatically improves accuracy and provides an intuitive way to search and understand our models." (Cohere)
  > You don't pay extra for RDMA capability, block storage, or network bandwidth, and the first 10 TB of egress is free.
  > Among major cloud providers, OCI offers the highest capacity of high performance local NVMe storage for more frequent checkpointing during training runs, resulting in faster recovery from failures.
- Proof devices: max-GPU stat, latency in microseconds, "220% better pricing", analyst report (Enterprise Strategy Group on MI300X), customer quotes, logo wall.
- CTA(s): Speak to an AI expert; Access the webinar; Read the blog.
- Voice notes: spec-sheet prose, superlatives with qualifiers ("Among major cloud providers").
- Borrow / avoid for Nebius: Borrow the "You don't pay extra for..." inclusions line, a clear buyer benefit. Borrow tying NVMe to checkpoint recovery (spec to outcome).

### Entry: 2 | GPU Instances | Oracle
- URL: https://www.oracle.com/cloud/compute/gpu/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration to decision
- Structure: 1. Hero plus "Talk with a GPU expert" 2. Customer video (Evidium) 3. Announcement cards 4. Four stat tiles (Scalability, Performance, Value, Choice) with footnotes 5. Try-before-you-buy MI300X 6. Tabs (workload acceleration, value, instance choice, software, sovereign AI) 7. MLPerf chart 8. Pricing comparison section
- Verbatim excerpts:
  > Scalability 131,072 Maximum number of GPUs in an OCI Supercluster / Performance 3,200 Up to 3,200 Gb/sec of RDMA cluster network bandwidth / Value 220% GPUs for other CSPs can be up to 220% more expensive / Choice VM/BM
  > 3. Based on on-demand pricing as of June 5, 2024.
  > OCI is the only major cloud provider to offer bare metal instances with NVIDIA and AMD GPUs for high performance that's free of virtualization overhead.
  > OCI offers AMD Instinct MI300X GPUs with 192 GB of memory at a competitive price of $6 per GPU-hour.
  > Sign up for the new try-before-you-buy program for OCI Compute with AMD Instinct MI300X GPUs.
- Proof devices: four-tile stat band with footnoted sources and dates, published per-GPU-hour price, MLPerf chart.
- CTA(s): Talk with a GPU expert; Sign up today (try-before-you-buy).
- Voice notes: stat tiles labeled by buyer value (Scalability, Performance, Value, Choice).
- Borrow / avoid for Nebius: Borrow the four-tile band where each tile has a value label, a number and a footnote. Note that the price comparison is dated June 2024, so OCI keeps stale comparisons live. Nebius should date and refresh.

### Entry: 12 | Oracle Cloud vs. AWS
- URL: https://www.oracle.com/cloud/oci-vs-aws/
- Date: comparisons dated June 11, 2024 (observed 2026-09-28)
- Audience / funnel stage: decision
- Structure: 1. Hero plus "Try Oracle Cloud Free Tier" 2. "OCI charges less" with six numbered reasons 3. Multicloud partnership link 4. Sovereignty, government, national security vs AWS 5. Distributed cloud deployment options vs AWS Outposts / Local Zones 6. VMware 7. Compute without lock-in 8. Bare metal 9. Support included 10. SLA tabs (availability, manageability, performance) 11. Footnote date
- Verbatim excerpts:
  > Oracle Cloud Infrastructure's distributed cloud is built for mission-critical enterprise workloads, with all services available in public, sovereign, and on-premises deployments at a lower price.
  > For a typical 4 vCPU AMD-based virtual machine with 16 GB of memory (m6a.xlarge), AWS charges more than 2X as much in its cheapest US region.
  > For 50 TB of data egress from a US region in one month, AWS charges almost 13X as much as OCI.
  > In addition, OCI includes the first 10 TB of data egress using the public internet per month at no additional charge. AWS only includes 100 GB, which is 1% of what OCI provides.
  > We're the first cloud vendor to guarantee performance, so you can rely on our infrastructure for enterprise applications.
  > AWS doesn't offer a financially backed performance SLA
  > * All comparisons were performed on June 11, 2024.
- Proof devices: numbered reasons, specific SKU-to-SKU comparisons, multiples, SLA contrasts, dated footnote.
- CTA(s): Try Oracle Cloud Free Tier; Talk to sales.
- Voice notes: direct, names the competitor in every section, "AWS doesn't..." sentences. Fact-dense.
- Borrow / avoid for Nebius: Borrow the SKU-specific, dated, footnoted comparison method. Avoid the "AWS doesn't" attack voice; it conflicts with Nebius's additive, multi-cloud-by-default stance.

### Entry: 12 | Cloud Economics | Oracle
- URL: https://www.oracle.com/cloud/economics/
- Date: prices as of December 6, 2024 (observed 2026-09-28)
- Audience / funnel stage: decision (FinOps, CFO)
- Structure: 1. Bold price-delta headline 2. Nine value cards (lower-priced infra, data-friendly network, global pricing, support included, Support Rewards, BYOL, migration help, right-sized compute) 3. "Save significantly" stat band with methodology 4. Cost Estimator CTA 5. Compute cost comparison (57% less than AWS / Azure, 51% less than GCP) 6. Regional bar charts for VM, GPU (A10), bare metal (A100)
- Verbatim excerpts:
  > Oracle Cloud Infrastructure charges 50% less for compute, 70% less for block storage, 80% less for networking
  > Even with complicated and overlapping discount programs, other clouds are still more expensive than regular OCI pricing.
  > Instead of holding your data hostage with exorbitant egress fees, OCI offers 10 TB of free data egress every month and up to 10X lower network charges than other providers. Move your data wherever you want.
  > 57% Less than AWS m6a.xlarge / 57% Less than Azure D4as v5 / 51% Less than Google Cloud n2d-standard-4
  > The graph shows the cost of running a preconfigured virtual machine with an NVIDIA A10 GPU for an entire month. OCI charges the same in all regions, whereas other cloud providers charge a varying amount depending on the region.
- Proof devices: three-number headline, methodology captions under every stat, regional bar charts, Cost Estimator.
- CTA(s): Try Oracle Cloud; Estimate your costs; Learn how you can save up to 72% in annual costs (PDF).
- Voice notes: pugnacious ("holding your data hostage"), numbers everywhere, and the methodology is always present.
- Borrow / avoid for Nebius: Borrow the methodology caption under each stat. Avoid the "hostage" rhetoric.

### Entry: 11 | OCI Pricing
- URL: https://www.oracle.com/cloud/pricing/
- Date: pricing as of December 5, 2024 (observed 2026-09-28)
- Audience / funnel stage: decision
- Structure: 1. Hero "Simple and competitive, by default" 2. Cost Estimator 3. Four pricing principles 4. Comparison table (OCI $ vs AWS/Azure/GCP multiples) 5. Customer bill-comparison CTA 6. Universal Credits, support, FinOps tools, egress, global pricing detail
- Verbatim excerpts:
  > Simple and competitive, by default
  > Oracle Cloud Infrastructure (OCI) offers a customer-friendly approach to saving money in the cloud without requiring a negotiated contract or navigating multiple discount programs.
  > | Public bandwidth transferred out (50 TB, monthly) | $340 | 13X | 10X | 10X |
  > Compare your current cloud bill with what you would pay on OCI.
  > OCI customers run web conferences, operate distribution networks, host online games, stream high-quality video, and provide virtual desktops
- Proof devices: dollar anchor for OCI, multiples for competitors, dated table, bill-comparison offer.
- CTA(s): Estimate your costs; Request a bill comparison.
- Voice notes: shows OCI's absolute dollar figure and only multiples for competitors, which makes the gap look bigger.
- Borrow / avoid for Nebius: Borrow "Request a bill comparison" as a low-friction decision CTA for M&E buyers with burst workloads. Note the egress copy names gaming and video explicitly.

### Entry: 6 | Predictable AI Training at Scale: First FLUX.1 MLPerf on OCI's 512 AMD Instinct GPUs
- URL: https://blogs.oracle.com/ai-and-datascience/predictable-ai-training-at-scale
- Date: 2026-06-25 (dated June 16, 2026 inside), co-published with AMD
- Audience / funnel stage: consideration (image/video model trainers, ML infra)
- Structure: 1. Summary box with headline result 2. Highlights bullets 3. "Why text-to-image training matters" (M&E and advertising framing) 4. Two exec quotes (Oracle GVP, AMD CVP) 5. Platform spec table 6. Results with run-to-run spread 7. Inside the benchmark 8. "How we did it" optimization sections, each with a "Key takeaway"
- Verbatim excerpts:
  > Oracle Cloud Infrastructure (OCI) has achieved the first MLPerf® Training FLUX.1 results on AMD Instinct MI300X GPUs1 -- training a modern text-to-image diffusion transformer across 64 OCI bare metal BM.GPU.MI300X.8 nodes, 512 GPUs in total, with a verified time-to-train of 74.44 minutes and every submitted run converging to the benchmark's quality target.
  > Repeatable at scale: all ten runs reached the 0.586 validation-loss quality target, within a 5.53-minute spread -- run-to-run variation under 8% across 512 GPUs.
  > Text-to-image generation has moved from novelty to production workloads. Media, advertising, e-commerce, and design teams now train and fine-tune diffusion models on proprietary data.
  > That consistency is the real story for production teams: ten runs, ten convergences, all within a five-and-a-half-minute window.
  > The same OCI Supercluster architecture scales to 16,384 AMD Instinct MI300X GPUs, so the 512-GPU footprint used here is an operating point, not a ceiling.
  > Key takeaway: the measured loop spends its time on the diffusion transformer, optimizer, and collectives -- not on input preprocessing.
- Proof devices: verified MLPerf result with entry ID, variance data (not just best run), vendor co-publication, exec quotes.
- CTA(s): none explicit beyond related links.
- Voice notes: excellent engineering marketing. It leads with predictability rather than raw speed, uses "Key takeaway" callouts and ends lines with short rhythm ("ten runs, ten convergences").
- Borrow / avoid for Nebius: This is the most borrowable asset in the group for M&E. Borrow: verified-only benchmark, a workload chosen for media (diffusion), reporting of variance and repeatability, and "Key takeaway" callouts. Nebius should consider an equivalent FLUX.1 or video-model submission.

### Entry: 6 | OCI's MLPerf Inference 5.0 benchmark results showcase exceptional performance
- URL: https://blogs.oracle.com/cloud-infrastructure/mlperf-inference-5-exceptional-performance
- Date: 2025-08-19
- Audience / funnel stage: consideration
- Structure: 1. Intro to MLPerf 2. Benchmarks table 3. "OCI offers a range of GPU accelerators" 4. Instance spec 5. Results
- Verbatim excerpts:
  > MLPerf is the most recognized industry-standard benchmark for evaluating ML system performance. It also provides independent, apples to apples comparison against competitors.
  > Not all workloads are the same and the use of the premium GPU accelerators should be based on the specific use case.
- Proof devices: MLPerf framing, benchmark table.
- CTA(s): links to AI Infrastructure page and docs.
- Voice notes: standard results post, less narrative than the FLUX.1 post.
- Borrow / avoid for Nebius: The "right GPU for the use case" line is a useful consultative stance.

### Entry: 18 | Oracle Recognized as a Leader in the 2025 Gartner Magic Quadrant for Strategic Cloud Platform Services
- URL: https://www.oracle.com/news/announcement/oracle-recognized-as-a-leader-in-the-2025-gartner-magic-quadrant-for-strategic-cloud-platform-services-2025-08-08/
- Date: 2025-08-08
- Audience / funnel stage: consideration to decision (enterprise buyers)
- Structure: 1. Headline plus subhead claim 2. "Third consecutive year" plus report link 3. President quote 4. Distributed cloud, multicloud and AI sections 5. Gartner disclaimer
- Verbatim excerpts:
  > OCI is the only hyperscaler capable of delivering 200+ AI and cloud services at the edge, in a customer's data center, across clouds, or in the public cloud
  > For the third consecutive year, Oracle has been named a Leader in the Gartner® Magic Quadrant™ for Strategic Cloud Platform Services. A complimentary copy of the report is available here.
  > "we believe our recognition as a Leader in this Magic Quadrant is a testament to the strength of our distributed cloud strategy and industry-leading AI infrastructure," said Clay Magouyrk
  > Gartner does not endorse any vendor, product or service depicted in its research publications
- Proof devices: analyst badge, streak ("third consecutive year"), free report copy, full disclaimer.
- CTA(s): complimentary copy of the report.
- Voice notes: the analyst recognition is used as a hook for the whole product narrative.
- Borrow / avoid for Nebius: This is the exact template for ClusterMAX Platinum: badge, streak or first, free report link, exec quote, disclaimer. Use only the quote-safe ClusterMAX language.

### Entry: 17 | Accelerate AI Anywhere with Oracle Cloud and NVIDIA (partner page)
- URL: https://www.oracle.com/cloud/nvidia/
- Date: observed 2026-09-28
- Audience / funnel stage: consideration to developer adoption
- Structure: 1. Hero plus "Connect with an Oracle AI/ML expert" 2. Video 3. News cards (NVIDIA AI Enterprise in console, Stanford, GB200 racks live) 4. Hands-on labs and learning paths (Triton, NIM on OKE, RAG) 5. NVIDIA AI Enterprise by stage (data prep, training, RAG, inference)
- Verbatim excerpts:
  > Maximize performance, scale, and cost efficiency with the broadest set of deployment options -- only with Oracle Cloud Infrastructure (OCI) and NVIDIA.
  > NVIDIA AI Enterprise is available natively through the Oracle Cloud Infrastructure Console, enabling customers to easily access more than 160 AI tools for training and inference.
  > Oracle has stood up and optimized the first wave of liquid-cooled NVIDIA GB200 NVL72 racks. These racks are live and available now from NVIDIA DGX Cloud and OCI.
- Proof devices: NVIDIA co-branding, hands-on labs (docs-as-marketing), DGX Cloud association.
- CTA(s): Connect with an Oracle AI/ML expert; hands-on labs.
- Voice notes: partner page that doubles as a lab catalog.
- Borrow / avoid for Nebius: Borrow the "labs and learning paths by lifecycle stage" layout for a Nebius plus NVIDIA page.

### Entry: 8 | Accelerating AI Workloads with OCI Supercluster (PDF)
- URL: https://www.oracle.com/a/ocom/docs/cloud/accelerate-ai-with-oci-supercluster.pdf
- Date: observed 2026-09-28 (references 2025 launches)
- Audience / funnel stage: consideration
- Structure: 1. Title plus subtitle 2. "A history of AI infrastructure innovation" timeline (2008 Exadata RDMA, 2016 bare metal, 2023 Supercluster, 2024/2025 storage) 3. "Innovating with OCI Supercluster" with generational multipliers
- Verbatim excerpts:
  > Oracle's AI infrastructure is scalable, performant, and deployable anywhere
  > OCI Supercluster, launched in 2023, delivers one of the highest performance and lowest-cost GPU clusters in the world.
  > They provide up to 30X improvement in AI inference performance and 4X in AI training performance compared to previous-generation OCI Supercluster with NVIDIA H100 Tensor Core GPUs.
- Proof devices: heritage timeline, generation multipliers.
- CTA(s): none in fetched portion.
- Voice notes: heritage framing ("long been a leader").
- Borrow / avoid for Nebius: The heritage timeline is useful for Nebius's engineering lineage story. Avoid NVIDIA-generation multipliers presented as provider achievements.

### Entry: 9 | IBC 2026: Oracle to Showcase Cloud Media Workflows (third-party event coverage)
- URL: https://www.sportsvideo.org/2026/08/13/ibc-2026-oracle-to-showcase-cloud-media-workflows/
- Date: 2026-08-13
- Audience / funnel stage: awareness (broadcast and streaming engineers)
- Structure: 1. Booth location 2. Workflow themes 3. Executive event 4. Two speaking sessions with titles
- Verbatim excerpts:
  > Oracle Cloud Infrastructure (OCI) will exhibit at IBC2026 (Hall 5, Booth 5.A21, September 11–14, Amsterdam), demonstrating cloud-based workflows across low-latency streaming, time-addressable media, IP-based broadcast distribution, software-defined production, and content distribution.
  > "Stop Copying Media: TAMS for Open, AI-Ready Media Workflows"
  > "Beyond Broadcast: MOQ for Live Delivery"
- Proof devices: partner co-presentations (Norsk, Bitmovin report, Netskrt), standards-based session titles.
- CTA(s): visit the booth.
- Voice notes: engineering-standards vocabulary (TAMS, MOQ), placed through trade press.
- Borrow / avoid for Nebius: OCI's IBC presence is about streaming and broadcast plumbing, not generative AI. Nebius can own the "AI model training and inference for media" slot at IBC and NAB. Borrow the provocative session title pattern ("Stop Copying Media").

### Entry: 19 | Cloud Infrastructure for Startups (Oracle)
- URL: https://www.oracle.com/cloud/oracle-for-startups/
- Date: observed 2026-09-28
- Audience / funnel stage: developer adoption
- Structure: 1. Hero 2. Three start cards (Free Tier, Developer Center, cost advantage) 3. Startup logos 4. Reference architectures
- Verbatim excerpts:
  > Startups use Oracle Cloud Infrastructure (OCI) to build cloud native, scalable, high-performing, and highly available applications using every modern language, framework, and cloud service they expect from a leading cloud platform.
  > Explore cost calculators, third-party analyst reviews, and detailed cost comparisons between OCI and other cloud platforms.
- Proof devices: reference architectures per startup, small logos.
- CTA(s): Check out Free Tier; Start developing today; Discover OCI's low costs.
- Voice notes: generic. No credit amount is stated on the page (Microsoft states $150,000).
- Borrow / avoid for Nebius: The reference-architecture-per-startup idea is good for M&E startups. OCI's startup page is weak compared with its AI ISV page.

## Cross-company patterns in this group

**Headline formulas**
- "First / largest + capacity number + frontier lab": "first at-scale production cluster with more than 4,600 NVIDIA GB300 NVL72... for OpenAI" (Azure); "Largest AI supercomputer in the cloud... Stargate" (OCI).
- "Round-number benchmark as the headline": "Breaking the Million-Token Barrier" (Azure).
- "Price delta triplet": "50% less for compute, 70% less for block storage, 80% less for networking" (OCI).
- "Verb + outcome + qualifier" for industry pages: "Turn AI ambition into measurable business results across..." (Microsoft M&E).
- "Coined concept" for thought leadership: "orchestrated media intelligence", "Frontier Firm", "AI superfactory" (Microsoft).

**Proof hierarchy observed**
1. Frontier-lab association (OpenAI, Anthropic, Stargate), used by both as the top proof.
2. NVIDIA executive quote (Ian Buck appears in both Azure GB300 and OCI Zettascale10 launches).
3. Capacity and physical numbers (GPUs deployed, zettaFLOPS, fiber miles, gigawatts).
4. Benchmarks: Azure uses unverified MLPerf with a third-party observer (Signal65); OCI uses verified MLPerf (FLUX.1 entry 6.0-0032).
5. Analyst badges: Gartner MQ (OCI press release), commissioned Forrester TEI (Microsoft M&E), Principled Technologies and ESG (commissioned benchmarks).
6. Customer quotes: OCI puts metrics in the customer's mouth ("5X to 10X", "28 to 30 percent"); Microsoft attributes metrics carefully ("The company reports that...").

**Recurring phrases**
- "purpose-built", "at scale", "unprecedented", "frontier", "from silicon to systems", "every layer of the stack" (Azure).
- "up to", "industry-leading", "the only major cloud provider", "consistently lower", "10 TB free egress", "distributed cloud", "sovereign" (OCI).

**Structural templates that repeat**
- Azure launch arc: announcement blog (exec plus NVIDIA quote) then engineering benchmark post with "how to replicate" then GA post then exec LinkedIn echo. Three weeks from end to end.
- OCI customer micro-story: logo, one quote, one video, one paragraph, product links, "Talk to sales".
- OCI cohort press release: four customers, four CEO quotes, one EVP quote. Customer founders often post first on X.
- Stat band with footnotes (OCI GPU page): value label, big number, one-line caption, dated footnote.
- Microsoft vertical pair: exec thought-leadership blog plus companion technical blog, published the same day and timed to IBC.

**M&E-specific observations**
- Microsoft's M&E marketing is dominated by sports leagues and agencies (Premier League, NFL, NBA, LaLiga, Kantar, Dentsu, WPP). Its generative-media proof is Galleri5 (Foundry, AI-native film) and Pixel Lab/Coldplay. GPUs appear only as "NVIDIA accelerated computing on Microsoft Azure" in one clause.
- OCI's generative-media GPU roster is the deepest of any hyperscaler seen here (Suno, Twelve Labs, Hedra, Luma, Gemelo.ai, Inworld, Soniox, Reka, Backflip). It lives on AI ISV and press pages and is not linked from OCI's M&E industry page. OCI's M&E-native argument is egress and burst rendering economics.
- Gaming: Microsoft markets backend services (PlayFab Foundation Mode) bundled with Xbox publishing and has a full GDC hub. OCI surfaces gaming only through Inworld ("AI-driven gameplay") and egress copy ("host online games").
- Events: Microsoft (IBC 2025 and 2026, NAB 2026, GDC 2026) runs exec-led narratives. OCI (IBC 2026, NAB 2026) runs broadcast-standards sessions and partner demos.

**Conflicts with Nebius house style (clear, simple, powerful, evidence-led, no invented metrics, no em-dashes, additive not rip-and-replace)**
- Em-dashes are pervasive in both companies' copy. Nebius copy must not mirror their punctuation.
- Unsourced or soft metrics: "Industry analysis suggests these fees can make up 10-15%" (OCI egress report), "10X the performance of the world's fastest supercomputer" (Azure Fairwater), "I would say we gained 5X to 10X" (Twelve Labs). Nebius must tie every figure to the evidence register.
- Unverified benchmark headlines: Azure's 1.1M tokens/s is explicitly "not verified by MLCommons". Nebius should headline only verified results.
- Stale comparisons: OCI's price and GPU comparisons are dated June 2024 and December 2024 but still live in September 2026. Nebius comparisons need a date and a refresh cadence.
- Displacement voice: OCI's "AWS doesn't..." and "holding your data hostage" are rip-and-replace rhetoric. The additive pattern worth copying is Microsoft's "without replacing every specialized system" and OCI's own "data-fluid" multicloud-hub framing in the egress report.
- Coined jargon without grounding ("Frontier Professionals", "AI superfactory", "orchestrated media intelligence"): Nebius should not invent terminology. It should use named concepts from its own messaging framework.
- Superlative stacking ("unprecedented", "unmatched", "ultimate AI performance platform"): replace with a sourced number or the ClusterMAX Platinum rating.
