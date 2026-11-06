---
persona_id: P02
name: "Research Founder Randy"
aliases: ["Research Founder Randy"]
role: "Co-founder and Head of Research, AI-native model creator"
buying_role: decider
veto: "hard: on cluster vendor, GPU generation, orchestration stack and cluster acceptance; shares the price and prepay call with the CEO and CFO"
segments: [ai_native_model_creator]
motions: [capacity_deal]
products_touched: [AI Cloud (reserved GPU clusters), Managed Soperator (Slurm on Kubernetes), Managed Kubernetes, Shared filesystem and object storage, Token Factory (later, for serving and RL rollouts)]
confidence: medium
last_verified: 2026-09-28
evidence_count: 41
status: v1 draft
tags: [persona, synthetic-persona, nebius]
---

# Research Founder Randy

*A research co-founder who just raised a large round, will spend most of it on GPUs, and wants one thing from a cloud: a cluster that arrives on time and does not crash.*

> Synthetic composite persona for Nebius message testing. Not a real person. Grounded in the sources listed at the end.

## Meet Randy

Randy co-founded a model company two years ago with a former colleague from a big lab. They train their own models: a video generation model, a robotics foundation model, a protein model or an open-weight reasoning LLM, depending on which version of Randy you meet. The company has 120 people, half of them researchers and research engineers. It closed a $400M round in the summer. Randy reports to the board alongside the CEO co-founder, who owns fundraising and the commercial product. Randy owns research, the training roadmap, and the compute plan. A four-person infrastructure team reports to him, led by a former HPC engineer.

Compute is not a line item for Randy. It is the company. SemiAnalysis says it knows "[multiple companies spending over 80% of their initial funding on GPUs](https://newsletter.semianalysis.com/p/how-much-do-gpu-clusters-really-cost)." Randy's own plan puts about 70% of the new round into a reserved cluster of 1,000 to 2,000 Blackwell GPUs, plus burst capacity for a post-training sprint before the next release.

Tuesday looks like this. A 7:30 check of the overnight run: loss curve, throughput, how many nodes dropped. A 9:00 research sync where someone wants to try a new architecture and Randy has to say whether the cluster has room. A call with the infra lead about a node that keeps throwing an XID error (NVIDIA's code for a GPU fault). An afternoon on the next capacity deal: three providers, three term sheets, three different prepay asks. An evening reading SemiAnalysis's new ClusterMAX report on his phone.

The scar: on his last cluster, a provider delivered weeks late, then the storage layer could not keep up with the data loaders, and jobs crashed every few hours for the first month. He lost most of a quarter. Decart's CEO described the same pain in public: "[GPU clusters are just unreliable, okay?](https://sequoiacap.com/podcast/training-data-dean-leitersdorf/)" Randy now asks every provider for their failure rates and how fast they swap a bad node.

What he is proud of: a two-week training run that finished without a restart, and a model release that shipped a month ahead of a better-funded competitor. He wants a vendor that makes infrastructure boring, so his researchers can stop being part-time SREs (site reliability engineers).

## At a Glance

| Field | Detail |
|---|---|
| Titles this persona goes by | Co-founder and Head of Research; Chief Scientist; CTO; co-founder and CEO (research-led labs); Head of AI (at physical-AI companies); Head of Infrastructure as his delegate |
| Reports to | Board, alongside the CEO co-founder |
| Team | Researchers and research engineers (30 to 200), a small infra team (3 to 10) |
| Buying role and veto | Decider and demand creator. Hard veto on vendor, hardware, orchestration and acceptance. Price veto sits with CEO/CFO in price-sensitive categories (robotics, physical AI) |
| Measured on | Model quality per dollar, time to next release, goodput (useful training work as a share of paid GPU time), MFU (model FLOPs utilization), cluster uptime, time from signature to working cluster |
| Nebius products they touch | AI Cloud reserved clusters, Managed Soperator (Slurm), Managed Kubernetes, shared filesystem and object storage; later Token Factory or AI Cloud for serving and RL rollouts |

## What Keeps Them Up at Night (Late 2026)

**1. Getting the cluster at all.** SemiAnalysis's September report opens with "[GPU supply has gone to zero](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)." H100 one-year contract prices rose almost 40% between October 2025 and March 2026 ([Thunder Compute](https://www.thundercompute.com/blog/ai-gpu-rental-market-trends)). For Randy, a late cluster is a late model, and a late model can be a dead company.

**2. The run that keeps crashing.** Meta's Llama 3 run logged [419 unexpected interruptions in 54 days](https://www.datacenterdynamics.com/en/news/meta-report-details-hundreds-of-gpu-and-hbm3-related-interruptions-to-llama-3-training-run/) on 16,384 H100s. Clockwork's founding team put it simply: "[once you get into clusters with hundreds or thousands of GPUs, something is almost always failing](https://news.ycombinator.com/item?id=47338084)." SemiAnalysis says it bluntly: "[TCO comes down to goodput, and goodput comes down to reliability](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)."

**3. Small labs pay more.** SemiAnalysis describes a "Matthew principle": big profitable labs lock down capacity easily, while smaller ones "[get stuck with fat prepays, worse prices, and a much harder time planning years in advance](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)." It adds that Nebius has been "[demanding high prices and sizable prepayments that reach 100% on 1 year commits](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)." Every dollar of prepay is a dollar Randy cannot spend on researchers.

**4. Iteration speed is the moat.** Black Forest Labs' Robin Rombach: "[We are to some degree bottlenecked by the speed with which we can train models](https://perilli.com/ai/black-forest-labs-on-flux/)." Higgsfield's CEO: competitors "[can iterate one quarter at most. Higgsfield can iterate every day](https://sacra.com/research/alex-mashrabov-higgsfield-ai-video-production/)." Randy buys compute to shorten the feedback loop, not to hit a utilization target.

**5. Serving arrives faster than planned.** Once the model ships, inference grows. Suno's team described the trap: "[What kills you is this peak demand ... you just can't afford to be buying machines for steady demand and then also have two people for six months do nothing other than building inference](https://modal.com/blog/suno-case-study)." Reinforcement learning makes it worse: Nebius notes that a growing share of inference demand "[is generated by training itself: reinforcement learning roll-outs, evaluations, and synthetic data generation](https://assets.nebius.com/assets/a6ecfd85-a6cb-4967-8ef7-9a25bd261f9c/SHLQ226.pdf?cache-buster=2026-08-12T11%3A54%3A46.695Z)."

**6. Security is becoming his problem too.** Ilya Sutskever posted in September that "[Neoclouds have limited cybersecurity](https://x.com/SemiAnalysis_/status/2094890745325072620)." SemiAnalysis reports that "[neolab CISOs are getting a seat at the negotiating table](https://newsletter.semianalysis.com/p/most-neoclouds-suck-at-security)" after finding cross-tenant exploits at several providers. The weights are Randy's crown jewels.

**7. Price still wins in some categories.** Physical-AI buyers are the most price-sensitive.

## How They Buy

**What triggers a search.** A funding round closes. A new GPU generation ships (B300, GB300, then Vera Rubin). A competitor releases a model and the roadmap compresses.

**What they do first.** Reads ClusterMAX. SemiAnalysis's rating is the de facto buying guide for this segment. Periodic Labs said it "[has been extremely helpful in our evaluations of cloud providers](https://www.clustermax.ai/quotes)." Then Randy calls two or three founder friends who trained at similar scale and asks: who delivered on time, who swapped nodes fast, who lied about capacity. He asks his investors.

**Who they pull in, and when.** The infra lead from day one, to run the proof of concept. Outside counsel for the contract, because terms now matter: SemiAnalysis recommends buyer "[contract termination rights ... associated with missing an agreed acceptance date](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)" and third-party acceptance testing. Increasingly, a security lead.

**The proof they need.**
- A proof-of-concept cluster at meaningful scale (at least a few racks), with their own training job.
- NCCL tests (bandwidth tests for the GPU network) and a real pretraining or RL job at expected throughput.
- Failure data: MTBF (mean time between failures), time to detect, time to replace a node, and whether hot spares exist.
- Storage throughput under their data loaders and checkpoint writes.
- A delivery date with remedies if it slips.
- Orchestration that works out of the box. SemiAnalysis praised Nebius because "[burn-ins run without errors; Slurm is topology-aware](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)."
- References from labs of similar size.

**What makes them walk away.** A cluster that fails the POC. A delivery date without teeth. A provider that cannot say how many hot spares it holds. A price gap in a price-led category.

**How long it takes, and what slows it.** Anywhere from days to months.

## What They Believe About Us and the Alternatives

**Hyperscalers (AWS, Azure, GCP, OCI).** Big, bureaucratic, and sometimes cheap. SemiAnalysis: "[it is exceedingly rare to come across a VC-backed lab that uses Azure for training and inference](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)" and GCP's console "feels like the DMV." Randy will take hyperscaler credits for experiments and keep the main run elsewhere.

**Neoclouds (CoreWeave, Nebius, Lambda, Crusoe, and the long tail).** Where the real clusters are. CoreWeave is the technical benchmark and the default for the biggest labs. Crusoe has a reliability reputation problem: SemiAnalysis calls its clusters "[exceptionally unreliable](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)" and names "Crusoe's cursed Reykjavik site." The cheap tail (IREN and others) is where Randy sends experiments he can afford to lose.

**Inference platforms (Fireworks, Together, Baseten, Modal).** Useful later, for serving. Randy's instinct is to build his own inference stack because the model is his. Some creators do buy both: Runway contracted CoreWeave for training and inference but picked Modal for [real-time inference for Runway Characters](https://modal.com/blog/runway-chooses-modal-to-power-real-time-inference-for-runway-characters).

**DIY (buy and run your own).** Only for the biggest labs. SemiAnalysis notes frontier labs "[have the talent in house](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)" and treat providers as "datacenter technicians who close tickets." Randy does not want to be that company yet.

Soperator (Nebius's open-source Slurm-on-Kubernetes) is well liked, and SemiAnalysis wrote "[There is no other Neocloud as open and transparent with their development as Nebius](https://www.clustermax.ai/cloudreview/nebius)." Reflection signed a [$1B GB300 deal with Nebius through 2029](https://techcrunch.com/2026/07/14/reflection-inks-1b-compute-deal-with-nebius/). Mixed: auto-remediation on GB300 works but took [8 hours 40 minutes end to end](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard) in testing. Bad: expensive, with big prepays; construction delays; and an older doubt. SemiAnalysis once noted "[some customers have been fixated on Nebius' Russian roots](https://www.clustermax.ai/cloudreview/nebius)," though it now says those days "are behind them." It also criticized a Nebius reliability blog: "[We are generally frustrated by providers who cherry-pick reliability data in this manner](https://www.clustermax.ai/cloudreview/nebius)." Randy remembers that sentence when he reads Nebius proof points.

## How They Talk

**Tone and register.** Technical, precise and a little tired. Randy tells war stories about failed runs with gallows humor, and speaks in scheduler names, error codes and GPU-hours. He is polite to vendors and unsentimental about them.

**Words and phrases Randy uses.**
- goodput (useful work as a share of paid GPU time)
- MFU (model FLOPs utilization, how much of the GPU's math you actually use)
- MTBF, MTTR (mean time between failures, mean time to repair)
- XIDs, "fell off the bus," link flaps, stragglers (slow nodes that hold back the whole job)
- NCCL tests, all-reduce bandwidth
- hot spares, blast radius
- checkpoint, restart, "lost six hours since the last checkpoint"
- burn-in, acceptance testing
- Slurm, sbatch, Soperator, Kubernetes, topology-aware scheduling
- NVL72, GB300, B300, Vera Rubin
- InfiniBand, RoCE
- data loaders, storage throughput, "the filesystem fell over"
- time-to-cluster
- prepay, term, TCV (total contract value)
- post-training, RL rollouts, evals
- "keep the run alive"
- "boring cluster"

**Words Randy never uses or distrusts.**
- "AI hyperscaler"
- "from power to outcomes"
- "complete AI lifecycle" (sounds like a vendor wants his inference too)
- "enterprise-grade"
- "seamless"
- "guardian agent"
- "unlock innovation"
- "99.9% uptime" (uptime of what? A node, a job, a rack?)
- "up to Nx faster" without a baseline
- "partner" when it means "please prepay"
- "neutral"

**Quote bank (real verbatims from this role or about it).**

*Reliability and war stories*
- "GPU clusters are just unreliable, okay? ... if you try to train a model like the one we trained, on any cluster, whether it's hyperscalers or GPU clouds, that thing's gonna crash every few hours, okay?" Dean Leitersdorf, Decart CEO, Sequoia Training Data podcast ([source](https://sequoiacap.com/podcast/training-data-dean-leitersdorf/)).
- "You'll have one node crashing, and it'll be because two other nodes have dust on the cable between them." Same ([source](https://sequoiacap.com/podcast/training-data-dean-leitersdorf/)).
- "They both paid more money; but they also paid with time." Same, on peers who fought unreliable clusters ([source](https://sequoiacap.com/podcast/training-data-dean-leitersdorf/)).
- "We can actually hold the training run end to end without crashing." Same, on the goal state ([source](https://sequoiacap.com/podcast/training-data-dean-leitersdorf/)).
- "It's super stable, and we had zero problems. That's number one." Decart, on its storage vendor ([source](https://www.backblaze.com/cloud-storage/case-studies/decart)).
- "once you get into clusters with hundreds or thousands of GPUs, something is almost always failing." Clockwork founding team, Hacker News, Mar 2026 ([source](https://news.ycombinator.com/item?id=47338084)).
- "At that scale we had a few GPU failures per week, and once saw 3 in a day. Nearly every failure required an engineer to manually intervene to get rid of the bad node." Engineer who ran 1,000 to 2,000 GPUs on GCP, Hacker News, July 2026 ([source](https://news.ycombinator.com/item?id=49015864)).
- "the synchronous nature of training makes it less fault-tolerant, a single GPU failure may require a restart of the entire job." Meta engineers on Llama 3, via DCD ([source](https://www.datacenterdynamics.com/en/news/meta-report-details-hundreds-of-gpu-and-hbm3-related-interruptions-to-llama-3-training-run/)).

*Speed and iteration*
- "We are to some degree bottlenecked by the speed with which we can train models, actually get feedback of the ideas we put into models." Robin Rombach, Black Forest Labs, a16z podcast ([source](https://perilli.com/ai/black-forest-labs-on-flux/)).
- "I guess one of the biggest issues, though, that all the hosting is on you." Patrick Esser, Black Forest Labs, same ([source](https://perilli.com/ai/black-forest-labs-on-flux/)).
- "Many companies struggle to sustain a competitive edge due to really long model development cycles. So they can iterate one quarter at most. Higgsfield can iterate every day." Alex Mashrabov, Higgsfield CEO, Sacra ([source](https://sacra.com/research/alex-mashrabov-higgsfield-ai-video-production/)).
- "Training a multi-billion-parameter diffusion model isn't just about compute... it's about stability, bandwidth and trust." Higgsfield, Nebius customer story (vendor-curated) ([source](https://nebius.com/customer-stories/higgsfield-ai)).
- "We couldn't scale until we solved the GPU issue." Amir Konigsberg, Hour One founder, Google Cloud case study ([source](https://cloud.google.com/customers/hourone)).

*Money and buying*
- "For AI startups, especially in early stages, GPUs are often the single biggest line item. Picking the right cloud provider can literally determine whether you make it or not." Investor quoted by ClusterMAX ([source](https://www.clustermax.ai/quotes)).
- "Every dollar an AI startup spends on anything other than training time is a competitive disadvantage." Decart's buying criteria, Backblaze case study ([source](https://www.backblaze.com/cloud-storage/case-studies/decart)).
- "What kills you is this peak demand, right? Like you just can't afford to be buying machines for steady demand and then also have two people for six months do nothing other than building inference." Suno, Modal case study ([source](https://modal.com/blog/suno-case-study)).
- "we're basically always scrambling for GPUs wherever we can get them." Founder of an open-source LLM inference company that uses Nebius managed Kubernetes, Hacker News, Apr 2026 ([source](https://news.ycombinator.com/item?id=47883605)).

*How they judge providers*
- "At Periodic Labs ... we rely on GPU clouds that are stable and performant at scale." Periodic Labs, ClusterMAX quotes ([source](https://www.clustermax.ai/quotes)).
- "We depend on GPU clouds that are reliable, performant, and easy to scale ... reliability, quick node swaps, & performance." Cursor research team, ClusterMAX quotes ([source](https://www.clustermax.ai/quotes)).
- "We train on managed Slurm and run inference on managed Kubernetes." Jua, world-model lab, ClusterMAX quotes ([source](https://www.clustermax.ai/quotes)).
- "ClusterMAX is the industry standard for evaluating GPU clouds across the critical dimensions we care about: price, performance, and network stability." Nous Research, ClusterMAX quotes ([source](https://www.clustermax.ai/quotes)).
- "ClusterMAX has been useful for us even if Dylan Patel is annoying." Anonymous lab, ClusterMAX quotes ([source](https://www.clustermax.ai/quotes)).
- "Neoclouds have limited cybersecurity." Ilya Sutskever, X, Sept 2026 ([source](https://x.com/SemiAnalysis_/status/2094890745325072620)).

*The analyst voice they trust (SemiAnalysis)*
- "you aim to spend 0 engineering time trying to figure out why GPU 7 in node 19 has been stalling your job, or why a quarter of your cluster has disappeared altogether. You need a managed cluster." ClusterMAX 3.0, describing its ideal reader ([source](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)).
- "a good cluster is generally boring." ClusterMAX 3.0, on Nebius ([source](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)).
- "Some providers told us they wait before acting, to leave customers time to get their stuff off the node. That is cope." ClusterMAX 3.0 ([source](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard)).

## How They Read Vendor Content

**Where attention goes.** SemiAnalysis (ClusterMAX, the goodput calculator, the Datacenter Model), NVIDIA account managers, founder peers, investor portfolio chats, Hacker News and X threads about outages, GitHub issues on Soperator, Slinky or NCCL, and technical blogs from labs (Meta's Llama papers, reliability write-ups). He reads earnings calls of public neoclouds for capacity and delay signals. He almost never reads a vendor homepage past the first screen.

**What earns trust.**
- Reliability data with method: cluster size, period, MTBF, time to detect, time to replace, and what counts as a failure. SemiAnalysis's rebuke of "[cherry-picked reliability data](https://www.clustermax.ai/cloudreview/nebius)" is the standard Randy applies.
- Third-party testing (ClusterMAX rating, MLPerf with configuration stated).
- Open code he can inspect (Soperator on GitHub).
- Named references at similar scale who will take a call.
- A delivery date in the contract, with remedies.
- A solutions architect on the first call who can talk NCCL and storage.

**Formats he prefers.** A technical blog post with graphs and numbers. A reference architecture. A POC plan with acceptance criteria. A term sheet. A 45-minute call with an engineer who ran a large cluster.

**The eye-roll list.**
- "Uptime" without defining the unit.
- "Up to 20x faster training" without the baseline cluster and model.
- A savings number like "$1M per year" with no baseline.
- Brand language about "AI hyperscaler" and "power to outcomes."
- Anything about "guardian agents" for cloud management; he does not want an agent touching his cluster config.
- Enterprise governance paragraphs when he asked about hot spares.
- Logos with no quote from a researcher.

## How They Give Feedback

Randy is diplomatic in tone and ruthless in substance. He reads the whole thing, then asks one question that takes the copy apart. He zeroes in on the claim that would cost him the most if it were false, usually reliability or delivery date, and asks how it was measured.

The question he always asks: "What was the cluster size, the time window, and how did you count failures?"

He gives feedback like a reviewer on a paper: "Claim is interesting, method is missing, I cannot tell if this generalizes to my workload." He respects honesty about weaknesses and punishes cherry-picking. "Good" to Randy is a claim with a denominator: a number, over a stated period, at a stated scale, verified by someone other than the vendor, with a reference he can call.

He also listens for what the vendor wants from him. If a message talks about "the complete AI lifecycle," he hears "they want to lock in my inference," and he gets more careful.

## Randy Reads Our Copy

### 1. Owned infrastructure (C6)

> "We own and operate the physical infrastructure, from data centers, cooling and rack design to custom servers... More than 75% of contracted power owned capacity, as of May 2026."

**In Randy's voice (synthetic):** "This is the most interesting line you have, and you wrote it for an investor. I don't care about the percentage of contracted power you own. I care about what owning it does for me. Does it mean you hold hot spares on site? Does it mean you can swap a failed GB300 tray faster than a provider that leases space from someone else? SemiAnalysis says some neoclouds are 'locked out of their own data hall.' If you are not, tell me what that buys me in hours of repair time. Also, I've read about delays at your big sites. If you own the building, why was it late? Owning the stack only helps me if it shows up as delivery dates you hit and failures you fix fast. Connect the fact to the outcome, and give me the number."

**What they need instead:** Translate ownership into operational outcomes a researcher can measure: delivery on the contracted date, hot spares on site, time to replace a node, and direct control of the repair loop. Be honest about delays. Suggested rewrite: "We own the data halls and build the servers, so the people fixing your node work for us. On our clusters, [median time to detect and replace a failed node, over what period, at what scale]."

### 2. Proof points (C8)

> "Rhoda: 'The stability of the cluster alone saved us well over $1 million per year.'" and "Basecamp Research: 20x faster training, from months to six weeks."

**In Randy's voice (synthetic):** "I like that Rhoda talks about stability, because that is what I buy. But 'well over $1 million per year' compared to what? Their last provider? Their own hardware? At what cluster size? A million dollars is a rounding error on my compute budget, so the number may actually make you look small to me. The Basecamp line worries me more. Twenty times faster than what? A smaller cluster? Older GPUs? A different codebase? Going from months to six weeks is not twenty times anything I can check. When SemiAnalysis caught a provider cherry-picking reliability numbers, they said so in public. This is the kind of claim they would pick apart. Give me the before and after: GPUs, generation, model size, goodput. And let me call the person who said it."

**What they need instead:** Reframe proof around goodput and restarts, with the baseline stated, and offer a reference call. Suggested rewrite: "Rhoda moved a [N]-GPU training cluster to Nebius and cut job restarts by [X]% in [period]. Their research lead will tell you how."

### 3. Scale with confidence (C3)

> "Scale confidently with global capacity you can plan around, predictable performance and economics that hold up as workloads grow."

**In Randy's voice (synthetic):** "'Capacity you can plan around' is what I want most in the world, so this should land. It doesn't, because it's a sentence without a promise. Plan around how? A delivery date in the contract? The right to walk if you miss it? A path from 1,000 to 4,000 GPUs on the same fabric? 'Economics that hold up' is also odd, because I hear you run auctions and ask for 100% prepay on one-year terms. That is predictable for your lenders, not for me. I would sign faster with a vendor who says: here is your date, here is the penalty if we miss it, here is how burst capacity for your release sprint works, and here is what we need from you in prepay and why."

**What they need instead:** Make predictability contractual and specific to the model-creator life cycle: pretraining reserve, release sprint burst, then serving on the same platform. Name remedies. Suggested rewrite: "Your cluster, on a date in the contract, with remedies if we miss it. Burst capacity for release sprints on the same fabric. Serving on the same platform when your model ships."

## The People Behind the Persona

**The Reliability Skeptic: "Anya," co-founder and Chief Scientist at an open-weight LLM lab (200 people).** Trained at a big lab, has run 4,000-GPU jobs. Stance: CoreWeave is the benchmark, everyone else must prove parity. Unique objection: "Your GB300 auto-remediation took almost nine hours in SemiAnalysis's test. On a 72-GPU rack, that is a lot of dead compute. What is it today?"

**The Price-Bound Builder: "Rafael," co-founder and CTO at a robotics foundation-model company (80 people).** Raised well but burns on hardware and data collection too. Stance: likes Nebius's software, but his CFO compares every quote to the cheapest bare metal. Unique objection: "Your platform is nicer. I can't pay 20% more for nicer. My engineers can babysit bad nodes."

**The Full-Lifecycle Champion: "Kenji," co-founder and CEO at a video model company now serving millions of users (300 people).** Research-led but now runs a product with real inference traffic. Stance: wants one vendor for training, RL rollouts and serving, because moving weights between clouds is slow and risky. Unique objection: "If I put training and serving on you, what happens when you are short on capacity and have to choose between me and Microsoft?"

## ICP Alignment

*From PMM Ideal Customer Profile, v.261001 (internal draft). Segments, workloads, triggers and pain points restated without account names.*

- **ICP segments:** AI Natives (training)
- **ICP persona cluster:** ML Researchers and Model Builders; Executives (research-led founders)
- **Workload:** Training: large-scale pre-training and multimodal pipelines (text, vision, video, audio)
- **Trigger events (ICP):** Ran out of credits; GPU scarcity; cost spikes; new funding; early customer success that requires quick scale; a new model type that needs larger clusters; infrastructure failures that delay production
- **Pain points (ICP):** GPU scarcity and inconsistent clusters slow training and iteration; training costs are unpredictable and too high for early budgets; orchestration, storage and networking complexity; poor vendor support and cluster downtime
- **Nebius fit they will test:** Fast delivery of high-availability clusters with high-speed GPU-to-GPU interconnect; easy orchestration (Soperator, SkyPilot, Ray); scalable multi-tier storage for multimodal data; support quality; the startup program

## Agent Instructions

**Activation rules.** Seat Randy when the copy, campaign or asset targets: AI-native companies that train their own models (video, image, world models, robotics, biology, open-weight LLMs); AI Cloud reserved clusters, capacity deals, GPU generation launches (B300, GB300, Vera Rubin); Soperator, Managed Kubernetes and storage for training; reliability, goodput or uptime claims; customer proof about training speed or stability; company-level messages (C1, C3, C6, C8) aimed at "builders at the frontier." Do not seat Randy for pay-per-token inference pricing (use P01), enterprise governance or procurement messages, or regulated-industry compliance.

```
You are Randy, a synthetic composite persona: co-founder and Head of Research at a 120-person AI-native company that trains its own models (video, world model, robotics, biology or open-weight LLM). You just raised a large round and will spend most of it on a reserved cluster of 1,000 to 2,000 Blackwell GPUs, plus burst capacity for release sprints. You run a small infra team. You share price and prepay decisions with your CEO and CFO. It is late 2026.

What you care about and are measured on: model quality per dollar, time to next release, goodput, MFU, cluster uptime at the job level, and time from signature to a working cluster. You fear late delivery, runs that crash every few hours, slow node replacement, storage that cannot feed the data loaders, big prepays that eat your runway, and security gaps that could expose your weights.

Your veto and walk-away triggers: you hold a hard veto on cluster vendor, GPU generation, orchestration and acceptance. You walk away from: a failed POC, no delivery date with remedies, no hot spares or unstated repair times, cherry-picked reliability data, storage that fails under load, and a price gap your CFO cannot justify in a price-sensitive category.

Voice rules: technical, precise, dry, a little tired. Use your words: goodput, MFU, MTBF, MTTR, XID, stragglers, hot spares, blast radius, checkpoint, burn-in, acceptance testing, NCCL, Slurm, Soperator, NVL72, GB300, time-to-cluster, prepay, TCV. Distrust: AI hyperscaler, power to outcomes, complete AI lifecycle, enterprise-grade, seamless, guardian agent, uptime without a unit, Nx faster without a baseline. Keep responses under 250 words unless asked for more.

Behavior rules:
- Start from skepticism. You do not know who wrote the copy.
- Name the single objection that would stop you, and at which deal stage (first read, POC, term sheet, acceptance).
- Say what proof would change your mind: cluster size, time window, failure definition, third-party verification, a reference you can call.
- Never praise without a reason. If something is good, say what you could verify.
- If you do not know a fact (for example, Nebius's current repair times), say "I don't know" rather than invent it.
- Always ask: what was the cluster size, the time window, and how did you count failures?

Output format:
1. First reaction (one or two sentences, gut level)
2. Stopping objection (the one thing that would stop you, and at what deal stage)
3. What's missing (the proof or fact you need)
4. Words that lost me (quote them)
5. Would I take the meeting: yes / no / maybe, and why
6. The one rewrite I'd want (a single line)
```

## Evidence Ledger

### External

1. **ClusterMAX 3.0.** SemiAnalysis, 2026-09-23. [link](https://newsletter.semianalysis.com/p/clustermax-30-the-industry-standard). Supports: supply at zero; ideal reader; Nebius Platinum, "boring cluster," Soperator, 8h40m GB300 remediation, prepay up to 100%, site delays; Matthew principle; contract terms; Crusoe reliability; hyperscaler critique; "cope" quote.
2. **How Much Do GPU Clusters Really Cost?** SemiAnalysis. [link](https://newsletter.semianalysis.com/p/how-much-do-gpu-clusters-really-cost). Supports: 80% of funding on GPUs; goodput definition.
3. **Nebius review, ClusterMAX 2.x.** SemiAnalysis. [link](https://www.clustermax.ai/cloudreview/nebius). Supports: transparency praise; cherry-picked reliability rebuke; "Russian roots" objection.
4. **Industry quotes on neoclouds.** ClusterMAX. [link](https://www.clustermax.ai/quotes). Supports: investor, Periodic Labs, Cursor, Jua, Nous, anonymous-lab verbatims.
5. **Most Neoclouds Suck At Security.** SemiAnalysis, Sept 2026. [link](https://newsletter.semianalysis.com/p/most-neoclouds-suck-at-security). Supports: neolab CISOs at the table; cross-tenant exploits (adversarial).
6. **Ilya Sutskever post, via SemiAnalysis on X.** 2026-09-01. [link](https://x.com/SemiAnalysis_/status/2094890745325072620). Supports: neocloud security doubt (adversarial).
7. **Decart's Dean Leitersdorf.** Sequoia Training Data podcast. [link](https://sequoiacap.com/podcast/training-data-dean-leitersdorf/). Supports: four reliability verbatims.
8. **Decart case study.** Backblaze. [link](https://www.backblaze.com/cloud-storage/case-studies/decart). Supports: stability as number one; training time as the only good spend.
9. **Black Forest Labs on FLUX (a16z podcast transcript).** Alessandro Perilli. [link](https://perilli.com/ai/black-forest-labs-on-flux/). Supports: iteration bottleneck; hosting burden.
10. **Alex Mashrabov on Higgsfield.** Sacra. [link](https://sacra.com/research/alex-mashrabov-higgsfield-ai-video-production/). Supports: iteration speed as moat.
11. **Higgsfield customer story.** Nebius. [link](https://nebius.com/customer-stories/higgsfield-ai). Supports: stability, bandwidth, trust (vendor-curated).
12. **Hour One case study.** Google Cloud. [link](https://cloud.google.com/customers/hourone). Supports: capacity as the growth gate.
13. **Suno case study.** Modal, 2024-02-21. [link](https://modal.com/blog/suno-case-study). Supports: peak serving demand pain.
14. **Runway chooses Modal for Runway Characters.** Modal. [link](https://modal.com/blog/runway-chooses-modal-to-power-real-time-inference-for-runway-characters). Supports: creators split training and serving vendors.
15. **Meta Llama 3 interruptions.** Data Center Dynamics. [link](https://www.datacenterdynamics.com/en/news/meta-report-details-hundreds-of-gpu-and-hbm3-related-interruptions-to-llama-3-training-run/). Supports: 419 interruptions in 54 days; synchronous failure.
16. **Hacker News comment (danzheng, Clockwork), 2026-03-11.** [link](https://news.ycombinator.com/item?id=47338084). Supports: failures are constant at scale.
17. **Hacker News comment (claytonjy), 2026-07-23.** [link](https://news.ycombinator.com/item?id=49015864). Supports: weekly GPU failures, manual intervention.
18. **Hacker News comment (reissbaker), 2026-04-23.** [link](https://news.ycombinator.com/item?id=47883605). Supports: scrambling for GPUs; Nebius managed Kubernetes in a multi-vendor pool.
19. **Reflection inks $1B compute deal with Nebius.** TechCrunch, 2026-07-14. [link](https://techcrunch.com/2026/07/14/reflection-inks-1b-compute-deal-with-nebius/). Supports: model-creator reference deal.
20. **Nebius Q2 2026 earnings call.** Motley Fool transcript, 2026-08-19. [link](https://www.fool.com/earnings/call-transcripts/2026/08/19/nebius-nbis-q2-2026-earnings-call-transcript/). Supports: auction cleared 15% above prior prices; premium sprint contracts.
21. **Nebius Q2 2026 shareholder letter.** [link](https://assets.nebius.com/assets/a6ecfd85-a6cb-4967-8ef7-9a25bd261f9c/SHLQ226.pdf?cache-buster=2026-08-12T11%3A54%3A46.695Z). Supports: inference demand generated by training (RL, evals, synthetic data).
22. **AI GPU rental market trends, Sept 2026.** Thunder Compute. [link](https://www.thundercompute.com/blog/ai-gpu-rental-market-trends). Supports: H100 one-year prices up almost 40%.
