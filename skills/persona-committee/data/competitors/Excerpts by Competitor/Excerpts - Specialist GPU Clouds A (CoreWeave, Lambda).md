---
title: Excerpts - Specialist GPU Clouds A
created: 2026-09-28
tier: Specialist GPU cloud
companies: [CoreWeave, Lambda]
---

# Excerpts - Specialist GPU Clouds A

[em-dash normalized] Any em-dash inside a verbatim quote has been replaced with " -- ". Everything else inside quote blocks is copied from fetched pages; curly quotes and apostrophes were normalized to straight ones, and " ... " marks an omission within a quote. Raw scrapes live in the session scratchpad under `raw/specialist-a/`.

Fetch method note: most pages were pulled with curl and a local HTML-to-text converter (Firecrawl was rate-limited by parallel agents). A few early pages came through `firecrawl scrape`. Items marked "(not fetched, from search snippet)" were not opened.

## Group summary

- **CoreWeave sells "platform, not GPUs."** The tagline is "The Essential Cloud for AI™" (it said "the AI Hyperscaler™" as late as June 2025). Nearly every asset argues that performance comes from the whole stack (Mission Control, SUNK, CKS, W&B), not the silicon. The clearest statement is the Sept 2026 exec blog "An AI Cloud Platform Requires More Than Renting GPUs": "One is a commodity. The other is a platform."
- **CoreWeave stacks third-party proof in a fixed order.** Every press release ends with the same proof paragraph: ClusterMAX Platinum, then MLPerf records, then the Artificial Analysis #1 ranking. Beyond those it adds a Gartner MQ Visionary page, a commissioned Signal65 TCO report ("Up to 47% lower total cost over 3 years") and SemiAnalysis quotes placed on product pages (the SUNK page quotes Dylan Patel). A site-wide banner reads "Three-time Platinum. Still the only one."
- **CoreWeave's ClusterMAX copy never names Nebius.** The Sept 2026 blog says "Only two providers earned Platinum" and then pivots straight to "the only cloud provider to achieve Platinum in all three." So "the only" survives by shifting to "three consecutive." That is the counter-positioning Nebius has to plan around.
- **CoreWeave is the only company in this group that runs a real M&E motion.** It has a named Head of Product for M&E, the Conductor rendering product (bought in 2023), a 2026 Lumiere award, NAB and SIGGRAPH presence, and memberships in MovieLabs, ASWF, TPN and SVG. It has also landed gen-media logos: Runway (Dec 2025), Anam avatars (Jul 2026), NovelAI and Odyssey quotes on the homepage. The M&E item in its nav goes to conductortech.com, not a coreweave.com page. Conductor still runs on GCP and AWS as well ("Partnered with GCP, AWS"), so the M&E offer is multi-cloud by design.
- **Lambda sells ambition and flexibility.** The tagline is "The Superintelligence Cloud." Headlines are short and declarative ("Your supercomputer. Your rules."). The mission line is "One person, one GPU," and every page closes with the CTA "Join the race to superintelligence." Lambda shows prices publicly per GPU-hour, far more than CoreWeave does.
- **Lambda's gen-media proof is customer stories built on flexibility, not benchmarks.** Pika, Meshy and fal (video, 3D and image generation) all tell the same story: short contracts, week-to-week clusters, Slack support, faster R&D. The Pika story is openly additive: Pika "works with several cloud providers" and wanted "an additional partner to help them fill gaps beyond their multi-year contracts."
- **Both companies use MLPerf, framed differently.** CoreWeave claims scale records ("8,192 GPUs," "2.02 minutes"). Lambda goes for firsts in a category, with methodology tables ("first agentic workload on datacenter hardware," "Only 8× B200 + Qwen3 VL submission"). Lambda does not use ClusterMAX in its marketing (it is Silver in 3.0).
- **Voice.** CoreWeave writes in a corporate-confident enterprise register. It relies on trademarks (Mission Control™, ClusterMAX™, LOTA™), coined categories ("operating standard," "AI loop," "goodput") and footnoted metrics. Lambda is shorter, more hacker and founder in tone ("How the hell are we going to train this"), and more willing to publish raw numbers and research papers.
- **CTAs.** CoreWeave uses consultative, gated CTAs: "Talk to an expert," "Apply now" (ARENA), "Download solution brief," "Request a CoreWeave Mission Control Review." Lambda uses two CTAs everywhere: self-serve "Launch GPU instance" plus "Talk to our team."
- **Investor language bleeds into marketing for both.** CoreWeave publishes Nasdaq-ticker press releases and an exec blog written for "the investors financing the AI buildout." Lambda publishes debt financing releases on its product blog ("AI infrastructure has arrived as an investable asset class").

## CoreWeave

### Positioning in one line (their own words, verbatim tagline + URL)

> The Essential Cloud for AI™

> The force multiplier for AI. Trusted by the world's leading AI pioneers.

URL: https://www.coreweave.com/ (observed 2026-09-28). Boilerplate: "CoreWeave is The Essential Cloud for AI™. Built for pioneers by pioneers, CoreWeave delivers a platform of technology, tools, and teams that enables innovators to move at the pace of innovation, building and scaling AI with confidence." Prior tagline, June 2025: "CoreWeave (Nasdaq: CRWV), the AI Hyperscaler™".

### Entry: 1 | CoreWeave homepage
- URL: https://www.coreweave.com/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness, consideration
- Structure: 1. Site-wide announcement bar (ClusterMAX) 2. Mega-nav with promo tiles in every dropdown (ClusterMAX, 0EM migration, whitepaper, MLPerf report, ARENA, Mission Control, Signal65 TCO) 3. Event bar "Fully Connected 26" 4. Hero headline + subhead + 2 CTAs 5. Carousel of three tiles (Gartner, NVIDIA blog series, webinar) 6. Event block 7. "World's #1 AI cloud platform" paragraph 8. Gartner MQ block 9. Logo bar 10. Six service cards 11. Three stat pillars (10x, 96%, 50%) 12. Customer video spotlights (OpenAI, Mistral, IBM) 13. Virtual summit 14. News 15. Five customer quotes 16. F1 sponsorship 17. "Ready for Anything" brand line 18. Newsletter
- Verbatim excerpts:
  > Three-time Platinum. Still the only one. CoreWeave earns SemiAnalysis' highest ClusterMAX™ rating for the third consecutive time.
  > CoreWeave Cloud: The Essential Cloud for AI
  > The world's #1 AI cloud platform, purpose-built for what's next
  > Get your next big breakthrough to market faster with CoreWeave.
  > 10x Faster inference spin-up times / 96% Cluster goodput / 50% Fewer interruptions per day
  > Cut AI cloud TCO up to 47%
  > "CoreWeave's deployment architecture enables us to scale up extremely fast when there is more demand. We are able to serve requests 3x faster after migrating to CoreWeave, leading to a much better user experience while saving 75% in cloud costs. For the users, this means the generation speeds will never slow down, even when there is peak load." (Eren Doğan, CEO, NovelAI)
  > "Within 30 seconds of a user opening a link to the McDonald's Odyssey space, they each had their own secure, unique, beautiful, high-resolution, 60 frames-per-second Unreal Engine-powered experience. ... To be clear -- this is not possible on any other provider or platform we've seen or tried to date." (Bram Horton, Systems Architect, Odyssey)
  > Bring us your biggest breakthroughs. Your moonshots. Your brightest ideas.
  > CTA: "Why CoreWeave" / "Read the blog" / "Explore the platform"
- Proof devices: ClusterMAX banner, Gartner MQ Visionary, Signal65 TCO, logo bar, CEO video quotes (Sam Altman, Arthur Mensch), stat pillars without on-page sources, F1 sponsorship.
- CTA(s): Why CoreWeave, Explore the platform, Register (event), Apply now (ARENA).
- Voice notes: Superlatives stacked ("world's #1," "essential," "force multiplier"). Numbers appear as big-font stat pillars. Customer quotes carry the specifics. Two of the five quotes are gen-media or real-time 3D (NovelAI, Odyssey).
- Borrow / avoid for Nebius: Borrow the idea of proof in the mega-nav (every dropdown carries one proof tile). Avoid unsourced stat pillars ("10x," "50%") that the register could not support.

### Entry: 1 | "Ready for Anything. Ready for AI." brand campaign page
- URL: https://www.coreweave.com/ready-for-anything
- Date: observed 2026-09-28
- Audience / funnel stage: awareness (campaign landing)
- Structure: 1. Headline + brand line 2. Manifesto paragraph 3. Three pillars (pace, performance, partnership) 4. Logo wall 5. Use cases with a customer proof line each 6. "The world's best AI? Yeah, it runs on CoreWeave"
- Verbatim excerpts:
  > Ready for Anything. Ready for AI.
  > Bring us your breakthroughs. Your moonshots. Your brightest ideas. CoreWeave Cloud is purpose built to support the full lifecycle of AI -- for any use case, at any size, without compromise.
  > CoreWeave powers training, fine-tuning, and high-throughput inference with up to 20% higher MFU and 96% goodput
  > The world's best AI? Yeah, it runs on CoreWeave
  > CTA: "Discover CoreWeave Cloud" (links to whitepaper PDF)
- Proof devices: metrics (MFU, goodput), named customers per use case (IBM, Jane Street, GSK).
- CTA(s): whitepaper download, customer stories.
- Voice notes: Casual brand register ("Yeah, it runs on CoreWeave") sitting on top of enterprise proof. Alliterative pillars.
- Borrow / avoid for Nebius: Borrow the pattern of one use case, one named customer, one outcome. Avoid "any use case, at any size, without compromise" (unfalsifiable).

### Entry: 2 | CoreWeave Mission Control product page
- URL: https://www.coreweave.com/mission-control
- Date: observed 2026-09-28 (footnote references a Dec 9, 2025 blog)
- Audience / funnel stage: consideration, decision (platform and infra leads)
- Structure: 1. Hero + "Download solution brief" / "Watch explainer video" 2. "Reliable. Transparent. Insightful." summary 3. Three-layer diagram (Security, Talent Services, Observability) mapped to three benefits 4. How it works (security, fleet controller, node controller, direct-to-expert) 5. "See everything. Gain Insights. Act Instantly." features (straggler detection, agent) 6. FAQ 7. Related resources 8. CTA 9. Footnotes defining terms
- Verbatim excerpts:
  > CoreWeave Mission Control™
  > The industry's first operating standard for running AI on CoreWeave Cloud that delivers reliability, transparency, and actionable insights.¹
  > CoreWeave Mission Control offloads node and cluster health management, audit delivery, and performance insight from your team to ours, delivering measurable reliability with up to 96% training goodput² and faster time to resolution.
  > Distributed training does not fail gracefully. When one GPU lags, the entire job slows.
  > CoreWeave Mission Control is included as part of the CoreWeave Cloud.
  > ²Goodput is defined as the amount of compute time spent doing meaningful work.
  > CTA: "Request a CoreWeave Mission Control Review" / "Start today"
- Proof devices: footnoted metric, a coined category ("operating standard") with a footnote definition, preview features.
- CTA(s): Download solution brief, Watch explainer video, Request a Mission Control Review.
- Voice notes: Triplets everywhere ("Reliable. Transparent. Insightful."). Uses "your team to ours" framing. FAQ answers the price objection directly ("Does it cost extra?").
- Borrow / avoid for Nebius: Borrow footnoted metric definitions and the "from your team to ours" offload line. Avoid "industry's first" category claims unless we can source them.

### Entry: 2 | CoreWeave SUNK product page
- URL: https://www.coreweave.com/products/sunk
- Date: observed 2026-09-28
- Audience / funnel stage: consideration (research and platform teams)
- Structure: 1. Hero + solution brief + Contact sales 2. Four value cards (lifecycle unity, reliability, performance, observability) 3. Four capability cards 4. Three testimonials (SemiAnalysis, IBM, Cursor) 5. Self-service section 6. Infra services 7. FAQ with proof numbers 8. Resources
- Verbatim excerpts:
  > The industry's first unified training system for the most demanding AI workloads -- delivering production-grade reliability and operational visibility for large, long-running training jobs.
  > The market's most proven Slurm-on-Kubernetes offering
  > "At the end of the day, speed is the moat. CoreWeave recognizes this, and supports their customers by moving at the speed they need to be successful." (Dylan Patel, Founder, CEO, and Chief Analyst, SemiAnalysis)
  > "It just works, and at our pace of growth, that is critical." (Sam Kottler, ML Infra, Cursor)
  > Published proof points include up to 96% training goodput, 97–98% effective training time (ETTR), 10× longer mean time to failure (MTTF), and demonstrated >50% model FLOPs utilization (MFU) at large scale.
- Proof devices: an analyst quote used as a testimonial, customer quotes, reliability metrics (goodput, ETTR, MTTF, MFU).
- CTA(s): Download solution brief, Contact sales, Start today.
- Voice notes: Researcher-friendly ("preserves the Slurm workflows researchers rely on"). The proof numbers sit inside the FAQ.
- Borrow / avoid for Nebius: Borrow the analyst quote placed as a customer-style testimonial on a product page. Note that "SUNK Anywhere" extends SUNK beyond CoreWeave, a multi-cloud hook.

### Entry: 3 | Conductor on CoreWeave (the M&E / VFX offer)
- URL: https://www.conductortech.com/coreweave (the "Media and entertainment" and "VFX & Rendering" nav items on coreweave.com both link to conductortech.com)
- Date: observed 2026-09-28 (page footer says 2025; GPU list is Ampere-era, so the copy is older)
- Audience / funnel stage: consideration (VFX studios, IT at post houses)
- Structure: 1. Hero headline + paragraph 2. "Stress Less. Render More." 3. Studio quote 4. "No More / More" two-column contrast list 5. Rendered sample (Claynosaurz) 6. Key benefits (GPU, pricing, egress, selection, broad GPU range) 7. Bare-metal architecture 8. M&E lead quote 9. Benchmark report link 10. DCC submitter tutorials (Maya, 3ds Max, Cinema 4D)
- Verbatim excerpts:
  > Rendering in the Cloud Just Got Better -- and Faster.
  > Stress Less. Render More.
  > "Now, we're fully cloud-based on CoreWeave, and the fusion of these two technologies on the backend is an exciting development that will ultimately help us work faster and more efficiently," (Rich Friedlander, co-founder and VFX supervisor at Brainstorm Digital)
  > No More ... Days-long onboarding for new artists ... Long wait times for renders to finish
  > Though pricing aligns with spare compute offered by other cloud providers, CoreWeave resources on Conductor are always on-demand. This ensures customers' jobs will never be reallocated to a higher paying customer.
  > CoreWeave instances run on bare metal, eliminating the bloat of a hypervisor layer typical of generalized cloud infrastructure. This means better performance, which turns into less time waiting for renders, the ability to work closer to a deadline, more shots delivered, and greater cost-savings for your business.
  > CTA: "Learn more about our Benchmark reports / VISIT HERE"
- Proof devices: studio customer quote, rendered title (Claynosaurz), no-egress claim, GPU list, linked benchmark report.
- CTA(s): benchmark report, tutorials.
- Voice notes: Talks in artist outcomes ("more shots," "work closer to a deadline"). The No More / More contrast list is effective. The copy is dated (A5000/A6000 cards, "L40S (Coming Soon)").
- Borrow / avoid for Nebius: Borrow translating infrastructure specs into production outcomes ("more shots delivered"), which fits the M&E buyer. Avoid letting a vertical page go stale on old GPU SKUs.

### Entry: 2 | Conductor homepage (CoreWeave-owned rendering SaaS)
- URL: https://www.conductortech.com/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness, developer adoption (artists, TDs)
- Structure: 1. Announcement (Conductor in Unreal Engine) 2. Hero mission statement 3. "Designed and crafted by artists and engineers" 4. Cost calculator CTA 5. Five "Why choose Conductor?" tiles 6. Customer quote 7. Integrations nav (CoreWeave, GCP, AWS and Deadline, Autodesk, Maxon, Epic, Foundry, SideFX, Blender, Chaos, RenderMan)
- Verbatim excerpts:
  > Conductor® is the platform for visual storytellers to render and create at a massive scale.
  > Our mission is to create the gold standard for cloud-rendering.
  > HIT THAT DEADLINE / Simultaneously render 100s of shots at once
  > INDUSTRY ECOSYSTEM / Partnered with GCP, AWS and the industry's most widely used software
  > "Without Conductor, this ambitious project would not have met its targeted delivery date! Over the last four months, it has accounted for over 50% of all frames rendered for the show" (Glenn Kelly, VFX Producer, Lime Pictures)
  > CTA: "TAKE ME TO CALCULATOR" / "SIGN UP"
- Proof devices: named VFX producer quote with a share-of-frames metric, DCC ecosystem logos, cost calculator.
- CTA(s): cost calculator, sign up.
- Voice notes: Speaks the industry's words ("visual storytellers," "shots," "frames"). Multi-cloud by design.
- Borrow / avoid for Nebius: Borrow the DCC and pipeline integration list as the M&E trust signal, plus deadline framing. It confirms that the incumbent M&E rendering layer is multi-cloud, which fits Nebius's additive stance.

### Entry: 5 | "Lights. Camera. Inference. CoreWeave Powers the Next Act of AI Creation."
- URL: https://www.coreweave.com/blog/lights-camera-inference-coreweave-powers-the-next-act-of-ai-creation
- Date: April 16, 2026 (NAB timing)
- Audience / funnel stage: awareness, consideration (studios, broadcasters, brand teams)
- Structure: 1. Vertical thesis + Conductor acquisition recap + cost claim vs AWS 2. New product: LoRA training and inference in Conductor 3. Exec quote 4. Award (Lumiere) with a third-party quote 5. Industry bodies list (SVG, MovieLabs, AIS, ASWF, TPN) 6. NAB meeting CTA
- Verbatim excerpts:
  > CoreWeave has consistently recognized the enormous potential of the Sports, Entertainment and Gaming (SEG) industries to drive cloud usage, GPU workloads, and AI training and inference.
  > broadcasters can access more modern compute and faster storage, and limit cost unpredictability with CoreWeave -- all while operating at costs up to 34% below AWS
  > Creative, marketing, and branding teams are challenged by AI asset creation because of the myriad of rapidly changing models, insecure workflows (often using 3rd party websites requiring uploading of critical IP and brand assets) and lack of integration with asset management systems.
  > This new LoRA-centric version of Conductor delivers the artist-level tools, pay-as-you-go pricing, and seamless cloud scaling that Conductor is famous for while allowing users to create, store, and deploy hundreds of AI custom trainings across their asset catalogs.
  > "delivering over 50 million photo-real video frames using 2 billion hours of cloud compute for VFX artists worldwide. Conductor from CoreWeave is truly powering global TV, movie and advertising creation." (Jim Chabin, President, Advanced Imaging Society)
  > We're not just delivering the infrastructure for AI-powered creation -- we're working alongside the industry's leading organizations to define how that technology gets used, governed, and scaled.
  > CoreWeave is a founding member of the new AI Innovation Lab which will lead next-generation broadcast workflows.
  > CTA: "To request a meeting email us at sales@conductortech.com"
- Proof devices: third-party cost comparison (entertainmentconsultancy.com), award plus presenter quote with volume metrics, industry-body memberships (MovieLabs, TPN, ASWF), a named M&E product head.
- CTA(s): NAB meeting request, demo video, open beta at ai.conductortech.com.
- Voice notes: Borrows the industry's own language (SEG, 2030 Vision, TPN). Frames the problem as IP security and brand safety for creative teams, not GPUs.
- Borrow / avoid for Nebius: Borrow the "industry citizenship" block (standards bodies, security programs) and the framing of IP-safe generation for brand teams. Watch the "34% below AWS" style of claim, which is a rip-and-replace comparison our house style avoids.

### Entry: 9 | SIGGRAPH 2026 event page (Conductor and CoreWeave)
- URL: https://www.conductortech.com/siggraph-2026
- Date: observed 2026-09-28 (event already held, page still live)
- Audience / funnel stage: consideration (studios, pipeline TDs)
- Structure: 1. Headline 2. Thesis paragraph 3. Meeting booking link 4. Free exhibition pass code 5. ImagenWorlds thought-experiment microsite 6. Three pipeline value blocks 7. Meetings, demos, party
- Verbatim excerpts:
  > Conductor by CoreWeave - One Platform for AI & Render in the Cloud.
  > GenAI, GPU Rendering and Agentic Workflows are set to combine and transform VFX and media creation workflows and CoreWeave is leading that charge.
  > Get a SIGGRAPH 2026 Exhibition Pass using the code CORE5079 when you register for the event.
  > Dive into ImagenWorlds, our thought experiment for how AI will change studios technology, operations and workflows.
  > Automate complex, dependency-driven compute jobs with new Conductor tools and take advantage of industry advances that support new AI tools in industry standard applications like Houdini and Nuke.
  > CTA: "Schedule a meeting with CoreWeave today." / "Register today"
- Proof devices: none quantitative. Relies on presence, demos, a party and a thought-leadership microsite.
- CTA(s): meeting booking (Google Calendar), free pass code.
- Voice notes: Event copy aimed at pipeline people (Houdini, Nuke). The "register" link points to s2025.siggraph.org, a stale-link defect.
- Borrow / avoid for Nebius: Borrow the free-pass-code plus booked-meeting-room model for NAB, IBC and SIGGRAPH, and a named thought-experiment property (ImagenWorlds). Avoid stale event links.

### Entry: 5 | CoreWeave acquires Conductor Technologies (M&E heritage)
- URL: https://www.coreweave.com/blog/improving-end-to-end-vfx-studio-solutions-in-the-cloud-coreweave-acquires-conductor-technologies
- Date: January 25, 2023 (outside the 18-month window; kept for M&E heritage)
- Audience / funnel stage: awareness (VFX studios)
- Structure: 1. Deal summary 2. Pain (burst rendering access) 3. CEO quote 4. Acquired-CEO quote 5. "From On-Demand Rendering to a Full Cloud Solution" 6. Org note (Conductor CEO heads M&E) 7. CTA
- Verbatim excerpts:
  > VFX studios today often struggle to access the computing resources they need, especially when pressed with tight timelines and budgets.
  > CoreWeave specializes in building cloud solutions for compute-intensive use cases that are up to 35X faster and 80% less expensive than legacy cloud providers.
  > Together, Conductor and CoreWeave are able to meet VFX studios where they are -- whether they need burst rendering or a unique cloud-based solution -- and deliver fast and reliable rendering at scale.
  > CTA: "Looking for burst rendering in the cloud? Talk to our experts"
- Proof devices: sweeping multiplier claim vs "legacy cloud providers," executive quotes.
- CTA(s): Talk to our experts.
- Voice notes: The 2023 voice ("35X faster," "legacy cloud") is far more aggressive than the 2026 voice.
- Borrow / avoid for Nebius: "Meet VFX studios where they are" plus burst rendering is the additive frame we want. Avoid the "35X faster, 80% less expensive" style of multiplier.

### Entry: 7 | "How Generative AI Is Transforming the Entertainment Industry"
- URL: https://www.coreweave.com/blog/how-generative-ai-is-transforming-the-entertainment-industry
- Date: March 18, 2024 (older; kept as M&E thought leadership)
- Audience / funnel stage: awareness
- Structure: 1. VFX context 2. Reassurance about jobs 3. Bold pull-quote 4. Motion-capture example 5. Deadlines pain 6. Bold pull-quote on Kubernetes 7. Close
- Verbatim excerpts:
  > generative AI in the VFX industry is not at all about replacing humans – it's about increasing efficiency and decreasing production costs.
  > There are AI tools being built on top of CoreWeave right now that untether the individual from long hours spent on mundane tasks and allow the creative to focus on what they do best: create.
  > One of the major pain points we see with all of the studios we work with is short deadlines.
- Proof devices: none. Pure POV.
- CTA(s): share only.
- Voice notes: Addresses creative-labor anxiety head-on. Short, plain.
- Borrow / avoid for Nebius: Borrow the move of addressing "AI replaces artists" anxiety explicitly in M&E content. Avoid proof-free thought leadership.

### Entry: 10 | Runway agreement press release
- URL: https://www.coreweave.com/news/coreweave-announces-agreement-to-power-runways-next-generation-ai-video-models
- Date: December 11 (2025, based on the "ClusterMAX 1.0 and 2.0" reference)
- Audience / funnel stage: awareness (market, investors, gen-media buyers)
- Structure: 1. Headline + dek 2. Dateline lede with tagline 3. Customer description 4. CoreWeave exec quote 5. Customer CTO quote 6. Stack detail (GB300 NVL72, W&B Models, W&B Inference, AI Object Storage) 7. Proof paragraph (MLPerf, ClusterMAX) 8. Boilerplate
- Verbatim excerpts:
  > CoreWeave Announces Agreement to Power Runway's Next Generation AI Video Models
  > Runway is at the forefront of video generation and world models – its tools are used by the world's leading film studios and production houses, as well as gaming companies, robotics developers and more.
  > "Runway has established itself as a pioneer in generative video across both the tech industry and Hollywood's leading creative studios." (Brian Venturo, Co-Founder and Chief Strategy Officer)
  > "Runway's models are redefining everything from filmmaking to the training of large-scale simulation engines ... CoreWeave's integrated solutions will be key to our ability to research, train and productize with speed and efficiency" (Anastasis Germanidis, Co-Founder and CTO of Runway)
  > Runway will also make its models available on W&B Inference, powered by the CoreWeave AI Cloud Platform
  > a single dataset instantly accessible anywhere in the world, without any egress charges or request / transaction fees
- Proof devices: named gen-media logo, CTO quote, stack attach (W&B), ClusterMAX and MLPerf boilerplate.
- CTA(s): none (press release).
- Voice notes: Standard PR skeleton. The customer is described in the customer's own category language ("world models").
- Borrow / avoid for Nebius: Borrow the "customer also distributes on our marketplace" attach story (Runway models on W&B Inference). The Runway CTO quote reappears on the case-study index, so one quote gets reused across many assets.

### Entry: 10 | Anam real-time avatars press release
- URL: https://www.coreweave.com/news/coreweave-cloud-powers-anams-real-time-photorealistic-ai-avatars
- Date: July 22, 2026
- Audience / funnel stage: awareness, consideration (real-time gen-media, avatars)
- Structure: 1. Headline 2. Lede 3. Latency problem framing 4. GPU and region detail 5. Customer CTO quote with a business outcome 6. CRO quote 7. Proof boilerplate
- Verbatim excerpts:
  > CoreWeave Cloud Powers Anam's Real-Time Photorealistic AI Avatars
  > Anam builds interactive avatars designed for face-to-face conversational experiences, where latency measured in milliseconds determines whether an interaction feels natural or breaks down. Delivering responses as low as 180 milliseconds requires an AI cloud platform that can sustain ultra-low latency and scale rapidly as demand grows.
  > Anam will run inference workloads on NVIDIA RTX PRO 6000 Blackwell Server Edition GPUs across CoreWeave infrastructure in the United States and Europe
  > "That's why our customers see users stay longer, adopt faster, and convert more: a real-time avatar holds attention in a way text and voice never have ... CoreWeave Cloud gives us the ability to run our avatars at large scale without compromising on uptime SLAs or response latency." (Ben Carr, CTO of Anam)
  > "Real-time AI interactions leave no room for latency or reliability gaps," (Jon Jones, chief revenue officer of CoreWeave)
- Proof devices: customer latency number (180 ms), GPU SKU, US and EU regions, boilerplate proof.
- CTA(s): none.
- Voice notes: Leads with the workload's physics (latency), then maps it to infrastructure. The customer quote carries a business outcome, not an infrastructure one.
- Borrow / avoid for Nebius: A strong template for M&E inference stories: workload constraint, then SKU and region, then the customer's business outcome. RTX PRO 6000 for real-time avatar inference is a pattern to watch.

### Entry: 10 | MasterClass AI teaching agents press release
- URL: https://www.coreweave.com/news/coreweave-ai-cloud-platform-powers-masterclasss-ai-teaching-agents
- Date: August 13, 2026
- Audience / funnel stage: awareness (media and edtech, W&B attach)
- Structure: 1. Headline + dek 2. Lede 3. Problem framing 4. Customer quote 5. Three-bullet "AI loop" 6. CRO quote 7. Program extension (MasterClass Executive) 8. Proof boilerplate
- Verbatim excerpts:
  > AI teaching agents are only as successful as how well they handle an entire conversation with a learner, not just a single question.
  > "W&B Weave gives us visibility into complete learner conversations, not just individual prompts ... That level of insight, combined with the performance we've seen from CoreWeave Cloud, gives us the confidence to scale." (Mandar Bapaye, chief product officer and chief technology officer at MasterClass)
  > MasterClass's use of CoreWeave and W&B Weave spans evaluation and monitoring, allowing MasterClass to build a dedicated AI loop
- Proof devices: consumer media brand logo, W&B as the wedge product.
- CTA(s): none.
- Voice notes: The software (W&B) leads, not GPUs. Keeps pushing the coined "AI loop."
- Borrow / avoid for Nebius: Shows how a consumer media brand becomes a logo through a software wedge, not a compute deal. Useful precedent for Nebius AI Studio / Token Factory stories.

### Entry: 10 | Third consecutive ClusterMAX Platinum press release
- URL: https://www.coreweave.com/news/coreweave-becomes-the-only-provider-to-earn-semianalysis-platinum-clustermax-tm-rating-three-consecutive-times
- Date: September 23, 2026
- Audience / funnel stage: awareness (market, investors, buyers)
- Structure: 1. Dateline lede 2. What ClusterMAX is + analyst findings 3. History (v1: one Platinum; v2: 84 providers) 4. CTO quote 5. Operational-discipline paragraph 6. Analyst (Dylan Patel) quote 7. Other benchmarks (MLPerf, Artificial Analysis) 8. Boilerplate
- Verbatim excerpts:
  > today announced that it has earned SemiAnalysis' Platinum ClusterMAX™ rating for a third consecutive time, making it the only cloud provider to achieve the industry's highest distinction in all three ClusterMAX evaluations to date.
  > SemiAnalysis also said that it uses CoreWeave's clusters as a reference point when explaining what lower-rated companies in the industry should aim for.
  > "Three straight independent assessments, each against a higher bar and a more crowded field, matters to a customer deciding where to run a workload they can't afford to get wrong." (Peter Salanki, co-founder and CTO)
  > "CoreWeave remains the operational benchmark for the industry," said Dylan Patel, Founder & CEO at SemiAnalysis.
- Proof devices: analyst rating, analyst CEO quote, history of the rating, cross-links to MLPerf and Artificial Analysis.
- CTA(s): none.
- Voice notes: The "only" claim is kept alive by adding "three consecutive." The release does not mention that a second provider (Nebius) reached Platinum.
- Borrow / avoid for Nebius: Expect "only three-time Platinum" as CoreWeave's standing counter. Nebius copy should claim Platinum on its own terms and never imply "only Platinum."

### Entry: 18 | ClusterMAX 3.0 blog ("Only Provider to Earn Three Consecutive Platinum")
- URL: https://www.coreweave.com/blog/coreweave-becomes-the-only-provider-to-earn-three-consecutive-platinum-clustermax-tm-ratings
- Date: September 28, 2026 (by Chen Goldberg)
- Audience / funnel stage: consideration (technical evaluators)
- Structure: 1. Headline + dek 2. Rating context + analyst pull-quotes 3. "What Platinum means for customers" (five bullets) 4. "ClusterMAX 3.0 raised the bar" (methodology: 77 of 323 providers, 10 categories, burn-in, failure injection) 5. Analyst verbatim 6. Ops proof sections (10K GPUs a week, straggler detection, NodeBot, fleet automation) 7. Next-gen engineering 8. "AI loop" close 9. Webinar and blog CTAs
- Verbatim excerpts:
  > Only two providers earned Platinum and CoreWeave is the only cloud provider to achieve Platinum in all three major ClusterMAX evaluations
  > In high-performance AI computing, achieving a top benchmark score once proves you built a great cluster. Holding that title across three consecutive evaluation cycles ... proves you built an unmatched operating system.
  > CoreWeave remains the industry's sharpest, sturdiest, most proactive neocloud. Our CoreWeave clusters are exemplary in all crucial categories. (SemiAnalysis, as quoted)
  > Maximized GPU utilization ... Accelerated time to production ... Predictable performance at scale ... Lower operational burden ... Future-proof continuity
  > CoreWeave provisions roughly 10,000 GPUs per week
  > Find on the factory floor what should never reach cluster bring-up / Find during bring-up what should never reach a customer workload
  > unlike providers who hand over hardware they cannot fully operate
- Proof devices: analyst verbatims, methodology explainer that raises the bar's credibility, operational scale number, named internal tools (Fleet LifeCycle Controller, NodeBot, Racky, Valvey).
- CTA(s): Watch now (webinar), Register now (Vera Rubin webinar), Read the blog.
- Voice notes: Explains the benchmark's rigor in order to inflate the win. Converts analyst findings into buyer benefits. Includes a veiled jab at peers ("hand over hardware they cannot fully operate").
- Borrow / avoid for Nebius: Borrow the structure: explain the test, quote the analyst, translate into five customer benefits, then show the operational receipts. This is the template for a Nebius Platinum post. Avoid the veiled jabs.

### Entry: 18 | /semianalysis evergreen ClusterMAX landing page
- URL: https://www.coreweave.com/semianalysis
- Date: observed 2026-09-28 (still on the ClusterMAX 2.0 "twice" message, not yet updated for 3.0)
- Audience / funnel stage: consideration
- Structure: 1. Headline 2. What is ClusterMAX 3. Video conversation (CTO + Dylan Patel) 4. Analyst quote 5. Webcast series 6. Criteria list 7. Five category wins 8. Whitepaper 9. CTA
- Verbatim excerpts:
  > CoreWeave Ranks as #1 AI Cloud - again
  > SemiAnalysis created ClusterMAX™, the world's first independent AI cloud rating system.
  > CoreWeave is NVIDIA's strongest partner, leading the world in GB200 and GB300 NVL72 deployments.
  > Is your AI infrastructure Platinum-rated?
  > Ready to get started? Experience the Platinum platform.
  > CTA: "Connect with us"
- Proof devices: analyst video, rating criteria mapped to CoreWeave wins, whitepaper.
- CTA(s): Read the news, Explore the series, Discover more (whitepaper), Connect with us.
- Voice notes: Turns a third-party rating into a standing campaign and a question headline ("Is your AI infrastructure Platinum-rated?").
- Borrow / avoid for Nebius: A dedicated evergreen rating page with a video conversation with the analyst is worth copying. Keep it current (theirs is stale).

### Entry: 6 | MLPerf Training v6.0 blog ("Trains DeepSeek-V3 in Two Minutes")
- URL: https://www.coreweave.com/blog/coreweave-trains-deepseek-v3-in-two-minutes
- Date: June 16, 2026
- Audience / funnel stage: consideration (ML infra leads)
- Structure: 1. One-sentence result lede 2. "Production, not a side cluster" claim 3. Why DeepSeek-V3 is hard 4. Results table 5. Llama 405B improvement 6. Small-cluster (64 GPU) results 7. "Under the hood" (Mission Control, SUNK, network) 8. "What this means for customers" by segment 9. ARENA CTA + webinars + event
- Verbatim excerpts:
  > CoreWeave ran the DeepSeek-V3 671B MLPerf® Training v6.0 benchmark in 2.02 minutes with 8,192 NVIDIA Blackwell Ultra GPUs ... the largest cluster of its kind ever benchmarked.
  > The benchmark was run on the same production infrastructure CoreWeave customers rely on every day, not a benchmark-only side cluster or specially tuned environment.
  > No benchmark hits every layer of an AI cloud simultaneously like DeepSeek-V3. ... if your platform has a weak point, this workload finds it.
  > This GB300 NVL72 deployment achieved near-parity with larger NVIDIA GB200 NVL72 configurations while using 20% fewer GPUs.
  > This isn't about having access to more hardware, but it's about making every GPU count more.
  > CTA: "try CoreWeave ARENA where you can assess your workload performance and cost before committing to production"
- Proof devices: MLPerf tables, scaling-efficiency claims, "production not side cluster" credibility line, cross-links to products.
- CTA(s): ARENA, webinars, Fully Connected registration.
- Voice notes: Confident, technical but readable. Every result gets a "what this means for customers" translation, segmented by frontier MoE, dense and small models.
- Borrow / avoid for Nebius: Borrow the "production, not a benchmark side cluster" line (if true for us) and the customer translation by model size. Also borrow the small-cluster (64 GPU) result, which broadens relevance to gen-media startups.

### Entry: 6 | MLPerf results landing page (paid search destination)
- URL: https://www.coreweave.com/lp/mlperf-benchmark-results
- Date: observed 2026-09-28
- Audience / funnel stage: consideration (paid and organic landing)
- Structure: 1. Headline + subhead + CTA to whitepaper 2. What is MLPerf 3. Three result cards 4. v6.0 training 5. v6.0 inference 6. v5.0 archive + whitepaper 7. Video 8. Logo bar 9. FAQ
- Verbatim excerpts:
  > Train bigger and serve faster on the only AI cloud leading MLPerf in both training and inference
  > More useful work per GPU, on infrastructure purpose-built to keep up with the models you're shipping
  > On the same Llama 3.1 405B benchmark, CoreWeave improved training time from 27.33 minutes in v5.0 to 9.77 minutes in v6.0, with 1.70x more useful work per GPU-minute
  > Scaling from 2,048 to 4,096 GPUs reached 89.6% per-doubling efficiency, and scaling from 4,096 to 8,192 GPUs reached 76.5% per-doubling efficiency.
  > CTA: "See MLPerf v6.0 results" / "Download the whitepaper"
- Proof devices: MLPerf, round-over-round deltas, disclosed scaling efficiency (including the weaker 76.5%).
- CTA(s): whitepaper downloads, blog links, video.
- Voice notes: The /lp/ path and utm parameters on its links (e.g. "utm_campaign=MDF_VeraRubin_20260527", "utm_source=adwords") suggest this page is the destination for NVIDIA MDF-funded Google Ads. The MLPerf Inference PR also links with "utm_campaign=MDF_BlackwellDSA_Broad".
- Borrow / avoid for Nebius: Paid search landing on benchmark proof, co-funded by NVIDIA MDF, is a repeatable motion to ask NVIDIA for. Disclosing scaling efficiency honestly builds credibility.

### Entry: 6 | MLPerf Inference v6.1 blog
- URL: https://www.coreweave.com/blog/coreweave-leads-cloud-providers-in-mlperf-r-inference-v6-1-performance-with-nvidia-blackwell-ultra
- Date: September 16, 2026
- Audience / funnel stage: consideration
- Structure: 1. Why tokens differ by model architecture 2. Models benchmarked 3. "What the results mean for customers" (tokens per GPU, time to production) 4. Per-model result sections
- Verbatim excerpts:
  > A token generated by a text-only model does not place the same demands on infrastructure as one generated by a multimodal or MoE reasoning model.
  > For customers evaluating inference infrastructure, two measures matter most: tokens per GPU1 and time to production.
  > In server scenario, CoreWeave sustained 1,196 queries per second, the highest server throughput among cloud providers
  > Per-GPU throughput maps directly to inference economics: At a given GPU price, serving more tokens per accelerator can reduce infrastructure cost per token.
- Proof devices: MLPerf. The qualifier "among cloud providers" narrows the field so they can claim a lead.
- CTA(s): related blogs.
- Voice notes: Educates first (why tokens differ), then claims. Heavy qualifiers ("among cloud providers," "in its class").
- Borrow / avoid for Nebius: The link from per-GPU throughput to cost per token is the same serving-economics thesis Nebius uses for M&E. Note the multimodal (Qwen3-VL) framing as "production search and catalog use cases."

### Entry: 10 | MLPerf Inference v6.0 press release
- URL: https://www.coreweave.com/news/coreweave-delivers-leading-inference-performance-in-mlperf-r-benchmark
- Date: April 1, 2026
- Audience / funnel stage: awareness
- Structure: 1. Lede 2. Market framing (inference shift) 3. CTO quote 4. Key results bullets 5. Analyst quote (Futurum) 6. ClusterMAX proof 7. Footnotes (TPS/GPU not an official MLPerf metric)
- Verbatim excerpts:
  > "Inference is the defining layer in AI. It's where models are actually put to work and where performance in production shows up." (Peter Salanki)
  > Today, eight of the leading 10 model providers rely on CoreWeave Cloud, enabling customers to innovate at speed.
  > "The gap between benchmark performance and production reality has been one of the most persistent challenges in AI," (Nick Patience, Futurum Research)
  > 1 CoreWeave MLPerf 6.0-0022 server and offline mode. TPS/GPU is not an official MLPerf metric.
- Proof devices: MLPerf entry IDs, analyst quote, customer-share stat ("eight of the leading 10").
- CTA(s): none.
- Voice notes: Footnote discipline on MLPerf trademark and metric rules.
- Borrow / avoid for Nebius: Borrow the MLPerf entry-ID footnotes and the "not an official MLPerf metric" disclaimer. That is the right evidence hygiene.

### Entry: 18 | Artificial Analysis Kimi K2.6 #1 ranking press release
- URL: https://www.coreweave.com/news/coreweave-achieves-1-ranking-for-inference-speed-and-price-performance-for-moonshot-ais-kimi-k2-6-model-in-independent-benchmark
- Date: May 11, 2026 (the dateline says "May 11, 2025," an internal typo)
- Audience / funnel stage: consideration (inference buyers)
- Structure: 1. Headline 2. Embedded bar chart of 11 providers (output tokens/s) 3. Lede 4. Why inference matters 5. Exec quote 6. Analyst quote 7. How they did it (NVFP4, Eagle3) 8. Three ways to buy (Serverless, Dedicated, CKS) 9. Proof boilerplate
- Verbatim excerpts:
  > Across 11 inference providers evaluated on the current top open-source model, CoreWeave simultaneously delivered the highest output speed at the most cost-efficient performance level measured.
  > delivering 205 token/sec at $0.7 per million tokens blended (7:2:1 agentic blend) price
  > "Training launched the first wave of AI, and inference will define the next one." (Chen Goldberg)
- Proof devices: named competitor bar chart (Azure, Fireworks, Together.ai, DeepInfra and others), third-party benchmark, price per million tokens.
- CTA(s): links to inference products.
- Voice notes: The only asset in the set that names competitors, and it does so through a third party's chart.
- Borrow / avoid for Nebius: Third-party head-to-head charts let you compare without saying "vs." Relevant if Token Factory places well on Artificial Analysis. Check dateline hygiene.

### Entry: 18 | Gartner Magic Quadrant 2026 page
- URL: https://www.coreweave.com/reports/gartner/cloud-ai-infrastructure-magic-quadrant-2026
- Date: observed 2026-09-28 (cites a Gartner note dated April 24, 2026)
- Audience / funnel stage: consideration (enterprise)
- Structure: 1. Headline + report CTA 2. "Visionary" framing 3. Gartner pull-quote 4. Three stats 5. "Built for AI from day one" (three pillars) 6. "9/10" stat 7. Resources
- Verbatim excerpts:
  > CoreWeave recognized as a Visionary in the 2026 Gartner® Magic Quadrant™ for Cloud AI Infrastructure
  > CoreWeave's contract-driven scale, strategic NVIDIA partnership and AI-native managed services position it as the company to beat... (Gartner, AI Vendor Race: CoreWeave Is the Company to Beat for Neoclouds)
  > Built for AI from day one -- not adapted to it
  > 9/10 of the top foundation model providers run on CoreWeave
- Proof devices: Gartner MQ badge plus a separate Gartner research-note quote, stats with disclaimers.
- CTA(s): Read the full report, Why CoreWeave.
- Voice notes: Turns a middle-tier placement ("Visionary") into "vision matters" and borrows a stronger line from another Gartner note.
- Borrow / avoid for Nebius: Pairing a modest placement with a stronger analyst quote is a technique worth knowing. Note "9/10 of the top foundation model providers" here versus "eight of the leading 10" elsewhere. Their own claims are inconsistent.

### Entry: 8 | Signal65 3-year TCO report landing page
- URL: https://www.coreweave.com/reports/ai-cloud-tco-pricing-comparison
- Date: report dated April 2026
- Audience / funnel stage: decision (finance, procurement)
- Structure: 1. Question headline 2. CTA to PDF + consultation 3. Three stats 4. Three highlights 5. Report quote 6. Hyperscaler vs CoreWeave two-column comparison 7. Methodology blurb 8. Next steps (consultation, capacity plans, pricing)
- Verbatim excerpts:
  > What does AI infrastructure really cost?
  > Up to 47% Lower total cost over 3 years / Up to 54% Lower total cost normalized for GPU efficiency / Up to 96% More TFLOPs per dollar
  > The elimination of API request and data egress fees is a significant differentiator for CoreWeave. At petabyte scale, these charges can amount to millions of dollars over three years.
  > General Purpose Hyperscalers ... Lower average utilization (MFU ~35–45%) ... CoreWeave Cloud ... Higher utilization (MFU 50%+)
  > CTA: "Get the full TCO report" / "Talk to an expert" / "Request a TCO Consultation"
- Proof devices: commissioned third-party TCO study, side-by-side comparison vs hyperscalers.
- CTA(s): PDF download (ungated link), TCO consultation.
- Voice notes: CFO-facing. "Up to" on every number.
- Borrow / avoid for Nebius: A commissioned TCO study plus a consultation CTA is a strong decision-stage asset. For Nebius, frame it as burst and greenfield economics next to incumbents, not a hyperscaler-replacement comparison.

### Entry: 19 | CoreWeave ARENA (evaluation program)
- URL: https://www.coreweave.com/coreweave-arena
- Date: observed 2026-09-28
- Audience / funnel stage: decision (POC)
- Structure: 1. Headline + two CTAs 2. "Know more. Innovate faster." with three "Real" pillars 3. Four testimonials 4. Segments (enterprise, labs, startups) 5. Four-step process 6. What you evaluate (GPU, Mission Control, orchestration, storage) 7. Eligibility
- Verbatim excerpts:
  > Prove production readiness with CoreWeave ARENA
  > Assess real workload performance and cost on our purpose-built AI cloud before you commit to production
  > Real workloads ... Real observability ... Real evidence
  > Leave with reproducible performance and cost results you can use to inform budget and production decisions.
  > "On other providers, our distributed jobs were failing on a daily basis, sometimes multiple times per day. On CoreWeave, long-running training jobs were far more stable." (Florian Laurent, General Intuition)
  > Leave with a clear recommendation and activation plan: proceed to production, or pause with an evidence-backed path forward.
  > CTA: "Check eligibility" / "Apply now"
- Proof devices: testimonials, a structured four-step method, named tooling (Marimo notebooks, LOTA).
- CTA(s): Check eligibility, Apply now.
- Voice notes: A POC renamed as a branded, gated program ("Apply," "eligibility"), which creates scarcity. Triplet anaphora ("Real ... Real ... Real").
- Borrow / avoid for Nebius: Borrow the idea of a branded, structured POC with a written "evidence-backed" exit report. It fits an evidence-led house style and works for M&E burst pilots.

### Entry: 19 | CoreWeave Capacity Plans
- URL: https://www.coreweave.com/coreweave-capacity-plans
- Date: observed 2026-09-28
- Audience / funnel stage: decision (procurement, capacity planners)
- Structure: 1. Headline + CTAs 2. "More freedom, less friction" 3. Four plan cards (Flex Reservations, Spot, Reservations, On-Demand) 4. "Match your workload to the right plan" 5. Comparison table
- Verbatim excerpts:
  > CoreWeave Capacity Plans deliver guaranteed capacity when it counts, flexible pricing when things change -- so innovation isn't gated by capacity tradeoffs.
  > AI demand moves in waves.
  > Keep peak capacity guaranteed without having to pre-schedule exact windows or overbuy full-time reservations.
  > Reservations for the baseline / Flex Reservations for guaranteed peaks / Spot for work that can tolerate interruption / On-Demand for best-effort top-ups when available
- Proof devices: none. This is a structural offer page.
- CTA(s): Talk to an expert, Watch the explainer, See pricing.
- Voice notes: Short and clear. It works because the buying rule is one line per plan.
- Borrow / avoid for Nebius: "AI demand moves in waves" plus guaranteed peaks is exactly the M&E burst story (release windows, launches, live events). Borrow the one-line-per-plan rule format.

### Entry: 11 | CoreWeave pricing page
- URL: https://www.coreweave.com/pricing
- Date: observed 2026-09-28
- Audience / funnel stage: decision
- Structure: 1. Headline 2. Compute intro 3. On-demand GPU table by region (NA, Europe) with on-demand, spot and single-GPU inference columns 4. CPU tables 5. Reserved capacity blurb 6. Storage (no egress) 7. Networking and Direct Connect 8. Managed Kubernetes (SUNK free)
- Verbatim excerpts:
  > CoreWeave Cloud Pricing
  > Flexible, portfolio-wide pricing for AI compute, storage, networking, and more.
  > NVIDIA GB200 NVL72 ... On-Demand Price: $42.00 / Hour
  > NVIDIA HGX H100 ... On-Demand Price: $49.24 / Hour ... Spot Price: $19.71 / Hour
  > CoreWeave offers up to 60% discounts over our On-Demand prices for committed usage.
  > With no ingress, egress, or transfer fees, customers gain the freedom to move data as their workloads demand, without worrying about hidden costs or vendor lock-in.
  > SUNK Free*
- Proof devices: published list prices (per instance, not per GPU), a discount ceiling.
- CTA(s): Contact sales for GB300/B300, "Start building today."
- Voice notes: Prices are per 8-GPU or rack instance, which reads high next to Lambda's per-GPU numbers. Newest SKUs are "Contact sales."
- Borrow / avoid for Nebius: A clear no-egress statement and a free orchestration layer are good trust anchors. Note that the per-instance pricing unit makes CoreWeave look expensive next to per-GPU competitors.

### Entry: 9 | Fully Connected 2026 conference
- URL: https://www.coreweave.com/fully-connected-2026
- Date: September 29 to October 1, 2026 (observed 2026-09-28)
- Audience / funnel stage: awareness, expansion (developer and practitioner community)
- Structure: 1. Event hero 2. About 3. Stat strip 4. Keynote speakers 5. Registration
- Verbatim excerpts:
  > Accelerating the path to superintelligence
  > Fully Connected 2026 is where the people building, scaling, and running AI at production scale come to close the gap between where they are and where they need to be. This is where AI gets operationalized.
  > 2,000+ AI Leaders & Engineers / 3 Curated Tracks / 30+ Breakout Sessions / 4+ Hands-On Labs
  > These aren't panel discussions about potential.
- Proof devices: speaker logos (NVIDIA's Ian Buck, Fei-Fei Li), attendance numbers.
- CTA(s): Register now.
- Voice notes: The event inherited from W&B became CoreWeave's owned flagship.
- Borrow / avoid for Nebius: An owned practitioner event is a long-term play. The contrast line "These aren't panel discussions about potential" is a good move.

### Entry: 5 | CoreWeave + Weights & Biases joint launch (post-acquisition)
- URL: https://www.coreweave.com/news/coreweave-and-weights-biases-announce-new-products-and-capabilities-helping-ai-developers-iterate-faster-on-models-and-agents
- Date: June 18, 2025
- Audience / funnel stage: developer adoption
- Structure: 1. Headline 2. Lede (at Fully Connected) 3. Three product bullets 4. CoreWeave exec quote 5. W&B GM quote 6. Summary 7. Availability (preview)
- Verbatim excerpts:
  > CoreWeave (Nasdaq: CRWV), the AI Hyperscaler™
  > "After just six weeks, we are thrilled to launch these capabilities" (Chen Goldberg)
  > "we have delivered for our customers with metal-to-token observability and inference integrated with application level observability." (Lukas Biewald, GM of Weights & Biases)
- Proof devices: speed of integration ("six weeks"), acquired-founder quote.
- CTA(s): none.
- Voice notes: A coined phrase ("metal-to-token observability").
- Borrow / avoid for Nebius: Shows the move from infrastructure to developer platform and the old "AI Hyperscaler™" tagline. W&B is now the wedge in M&E logos (MasterClass, Runway).

### Entry: 7 | "An AI Cloud Platform Requires More Than Renting GPUs" (exec and investor POV)
- URL: https://www.coreweave.com/blog/an-ai-cloud-platform-requires-more-than-renting-gpus
- Date: September 11, 2026 (by Brannin McBee)
- Audience / funnel stage: awareness (investors, analysts, enterprise buyers)
- Structure: 1. Headline + dek 2. Investor framing 3. "What an AI cloud platform adds beyond GPU capacity" 4. "Diversification is evidence" (customer breadth) 5. Close with a category split
- Verbatim excerpts:
  > Hardware gets a company into the AI market. Only a platform keeps it there.
  > I spend a lot of time talking with the investors financing the AI buildout.
  > By that logic, every company racking chips is doing the same thing, differentiated only by how many chips they have and how cheaply they bought them.
  > That's the case for treating "AI cloud" and "GPU rental" as two different categories, even when they're sitting in the same rack. One is a commodity. The other is a platform.
  > In the end, only one of them is durable.
- Proof devices: named customers as evidence of breadth (Jane Street, Zonos, Mercado Libre).
- CTA(s): none.
- Voice notes: Short, aphoristic, written for investors. Investor-relations positioning shows up openly on the marketing blog.
- Borrow / avoid for Nebius: A sharp "platform vs rental" category frame that Nebius can also claim (AI Cloud plus Token Factory). The customer-concentration argument is aimed at peers.

### Entry: 4 | CoreWeave customer stories index
- URL: https://www.coreweave.com/case-studies
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: 1. Featured story with three stats (Cohere) 2. Video stories (OpenAI, IBM, Mistral) 3. Quote wall (Perplexity, Mistral, Cursor, Runway, Cloudflare, Jane Street)
- Verbatim excerpts:
  > Cohere Accelerates Training of North, Agentic AI for Enterprise / Up to 7 GB/s Throughput/GPU / 3X faster training on NVIDIA GB200s / 24/7 direct-to-expert support
  > "Not being on that infrastructure would have delayed us by at least a few months." (Timothee Lacroix, CTO, Mistral)
  > "With CW's cross-cloud capabilities in CAIOS, we can rely on a single dataset to support models no matter where they're deployed. This eliminates replication overhead, removes egress cost" (Morgan Fainberg, Principal Engineer, Cloudflare)
- Proof devices: three-stat featured card, CEO and CTO video, quote wall.
- CTA(s): Watch now, Read the story.
- Voice notes: Logo-first. The only M&E presence is Runway's quote. There is no M&E filter.
- Borrow / avoid for Nebius: A three-stat card per featured story is a clean pattern. There is a gap to exploit: CoreWeave has no filterable M&E story set on coreweave.com.

### Entry: 15 | LinkedIn post, "The Essential Cloud for AI" (boosted)
- URL: https://www.linkedin.com/posts/coreweave_the-essential-cloud-for-ai-activity-7384317455063470080-wxu9
- Date: October 15, 2025
- Audience / funnel stage: awareness
- Structure: 1. Hook line 2. Positioning 3. Logos 4. Acquisitions as proof 5. Link to CSO blog 6. Hashtags
- Verbatim excerpts:
  > Every leap in AI starts with a great foundation. That foundation is CoreWeave -- the Essential Cloud for AI.
  > From OpenAI to IBM, pioneers trust CoreWeave to train faster, deploy smarter, and enable breakthroughs that redefine what's possible.
  > #CoreWeave #AI #EssentialCloud #AIinfrastructure #AICloud
- Proof devices: logos, acquisitions (W&B, OpenPipe, Monolith).
- CTA(s): blog link.
- Voice notes: The link carries "utm_medium=paid&utm_campaign=organic_boosting," so it is an organic post boosted as a paid ad. This is the only paid-social evidence found for the group.
- Borrow / avoid for Nebius: Boosting positioning posts that link to an exec blog is cheap reach. The copy is generic, and the proof is logos and acquisitions only.

## Lambda

### Positioning in one line (their own words, verbatim tagline + URL)

> The Superintelligence Cloud

> Supercomputers for training and inference

URL: https://lambda.ai/ (observed 2026-09-28). Mission line (https://lambda.ai/about): "Our mission is to make compute as ubiquitous as electricity and give everyone in America the power of superintelligence." Sign-off: "One person, one GPU."

### Entry: 1 | Lambda homepage
- URL: https://lambda.ai/
- Date: observed 2026-09-28
- Audience / funnel stage: awareness, developer adoption
- Structure: 1. Nav segmented "For every mission" (Superintelligence, Enterprise, Government, Startups and Researchers) 2. "Lambda Agent Terminal" widget exposing a JSON manifest of the page for AI agents 3. Eyebrow tagline + H1 + two CTAs 4. Three numbered value props 5. "Built for AI. Ready for superintelligence." accordion 6. Three products (Superclusters, 1CC, Instances) 7. Security block 8. GPU lineup cards 9. Closing CTA
- Verbatim excerpts:
  > The Superintelligence Cloud
  > Supercomputers for training and inference
  > You bring models. We bring compute.
  > Your supercomputer. Your rules.
  > Experts and orchestration included.
  > Co-engineer your workloads with the very people building the infrastructure behind the world's most advanced models.
  > From one GPU to hundreds of thousands -- performance that keeps pace.
  > Secure by design. Mission-critical by default.
  > Join the race to superintelligence
  > CTA: "Launch GPU instance" / "Talk to our team"
- Proof devices: none quantitative on the homepage. Relies on NVIDIA SKU names and compliance (SOC 2 Type II).
- CTA(s): Launch GPU instance (self-serve), Talk to our team (sales).
- Voice notes: Very short, parallel, second-person lines ("Your supercomputer. Your rules."). Almost no numbers. The agent-readable manifest ("page_type," "primary_cta," "intent": "conversion") is a novel marketing-to-AI-agents tactic.
- Borrow / avoid for Nebius: Borrow the parallel "You bring X. We bring Y." construction and the dual self-serve plus sales CTA. The agent-readable page manifest is worth tracking as agents start shortlisting vendors.

### Entry: 2 | "Supercomputers for superintelligence" (frontier segment page)
- URL: https://lambda.ai/superintelligence
- Date: observed 2026-09-28
- Audience / funnel stage: consideration (frontier labs)
- Structure: 1. Video hero + CTA 2. Three pillars (modular AI factories, experts, zero-trust) 3. Production-ready block 4. Four numbered claims 5. Security accordion 6. Co-engineered block 7. Two paths 8. Closing CTA offering a technical brief
- Verbatim excerpts:
  > Supercomputers for superintelligence
  > Purpose-built AI factories for frontier workloads.
  > Single-tenant clusters up to 165,000 NVIDIA GPUs designed for peak performance.
  > Purpose-built supercomputers with a vision to get to 3GW+ of AI data center space
  > Secure, low-latency links across AWS, Azure, GCP, OCI, and on-prem data centers
  > Lambda's ML, HPC, and infrastructure engineers embed with your team to design, tune, and optimize your AI infrastructure backed by SLAs that match hyperscale needs.
  > Discuss a tailored deployment or request our technical solutions brief detailing the architecture used by leading AI labs and compute-intensive organizations.
- Proof devices: capacity numbers (165,000 GPUs, 3GW+ vision), compliance list, NVIDIA reference architectures.
- CTA(s): Talk to our team, Download Superclusters datasheet.
- Voice notes: Aspirational scale ("vision to get to"). Multi-cloud connectivity is stated plainly.
- Borrow / avoid for Nebius: "Links across AWS, Azure, GCP, OCI, and on-prem" is additive framing we can match. Be careful with "vision" numbers presented next to delivered ones.

### Entry: 2 | 1-Click Clusters ("Self-serve supercomputers")
- URL: https://lambda.ai/1-click-clusters
- Date: observed 2026-09-28
- Audience / funnel stage: consideration, decision (startups, gen-media labs)
- Structure: 1. H1 + subhead + CTA 2. Pricing tables (B200, H100) by duration and GPU count 3. Blackwell blurb 4. "Proven in practice, not theory" (three cards) 5. "Start your enterprise AI journey" (three cards) 6. Closing CTA
- Verbatim excerpts:
  > Self-serve supercomputers
  > Production-ready NVIDIA HGX B200 or H100 clusters from 16 to 2,000+ NVIDIA GPUs. Fully optimized for AI training, fine-tuning, and inference at scale.
  > NVIDIA HGX B200 / 2 weeks – 1 year / 16 / $9.86
  > Proven in practice, not theory
  > Self-service reservations directly from the Lambda Cloud dashboard. Short-term and long-term contracts with POC environments available upon request.
  > Pay flat rates -- no lock-in, no ingress/egress fees.
- Proof devices: public per-GPU-hour pricing with volume tiers, compliance list.
- CTA(s): Talk to our team.
- Voice notes: Price is the proof. Reservation windows start at "2 weeks."
- Borrow / avoid for Nebius: Public, tiered per-GPU pricing with short terms is the product that wins gen-media startups (see Pika, Meshy, fal). Our M&E burst narrative has to answer this directly.

### Entry: 2 | Superclusters
- URL: https://lambda.ai/superclusters
- Date: observed 2026-09-28
- Audience / funnel stage: consideration, decision (labs, hyperscalers, enterprises)
- Structure: 1. H1 + subhead 2. "Do more with every watt" + datasheet 3. Five numbered features 4. GPU spec cards 5. Network fabric options 6. Storage 7. Managed K8s and Slurm 8. Partner line (NVIDIA, Supermicro, Dell) 9. Repeat hero CTA
- Verbatim excerpts:
  > Superclusters for frontier AI
  > Single-tenant, shared-nothing AI cloud from 4,000 to 165,000+ NVIDIA GPUs, purpose-built and production-ready for large-scale training and inference.
  > Do more with every watt
  > Pre-handoff burn-in and validation, plus built-in infrastructure redundancy for high availability
  > Lambda AI factories are engineered in partnership with NVIDIA, Supermicro, and Dell Technologies.
- Proof devices: spec sheets, partner names, datasheet PDF.
- CTA(s): Talk to our team, View Superclusters datasheet.
- Voice notes: Spec-dense, no customer proof on the page.
- Borrow / avoid for Nebius: The performance-per-watt framing is emerging. Avoid spec pages with no customer proof.

### Entry: 2 | Enterprise segment page
- URL: https://lambda.ai/enterprise
- Date: observed 2026-09-28
- Audience / funnel stage: consideration (enterprise)
- Structure: 1. H1 + subhead 2. "From pilot to production" 3. Co-engineer bullets 4. Six numbered partner reasons 5. Closing CTA
- Verbatim excerpts:
  > Scale fast. Stay secure.
  > Unlike general-purpose clouds, our systems are engineered for mission-critical AI, so models run faster in secure, reliable environments.
  > No hidden fees. No charges for data ingress or egress. Just clear, predictable pricing you can trust.
  > Talk to our team to reserve capacity tailored to your needs, your timeline, and your budget.
- Proof devices: compliance list only.
- CTA(s): Talk to our team.
- Voice notes: A two-beat headline and triplet close ("your needs, your timeline, and your budget").
- Borrow / avoid for Nebius: The "No hidden fees. No charges for ... Just ..." cadence is clean. The lack of proof is a weakness.

### Entry: 2 | "Compare" page (product ladder)
- URL: https://lambda.ai/cloud
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: 1. H1 2. Three product rungs, each with GPU range, term, SKUs and CTA
- Verbatim excerpts:
  > Supercomputers that scale with ambition
  > 1-8 NVIDIA GPUs, pay-as-you-go, starting at $0.50/hr. Available in minutes.
  > 16-2,000+ NVIDIA GPUs, from 1 week to 3 years. Fast access to interconnected clusters.
  > 4k-165k+ NVIDIA GPUs on 3+ year contracts. Single-tenant, caged clusters.
- Proof devices: ranges and terms.
- CTA(s): Create account, Talk to our team.
- Voice notes: A three-rung ladder, one line each. Very scannable.
- Borrow / avoid for Nebius: A one-screen product ladder by GPU count and term is a great template for Nebius deployment options.

### Entry: 11 | Lambda pricing page
- URL: https://lambda.ai/pricing
- Date: observed 2026-09-28
- Audience / funnel stage: decision
- Structure: 1. H1 + subhead + reserved-capacity line + two CTAs 2. 1CC pricing tables 3. Instances pricing tables by GPU count 4. (further tiers)
- Verbatim excerpts:
  > AI cloud pricing
  > Clear, straightforward pricing for Instances, 1-Click Clusters™, and Superclusters.
  > Contact us for reserved capacity at our lowest prices.
  > NVIDIA B200 SXM6 / 180 GB / 208 / 2900 GiB / 22 TiB SSD / $6.69
  > NVIDIA H100 SXM / 80 GB / 208 / 1800 GiB / 22 TiB SSD / $3.99
- Proof devices: transparent per-GPU list prices.
- CTA(s): Launch GPU instance, Talk to our team.
- Voice notes: Plain and short. The pricing does the persuading.
- Borrow / avoid for Nebius: Per-GPU-hour display is the market norm for developer-led buyers.

### Entry: 4 | Lambda customer stories index
- URL: https://lambda.ai/case-studies
- Date: observed 2026-09-28
- Audience / funnel stage: consideration
- Structure: 1. H1 + H2 + intro 2. Filters by Vertical (Drug Discovery, Generative AI, Video Generation, Physical AI, E-commerce) and Product 3. Story cards 4. CTA
- Verbatim excerpts:
  > Powering Innovation with AI & Accelerated Computing
  > Vertical / All Drug Discovery Generative AI Video Generation Physical AI E-commerce
  > How SPREEAI cut storage costs by more than 30x and doubled model FLOPs utilization with Lambda
  > Create a cloud account instantly to spin up GPUs today or contact us to secure a long-term contract for thousands of GPUs
- Proof devices: filterable story library with an explicit "Video Generation" vertical.
- CTA(s): Talk to our team.
- Voice notes: Metric-led headlines on newer stories, soft headlines on older ones ("Creating beyond limits").
- Borrow / avoid for Nebius: A "Video Generation" filter is a simple signal of vertical focus. Nebius should expose an M&E filter or tag on its customer stories.

### Entry: 4 | Pika customer story (video generation)
- URL: https://lambda.ai/customer-stories/pika
- Date: 2025-11-18 (page metadata)
- Audience / funnel stage: consideration (gen-video startups)
- Structure: 1. Title + subtitle + CTAs (talk, PDF download) 2. Metadata (customer, vertical, product) 3. Challenge (mission, scalability) 4. Solution (infrastructure, support, engagement) 5. Results 6. Several named quotes from the brand, finance and engineering leads
- Verbatim excerpts:
  > Creating beyond limits / How Pika Powers AI Video Generation with Lambda
  > Pika works with several cloud providers to get the computational power that they need, but they were looking for an additional partner to help them fill gaps beyond their multi-year contracts.
  > "As a startup we prioritize optionality, and that was hard to find in some of the other players in the market" (Ashley McEnery, Head of Finance and Operations)
  > Lambda provided Pika with real-time Slack support-Pika's preferred communication tool-for quick issue resolution
  > "The two really big things that have been wonderful for us are flexibility and optionality ... can't be locked into something because we don't know what's going to happen in the next three days, much less three years." (Lindsay Brillson, Head of Brand and Content)
  > "User count means that there is more inference demand. More inference demand means that compute demand will increase. That's just simple logic." (Karli Chen, Founding Engineer)
  > "they just want their videos fast, and we want to be able to give that to them." (Lindsay Brillson)
- Proof devices: named quotes from three functions. No hard metrics.
- CTA(s): Talk to our team, Download (PDF).
- Voice notes: Conversational, quote-heavy. Built around optionality, not performance.
- Borrow / avoid for Nebius: This is the additive M&E story in a competitor's own words (a secondary provider filling gaps next to multi-year contracts). Nebius stories should quote finance and ops buyers, not only engineers. Avoid metric-free results sections.

### Entry: 4 | Meshy customer story (3D generation)
- URL: https://lambda.ai/customer-stories/meshy
- Date: 2025-11-18 (page metadata)
- Audience / funnel stage: consideration (gen-3D, gaming-adjacent)
- Structure: 1. Title + subtitle + CTAs 2. Market context 3. Challenge (flexible GPU access) 4. 1CC discovery + 2x R&D 5. Solution (support: 12 hours down to 20 minutes) 6. Results 7. CEO quote
- Verbatim excerpts:
  > Powering industry-leading generative AI innovations / How Meshy advanced artistic innovations with Lambda's 1-Click Cluster
  > "Finding that many GPUs is not easy, especially if you want on-demand access on a week-to-week basis ... finding interconnected clusters is really hard."
  > 1CC sped Meshy's R&D turnaround time by 2x, cutting their months long experimentation time in half.
  > "In the past, our vendor's response time was like 12 hours. That's super long and slowed down our R&D process," ... Hu noticed their response time shrank from half a day to an average of about 20 minutes.
  > "Basically, I consider the Lambda team as part of our own team," (Dr. Ethan (Yuanming) Hu, CEO)
- Proof devices: R&D speed (2x), support response time (12 hours to 20 minutes), market-position claim.
- CTA(s): Talk to our team, Download.
- Voice notes: Narrative, founder-voiced. Support response time is a hero metric.
- Borrow / avoid for Nebius: Support SLA as proof (a before and after in minutes) resonates with gen-media startups. Borrow it if our register carries such data.

### Entry: 4 | fal customer story (image generation, AuraFlow)
- URL: https://lambda.ai/customer-stories/fal
- Date: 2025-11-18 (page metadata; PDF labelled 2024)
- Audience / funnel stage: consideration (gen-media platforms)
- Structure: 1. Title + subtitle + CTAs 2. Challenge (contract friction) 3. Pull-quote 4. Solution (1CC self-serve) 5. Results (weeks, not months) 6. Business impact 7. Trust and support
- Verbatim excerpts:
  > Giving back to the open-source community / How fal scaled training and inference with Lambda
  > How the hell are we going to train this in terms of the GPUs we need? Where are we going to find the GPUs? (Batuhan Taskaya, Founding Engineer)
  > "If I have a cool idea, I need like 22 GPU assets for a week, I don't want to wait four days to go into a sales meeting and then another four days [to finalize a contract and get going]"
  > fal was able to act quickly, releasing AuraFlow versions 0.2 and 0.3 in weeks rather than months.
  > "We trust Lambda with our most important assets. If our systems are down because of the GPU... our customers are angry. Having…sub 1-hour responses…is great"
- Proof devices: founder quotes, release-speed outcome, support response time.
- CTA(s): Talk to our team, Download.
- Voice notes: Keeps profanity and informal quotes, which signals authenticity.
- Borrow / avoid for Nebius: The anti-sales-cycle message ("I don't want to wait four days to go into a sales meeting") is the objection Nebius's sales-led motion must answer for gen-media builders.

### Entry: 4 | "How Lambda built a Hyperscaler cluster in 90 days"
- URL: https://lambda.ai/customer-stories/90-day-hyperscaler-cluster
- Date: 2025-11-18 (page metadata)
- Audience / funnel stage: decision (hyperscalers, large buyers)
- Structure: 1. Title + CTAs 2. Framing 3. Challenge (three bold constraints) 4. Solution by workstream (power, supply chain, deployment, network, provisioning, security)
- Verbatim excerpts:
  > When Lambda was asked to deliver thousands of GPUs as a hyperscale private cloud within just 90 days, the team knew exactly what they were getting into.
  > The result: a fully operational, enterprise-grade GPU infrastructure, delivered exactly as promised, ready to handle critical AI workloads from day one.
  > Delivered a fully isolated, single-tenant environment with no Lambda access to customer systems
- Proof devices: anonymized customer, timeline as the metric, execution detail.
- CTA(s): Talk to our team, Download datasheet.
- Voice notes: Operational, list-driven. The anonymized customer ("AI Hyperscaler") still reads as credible because of the detail.
- Borrow / avoid for Nebius: An anonymized story done right runs on process detail. It is useful where M&E customers will not be named.

### Entry: 7 | "How SPREEAI trains the model behind photorealistic virtual try-on"
- URL: https://lambda.ai/blog/how-spreeai-trains-the-model-behind-photorealistic-virtual-try-on
- Date: September 8, 2026 (23 min read)
- Audience / funnel stage: consideration (generative imaging, retail and advertising)
- Structure: 1. Product-moment hook (one photo, ten seconds) 2. "What the model has to get right" (pose, cloth, identity, texture) 3. Infrastructure 4. Inference optimization result (1.7x latency)
- Verbatim excerpts:
  > A shopper uploads one photo. Ten seconds later, they're looking at themselves wearing a garment from a brand's catalog, rendered photorealistically rather than approximated on an avatar.
  > a recent inference optimization that reduced per-request latency by 1.7x and more than halved peak memory usage.
  > Reviewers do not report that the texture entropy is off. They say the logo looks melted.
  > "It's supposed to be an N. Why does it have a carrot on top?" -- Mrinal Shukla, Head of Engineering, SPREEAI
- Proof devices: customer technical deep-dive, latency and memory metrics, figures.
- CTA(s): (not captured).
- Voice notes: Magazine-grade technical storytelling. Opens on the end-user moment, not the GPU. Customer voice is embedded.
- Borrow / avoid for Nebius: The best M&E-adjacent content in the set. It co-authors the customer's model story and lets the infrastructure appear only where it matters. A model for Nebius gen-media customer deep-dives.

### Entry: 7 | EdiVal-Agent: agentic evaluation for image editing models (research)
- URL: https://lambda.ai/blog/edival-agent-agentic-evaluation-image-editing
- Date: September 17, 2026
- Audience / funnel stage: developer adoption (image and video model researchers)
- Structure: 1. Why image-editing eval is hard 2. The research loop 3. EdiVal-Agent approach 4. Three dimensions (IF, CC, VQ) 5. Pipeline
- Verbatim excerpts:
  > Instruction-based image editing is becoming a core capability of multimodal foundation models.
  > For teams building these models, however, generating better images is only half the challenge. They also need to know whether the model is actually getting better.
  > In collaboration with The University of Texas at Austin, UCLA, and Microsoft, Lambda researchers developed EdiVal-Agent ... This work has been accepted as a conference paper at ICLR 2026.
- Proof devices: academic partners, ICLR acceptance.
- CTA(s): (research post).
- Voice notes: Researcher-to-researcher.
- Borrow / avoid for Nebius: In-house research on generative-media problems (image editing, 3D meshes at CVPR) builds credibility with model makers without any sales claims.

### Entry: 6 | MLPerf Inference v6.1 ("pioneering agent, VLM benchmarks")
- URL: https://lambda.ai/blog/mlperf-inference-v6.1
- Date: September 16, 2026
- Audience / funnel stage: consideration
- Structure: 1. Dek with two firsts 2. Framing 3. Results-at-a-glance table with a "Notes" column 4. Highlight 1: first VLM benchmark 5. System under test 6. Highlight 2: agentic inference (open division) with full methodology
- Verbatim excerpts:
  > First agentic workload on datacenter hardware in MLPerf, and the first model over a trillion parameters. Plus 8.85% more throughput on identical hardware since v6.0.
  > Only 8× B200 + Qwen3 VL submission; Offline is 28.5% faster than the fastest v6.0 submission
  > Our Server result of 64.624 queries/s ranks second of four submissions, in a field where the entire spread from first (64.63 q/s) to fourth (64.608 q/s) is a few hundredths of a query per second.
  > a workload profile that serves as a proxy for emerging use cases such as synthetic data generation and physical AI.
- Proof devices: MLPerf with round-over-round deltas, category firsts, open-division transparency.
- CTA(s): (not captured).
- Voice notes: Unusually candid (it admits second place and the tiny spread). Heavy methodology.
- Borrow / avoid for Nebius: Honest placement disclosure builds trust with technical buyers. "Only submission in configuration X" is a common small-field claim to treat with skepticism.

### Entry: 6 | MLPerf Inference v5.1 (includes Stable Diffusion XL)
- URL: https://lambda.ai/blog/lambda-mlperf-inference-v5.1
- Date: September 9, 2025 (updated November 5, 2025)
- Audience / funnel stage: consideration (enterprise inference)
- Structure: 1. Headline with number 2. Problem hook 3. Result summary 4. Bullets 5. Results table vs prior best 6. System under test 7. "Not just new silicon" 8. What it means (enterprise, startups) 9. Closing CTA
- Verbatim excerpts:
  > LLM performance up 15.4%: MLPerf v5.1 confirms NVIDIA HGX B200 on Lambda is built for enterprise inference
  > Inference at scale is still too slow. Large models often stall under real-world load, burning time, compute, and user trust. That's the problem we set out to solve.
  > stable-diffusion-xl / Offline / 32.57 Samples/s / 30.38 Samples/s / +7.2%
  > Server dipped -1.6% vs. the prior best but still matched the median
  > Lambda placed first or second in rankings across three MLPerf categories, standing out among a dozen top vendors.
  > Lambda GPU Cloud is ready. Is your stack keeping up?
- Proof devices: MLPerf table including a negative result, text-to-image benchmark (SDXL).
- CTA(s): Spin up a 1-Click Cluster or deploy a Private Cloud.
- Voice notes: Number in the headline, problem-first lede, a closing challenge question.
- Borrow / avoid for Nebius: The only image-generation (SDXL) benchmark marketing in the group, which is relevant to M&E. Publishing the negative delta adds credibility.

### Entry: 17 | Lambda at NVIDIA GTC 2026
- URL: https://lambda.ai/blog/lambda-at-gtc-2026-building-the-superintelligence-cloud
- Date: March 16, 2026
- Audience / funnel stage: awareness, consideration
- Structure: 1. Headline + dek 2. Four-part announcement summary 3. Vera CPU launch partner (why + spec bullets) 4. BlueField-4 STX partner 5. Bare Metal Instances (what you get, what we built differently) 6. GB300 Photonics Supercluster 7. Full-stack validation 8. GTC session CTAs
- Verbatim excerpts:
  > Models no longer just generate responses. They plan, call tools, run code, and interact with software environments in continuous feedback loops.
  > Virtualization overhead is not theoretical at this scale. It compounds.
  > At scale, the fabric is the system.
  > Lambda is leading one of the largest deployments of NVIDIA Quantum-X InfiniBand Photonics co-packaged optics switches to date, in an AI factory with 10,000+ NVIDIA GB300 GPUs.
  > We announced our work on NVIDIA CPO and next-generation networking fabrics in 2025. Now it's running in production.
  > That's how infrastructure moves from working in a lab to running in production.
- Proof devices: NVIDIA launch-partner status (Vera, STX, Fleet Intelligence EAP), deployment scale, GTC sessions.
- CTA(s): GTC session registrations.
- Voice notes: Aphoristic subheads ("the fabric is the system"). Each NVIDIA feature is tied to a workload reason.
- Borrow / avoid for Nebius: NVIDIA co-marketing that works: "early launch partner" plus "why it matters for your workload" plus a GTC session. Borrow the "announced in 2025, now running in production" follow-through line.

### Entry: 10 | Microsoft multibillion-dollar agreement press release
- URL: https://lambda.ai/blog/lambda-announces-multibillion-dollar-agreement-with-microsoft-to-deploy-ai-infrastructure-powered-by-tens-of-thousands-of-nvidia-gpus
- Date: November 3, 2025
- Audience / funnel stage: awareness (market, investors)
- Structure: 1. Headline + dek 2. Dateline 3. CEO quote 4. Demand context 5. "We believe" statement 6. Boilerplate
- Verbatim excerpts:
  > "We've been working with Microsoft for more than eight years, and this is a phenomenal next step in our relationship." (Stephen Balaban, CEO of Lambda)
  > We believe Lambda's push to deploy gigawatt-scale AI factories is supporting one of the most significant technological shifts in human history.
  > Lambda's mission is to make compute as ubiquitous as electricity and give everyone in America the power of superintelligence. One person, one GPU.
- Proof devices: hyperscaler as customer, relationship tenure.
- CTA(s): none.
- Voice notes: Grand historical framing, very short release.
- Borrow / avoid for Nebius: A hyperscaler buying from a neocloud supports the "additive, not displacement" market story. Avoid the "most significant shifts in human history" register.

### Entry: 10 | $926M term loan B closing (investor language on the marketing blog)
- URL: https://lambda.ai/blog/lambda-closes-926-million-senior-secured-term-loan-b-facility
- Date: August 27, 2026
- Audience / funnel stage: awareness (investors, enterprise credibility)
- Structure: 1. Headline + dek 2. Terms 3. Structure and security 4. Prior facility 5. CEO quote 6. Arrangers 7. Boilerplate 8. Forward-looking statements
- Verbatim excerpts:
  > the first broadly syndicated, investment-grade-rated term loan B completed by a private neocloud. Moody's assigned the Facility a Baa2 rating.
  > "An investment-grade rating on a term loan B signals that AI infrastructure has arrived as an investable asset class, standing alongside other contracted, income-producing assets." (Michel Combes, Chief Executive Officer of Lambda)
  > Lambda, the Superintelligence Cloud, is a leader in AI cloud infrastructure serving tens of thousands of customers.
- Proof devices: Moody's rating, bank syndicate, "first" claim.
- CTA(s): none.
- Voice notes: IR and finance register. Shows a CEO change (Michel Combes) versus Stephen Balaban in the Nov 2025 release.
- Borrow / avoid for Nebius: Financial durability as a buyer trust signal ("will they be around?") is creeping into marketing. Keep it on the IR channel, not product pages.

### Entry: 7 | "Build and buy: why the smartest AI teams do both" (POV)
- URL: https://lambda.ai/blog/build-and-buy-why-the-smartest-ai-teams-do-both
- Date: August 24, 2026
- Audience / funnel stage: awareness, consideration (CFO, enterprise AI leads)
- Structure: 1. Dek with thesis 2. Story of "tokenmaxxing" to budgeting 3. Reframe ("allocation") 4. "It's not build or buy. It's build and buy." 5. The 90/10 line 6. CFO economics with a chart 7. Upside of owning the model 8. "Choose both" + CTA
- Verbatim excerpts:
  > Not every workload needs a frontier model. The teams that want to keep costs predictable run open-weight models on compute they own, and save the frontier for the 10% that truly needs it.
  > Budgeting caps the wrong variable.
  > It's not "build or buy." It's "build and buy."
  > for 90% of people and 90% of tasks, open weights will do the job.
  > Reserved compute at a fixed dollar-per-GPU-per-hour is a known number for the term. An API bill moves with usage, and with price changes you don't control.
  > None of this is a knock on frontier models. They're exceptional, and for frontier work they're the answer.
  > To request a sizing conversation, talk to our team.
- Proof devices: an example lab (Noumena on one GB300 NVL72), a cost chart (not verified here).
- CTA(s): sizing conversation.
- Voice notes: Crisp contrarian thesis, short sentences, conceded counterpoint. Explicitly additive ("Choose both").
- Borrow / avoid for Nebius: The "and, not or" frame matches Nebius's additive stance. Borrow the conceded-counterpoint line ("None of this is a knock on ..."). Watch for "90/10" rules of thumb presented without a source.

### Entry: 19 | Lambda Research (grant program)
- URL: https://lambda.ai/research
- Date: observed 2026-09-28
- Audience / funnel stage: developer adoption (academics)
- Structure: 1. H1 + subhead + "Apply for a grant" 2. Research and mentorship 3. 2026 publications (CVPR, ICLR) cards
- Verbatim excerpts:
  > Shaping the future of AI development
  > Compute, community, and cutting-edge research for AI developers defining what's next
  > PixARMesh / Mesh-native autoregression for whole scenes from a single view, token-by-token.
  > Latent Particle World Models / Discovers objects and masks from raw video, predicts what happens next, no supervision.
  > CTA: "Apply for a grant"
- Proof devices: publication list with venues.
- CTA(s): Apply for a grant (Typeform).
- Voice notes: One-line paper summaries written as hooks.
- Borrow / avoid for Nebius: Grant amount (up to $5,000 per researcher) and startup credits (up to $7,500) come from third-party listings (not fetched, from search snippet). Several 2026 papers are 3D and video (mesh, world models), which gives Lambda indirect credibility with gen-media researchers.

### Entry: 16 | Analyst updates newsletter
- URL: https://lambda.ai/analyst-updates
- Date: observed 2026-09-28
- Audience / funnel stage: awareness (industry analysts, investors)
- Structure: 1. H1 2. One-line description 3. Signup form
- Verbatim excerpts:
  > Subscribe to analyst updates
  > A quarterly roundup of Lambda's company news: partnerships, product announcements, data center expansions, and company updates.
- Proof devices: none.
- CTA(s): subscribe.
- Voice notes: A dedicated analyst-relations channel sitting in the main nav.
- Borrow / avoid for Nebius: A quarterly analyst digest is a cheap way to stay in analyst ratings conversations (ClusterMAX, Gartner).

### Entry: 13 | NVIDIA GPU benchmarks (docs-as-marketing)
- URL: https://lambda.ai/gpu-benchmarks
- Date: observed 2026-09-28 (methodology still cites 2022 and 2023 runs)
- Audience / funnel stage: developer adoption (SEO)
- Structure: 1. H1 + subhead 2. Interactive benchmark tool (loads with JS) 3. Methodology 4. PyTorch versions 5. CTA
- Verbatim excerpts:
  > NVIDIA GPU benchmarks
  > GPU training/inference speeds using PyTorch®/TensorFlow for computer vision (CV), NLP, text-to-speech (TTS), etc.
  > Using throughput instead of Floating Point Operations per Second (FLOPS) brings GPU performance into the realm of training neural networks.
  > Lambda's PyTorch® benchmark code is available here.
- Proof devices: open-source benchmark code, methodology.
- CTA(s): Pricing, Talk to our team.
- Voice notes: Evergreen SEO asset. The methodology is dated.
- Borrow / avoid for Nebius: An open, reproducible benchmark hub is a strong developer magnet. Keep it current.

## Cross-company patterns in this group

**Headline formulas**
- Tagline plus category claim: "The Essential Cloud for AI™," "The Superintelligence Cloud." Both invent a category word rather than say "GPU cloud."
- Result-as-headline with a number: "Trains DeepSeek-V3 in Two Minutes," "LLM performance up 15.4%," "Up to 47% Lower total cost."
- Parallel second-person pairs (mostly Lambda): "You bring models. We bring compute." "Your supercomputer. Your rules." "Scale fast. Stay secure."
- Triplets (mostly CoreWeave): "Reliable. Transparent. Insightful." "Real workloads / Real observability / Real evidence." "See everything. Gain Insights. Act Instantly."
- Question headlines on decision assets: "What does AI infrastructure really cost?" "Is your AI infrastructure Platinum-rated?" "Is your stack keeping up?"
- M&E headlines borrow film language: "Lights. Camera. Inference." "Stress Less. Render More." "Creating beyond limits."

**Proof hierarchy (as they actually sequence it)**
1. Independent rating or benchmark (ClusterMAX, MLPerf, Artificial Analysis, Gartner, Signal65).
2. Operational receipts with coined metrics (goodput, ETTR, MTTF, MFU, "10,000 GPUs per week").
3. Logos and CEO or CTO video quotes (OpenAI, Mistral, IBM, Runway).
4. Customer story with a before and after (Meshy support 12 hours to 20 minutes, fal "weeks rather than months").
5. Industry citizenship for M&E (MovieLabs, TPN, ASWF, SVG, Lumiere award).

CoreWeave pastes the same proof paragraph into every press release. Lambda leans on price transparency and customer voice instead of ratings.

**Recurring phrases**
- "purpose-built for AI" / "not adapted" / "unlike general-purpose clouds" (both companies)
- "production-ready on day one" / "production, not a benchmark side cluster"
- "direct-to-expert support" (CoreWeave) versus "co-engineer with the very people building..." (Lambda)
- "no ingress/egress fees" (both, on every pricing surface)
- "the AI loop" (CoreWeave's coined narrative), "Join the race to superintelligence" (Lambda's standard close)
- "pioneers" (CoreWeave's name for its customers)

**Structural templates that repeat**
- Press release: dateline plus tagline, then customer framing in the customer's own category words, then vendor exec quote, then customer CTO quote, then stack detail, then the standard proof paragraph, then boilerplate.
- Benchmark blog: result lede, then why this benchmark is hard, then table, then under the hood, then "what this means for customers" by segment, then a POC CTA.
- Customer story (Lambda): Challenge, Solution, Results, with three or more named quotes from different functions (brand, finance, engineering) and a downloadable PDF.
- Branded evaluation program as the decision-stage CTA (CoreWeave ARENA: objectives, run, review, next-step plan).
- Rating-win post: explain how hard the test was, quote the analyst verbatim, translate into five customer benefits, show operational receipts.

**M&E specifics worth knowing**
- CoreWeave's M&E presence is real but lives off-domain (conductortech.com). It is rendering-first, adding LoRA training and inference, and multi-cloud (GCP, AWS). Its gen-media wins (Runway, Anam, NovelAI, Odyssey, MasterClass) surface through press releases and homepage quotes, not a vertical page.
- Lambda has no M&E page, but it has a "Video Generation" filter and three gen-media stories (Pika, Meshy, fal), plus SDXL MLPerf results and a virtual try-on deep-dive (SPREEAI). Its gen-media pitch is contract flexibility plus Slack support, not performance.
- In both, the gen-media buyer's quotes are about optionality, speed to iterate and support response time. They are rarely about GPU specs.

**Conflicts with the Nebius house style (clear, simple, powerful, evidence-led, no invented metrics, no em-dashes, additive not rip-and-replace)**
- Em-dashes are everywhere in both companies' copy (normalized in this file). Do not carry them into Nebius work.
- Unsourced or "up to" stat pillars (CoreWeave "10x," "50%," "Up to 96% More TFLOPs per dollar"). Their own share claims are inconsistent ("9/10" versus "eight of the leading 10"). Nebius should only quote register-backed metrics.
- Rip-and-replace comparisons against hyperscalers ("34% below AWS," "35X faster and 80% less expensive than legacy cloud providers," the Signal65 hyperscaler table). Nebius should frame burst and greenfield economics alongside incumbents instead. Lambda's "Build and buy" and Pika's "additional partner to help them fill gaps" are the additive models to follow.
- "Only" and "first" claims kept alive by narrowing the qualifier ("only three-time Platinum," "among cloud providers," "only 8× B200 + Qwen3 VL submission"). Nebius should claim Platinum plainly and avoid the same qualifier games.
- Grand aspirational framing ("one of the most significant technological shifts in human history," "vision to get to 3GW+") is off-register for a clear, evidence-led voice.
- Borrow, in contrast: footnoted metric definitions (Mission Control goodput), MLPerf entry-ID footnotes, honest negative deltas (Lambda SDXL -1.6%), a one-line-per-plan capacity guide, the one-screen product ladder, and customer stories quoting finance and ops buyers.
