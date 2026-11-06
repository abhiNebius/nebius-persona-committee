---
title: Playbook - Product and Solution Pages
asset_types: [2]
created: 2026-09-28
status: draft for approval
evidence_base: 37 entries across 14 companies (AWS 5, Google Cloud 3, Azure 2, OCI 2, fal 2, Replicate 1, Baseten 2, Together AI 2, CoreWeave 3, Lambda 5, Crusoe 3, Nscale 2, DigitalOcean 3, OVHcloud 2)
---

# Playbook - Product and Solution Pages

Scope: pages for one product (GPU clusters, Managed Soperator, Managed Kubernetes, Serverless AI Jobs and Endpoints, Token Factory, storage) and workload-led solution pages (for example "video generation", "text-to-speech", "training"). Industry pages are Playbook 03; pricing is Playbook 11.

## 1. Job of this asset

- **Reader:** the AI Builder evaluating a specific capability: ML engineer, research lead, infra or platform owner. The Enterprise AI Leader skims the proof and FAQ.
- **Stage:** consideration to decision. Visitors arrive from the nav, docs, search, or a link in a seller email.
- **The one belief:** "This product does the specific job my workload needs, it works with the tools I already use, and there is evidence it holds up."
- **The one action:** start (console, docs, a scoped evaluation) or book a technical conversation.

## 2. What the market does, by tier

**Hyperscalers (AWS, Google Cloud, Azure, OCI). 12 entries.**
- Spec-first instance pages with carefully caveated multipliers against their own prior SKUs (AWS P6: "over 20x the compute ... compared to P5en instances"), spec tables and several "getting started" paths.
- The best-written pages are job-to-be-done pages: Google AI Hypercomputer is organized as train / serve / operate, with a number on every card; AWS HyperPod runs pain card, statistic, then product number; AWS Trainium uses a persona-by-persona SDK section.
- Trust lines about data: "Bedrock never stores or uses your data to train models" (AWS); "Your data is yours, never used to train other models." (Azure).
- M&E versions: gen-media shows up as a named first-paragraph workload ("video and image generation" on AWS P5), as gen-media customers on infra pages (Luma, TwelveLabs, Stability AI on HyperPod; Lightricks on TPU; HyperCinema on Azure AI infrastructure) and as OCI's "You don't pay extra for..." inclusions line.

**Specialist GPU clouds (CoreWeave, Lambda, Crusoe, Nscale). 13 entries.**
- CoreWeave sells named platform layers with footnoted metric definitions (Mission Control goodput) and an analyst quote placed as a testimonial (SemiAnalysis on SUNK).
- Lambda sells a scannable product ladder (one line per rung by GPU count and term), public per-GPU pricing on product pages, and single-tenant scale numbers.
- Crusoe sells the lifecycle as navigation ("Build, Train, Serve, Trust"), "Best for" tiering on managed inference, a "Request benchmarking" CTA, and support response time as a headline metric.
- M&E versions: CoreWeave's Conductor product speaks artist language ("HIT THAT DEADLINE / Simultaneously render 100s of shots at once") and lists DCC integrations as the trust signal.

**Inference platforms (fal, Replicate, Baseten, Together). 7 entries.**
- Modality solution pages with use-case rows in studio language: fal video ("Film and storytelling", "Marketing", "Creative tools"); Baseten TTS with "Dubbing" as a named use case; Baseten image with ComfyUI compatibility.
- Enterprise pages are generic and weaker than developer pages (fal enterprise, Replicate enterprise), but carry crisp trust lines ("Your data stays yours, period.") and procurement lines ("one API and one contract", indemnity).
- Model pages follow a fixed template: name, one-line value, spec tiles, capabilities, code in three languages, model card, SLA line (Together Seedance 2.5).
- Research-grade benchmark statements with exact configuration (Together AI Factory: tokens/second/GPU on HGX B200 vs H100).

**General clouds (DigitalOcean, OVHcloud). 5 entries.**
- Catalog tone, with M&E as a use-case tag on GPU SKUs (DigitalOcean: "rendering, 3D modeling, video, content creation, and media & gaming"; OVHcloud: video encoding and livestreaming).
- A mid-market position stated through a customer quote (ACE Studio "sat between these two options").
- Free-credit CTAs on GPU pages (OVHcloud "US$ 200 in free credit").

## 3. The winning skeleton

Ten sections for a product page; a workload solution page swaps section 5 for use-case rows.

| # | Section | Target length | Modeled on |
|---|---|---|---|
| 1 | Hero: product positioning sentence, one-line subhead, two CTAs | H1 under 10 words; subhead 15 to 30 words | Copy Kit product table; Lambda 1-Click Clusters hero |
| 2 | Proof band: 3 to 4 tiles, each with value label, number, caption, footnote | 3 to 4 tiles | OCI GPU instances stat band with dated footnotes |
| 3 | Pain then promise | 3 to 5 pain cards, each 1 line, then 1 promise paragraph (40 to 60 words) | AWS HyperPod "Model development shouldn't be this hard" |
| 4 | Capabilities by job (train, serve, operate) | 3 groups, 3 bullets each, 10 to 20 words per bullet | Google AI Hypercomputer; Crusoe "Build, Train, Serve, Trust" |
| 5 | "Best for" tiers or use-case rows | 2 to 4 tiers or rows, 3 bullets each | Crusoe managed inference "Best for"; fal video use-case rows |
| 6 | Works with what you run | Tool and framework list; 1 line on existing clouds | AWS Trainium ("PyTorch, vLLM, HuggingFace, Ray"); Lambda multi-cloud links; Conductor DCC list |
| 7 | Customer proof | 1 to 3 quotes with names; 1 story link | Crusoe quote wall; Azure HyperCinema quote |
| 8 | Specs and options | Table with every multiplier caveated | AWS P6 spec tables; Lambda product ladder |
| 9 | FAQ that answers objections | 4 to 8 questions | CoreWeave Mission Control ("Does it cost extra?"); SUNK FAQ with proof numbers |
| 10 | Getting started paths and closing CTA | 2 to 3 paths, 1 line each | AWS P6 "Getting started" paths; Together "Request project plan" |

**Section notes**
- **Hero.** Use the Copy Kit positioning sentence for the product as the H1 or subhead. Product names explain how the promise is delivered; they do not crowd the headline.
- **Proof band.** Each tile needs a value label (what the buyer gets), a number, a caption and a dated footnote. If you cannot fill three tiles from the register, use two, or replace one with the ClusterMAX Platinum line.
- **Pain then promise.** Pains come from the framework persona table (slow experiments, unavailable capacity, unreliable runs, time lost debugging infrastructure). Do not cite an industry statistic you cannot source (AWS HyperPod's "60-80% typical goodput" is unsourced).
- **Works with what you run.** This is the additive section: "Use familiar Slurm, Kubernetes and container workflows" and "Add Nebius alongside your existing infrastructure."
- **FAQ.** Answer cost, lock-in, data handling and support directly. Put proof numbers in answers only if the register carries them.

## 4. Headline and opening formulas

**F1. Superlative scoped to your own catalog.**
> The highest GPU performance for AI training and inference
AWS, Amazon EC2 P6e UltraServers and P6 instances, https://aws.amazon.com/ec2/instance-types/p6/
(The body scopes it "in Amazon EC2". Nebius does not need a superlative; use F4 instead.)

**F2. Conversational promise.**
> Ship models, we'll keep the training and inference GPUs working
AWS, Amazon SageMaker HyperPod, https://aws.amazon.com/sagemaker/ai/hyperpod/

**F3. Single-goal product definition.**
> AWS Trainium is a purpose-built AI chip designed for one goal: the best economics for high performance AI training and inference at scale.
AWS, AWS Trainium, https://aws.amazon.com/ai/machine-learning/trainium/

**F4. Verb-led job statement.**
> Train, serve and operate your AI applications on the agent-native infrastructure powering Google.
Google Cloud, AI Hypercomputer, https://cloud.google.com/solutions/ai-hypercomputer

**F5. Lifecycle without switching.**
> Build, train, and serve, without switching clouds
Crusoe, Crusoe Cloud, https://www.crusoe.ai/cloud

**F6. Two-word product category.**
> Self-serve supercomputers
Lambda, 1-Click Clusters, https://lambda.ai/1-click-clusters

**F7. Modality plus production-ready.**
> Production-ready video generation APIs
fal, AI Video Models, https://fal.ai/video

**F8. Stakes statement as an opener.**
> Distributed training does not fail gracefully. When one GPU lags, the entire job slows.
CoreWeave, CoreWeave Mission Control, https://www.coreweave.com/mission-control

**Nebius equivalents (Copy Kit product table, verbatim)**
| Product | H1 or subhead |
|---|---|
| GPU clusters and Managed Soperator | Train demanding models with high-performance GPUs and managed Slurm. |
| Managed Kubernetes | Build and operate your custom AI stack on managed Kubernetes. |
| Serverless AI Jobs | Run containerized batch workloads without operating a cluster. |
| Serverless AI Endpoints | Deploy your custom model container behind an endpoint. |
| Token Factory | Serve supported models without operating the serving stack. |
| Managed MLflow | Track experiments and manage model versions. |
| Object Storage and Shared Filesystem | Store media datasets and provide shared access to working data. |

## 5. Proof rules

**Hierarchy on product pages (strongest first)**
1. Benchmark with the exact configuration stated (Together AI Factory: "Training a 70B parameter Llama-architecture model (BF16) with an optimized TorchTitan + Together Kernel Collection (TKC) reached 15,264 tokens/second/GPU on NVIDIA HGX B200, up from 8,080 tokens/second on NVIDIA HGX H100 -- a 90% jump in training speed.").
2. Named customer quote with a metric (Stability AI on HyperPod: "we can reduce training time and costs by over 50%").
3. Independent rating or analyst quote placed as a testimonial (SemiAnalysis on CoreWeave SUNK; Google's Gartner and Forrester badges).
4. Stat band with value label, number, caption and dated footnote (OCI GPU instances).
5. Spec tables and gen-over-gen multipliers (AWS P6, P5).
6. Model counts and "up to" percentages (Bedrock "up to 500% faster", Foundry "over 11,000" models). Weakest.

**Framing rules**
- Define the metric in a footnote: "Goodput is defined as the amount of compute time spent doing meaningful work." (CoreWeave)
- Caveat compute claims with precision and sparsity, as AWS does.
- Date comparisons: OCI's "Based on on-demand pricing as of June 5, 2024." is the right mechanism, left live too long.
- Tie a spec to an outcome: OCI links local NVMe capacity to "more frequent checkpointing during training runs, resulting in faster recovery from failures."

**Credible vs inflated**
- Credible: "Every GPU passes rigorous acceptance testing before joining the cluster." (Together; a process, checkable)
- Credible: "CoreWeave Mission Control is included as part of the CoreWeave Cloud." (a direct answer to a cost objection)
- Inflated: "Rapid image generation at infinite scale" (Baseten); "Our customers brag about their 100% uptime." (Baseten); "The world's favorite AI cloud" (Crusoe); "The industry's first operating standard" (CoreWeave).
- Stale: AWS P5 still carries launch-era testimonials and a "P4 instances" header.

## 6. Voice rules

**Do**
- Write aphorisms only when they carry a real idea. AWS Trainium: "At scale, failures are constants, not exceptions."
- Use the "from your team to ours" offload framing. CoreWeave: "offloads node and cluster health management, audit delivery, and performance insight from your team to ours".
- Put the buyer's own tools in the copy. AWS Trainium: "PyTorch, vLLM, HuggingFace, Ray -- they work without modification."
- Use studio vocabulary on media solution pages. fal: "Generate cinematic shots, storyboards, and visual sequences from scripts, prompts, and reference frames."
- State plain inclusions. OCI: "You don't pay extra for RDMA capability, block storage, or network bandwidth". (Nebius: only inclusions product confirms.)

**Don't**
- Don't write "no porting, no friction" without proof (AWS Trainium).
- Don't turn a media page into a model catalog. fal and Replicate own that; it is not Nebius's business.
- Don't use mismatched testimonials. Baseten's image page opens with a voice company's quote.
- Don't write SEO filler. DigitalOcean GPU for GenAI: "Bring your AI ideas to life with DigitalOcean GPU infrastructure".
- Don't leave conflicting numbers on one page (OVHcloud AI Endpoints shows 99.98% and 99.5% SLAs).

## 7. CTA patterns

**Observed**
- Self-serve: "Get started with HyperPod", "Launch GPU instance", "Try free", "Get started for free".
- Capacity: "Reserve P6e UltraServers or P6 instances for future use"; "Reserve GPUs"; "Reserve capacity".
- Technical conversation: "Talk to an engineer" (Baseten); "Talk with a GPU expert" (OCI); "Speak to an AI expert" (OCI).
- Evidence-led: "Request benchmarking" (Crusoe managed inference); "Request a CoreWeave Mission Control Review"; "Request project plan" (Together AI Factory).
- Content: "Download solution brief", "Watch explainer video" (CoreWeave).

**Nebius CTA set by product**
| Product page | Primary | Secondary |
|---|---|---|
| GPU clusters, Managed Soperator | Plan capacity for your next training run. | [Console or docs link, confirmed label] |
| Managed Kubernetes | Benchmark your game AI or media workload. | [Docs link] |
| Serverless AI Jobs | Benchmark your game AI or media workload. | [Docs link] |
| Serverless AI Endpoints, Token Factory | Evaluate your model-serving deployment. | [Console or docs link] |
| Storage, security and controls pages | Review your IP and data-protection requirements. | [Docs link] |

## 8. Excerpt bank

> Ship models, we'll keep the training and inference GPUs working
AWS, Amazon SageMaker HyperPod, https://aws.amazon.com/sagemaker/ai/hyperpod/
Why it works: a promise in the builder's voice that names the division of labor.

> At scale, failures are constants, not exceptions.
AWS, AWS Trainium, https://aws.amazon.com/ai/machine-learning/trainium/
Why it works: reframes reliability as the normal problem, which sets up recovery features.

> Every dollar saved in training is reinvested in the next iteration. Every token served at lower cost means more users, more interactions, more value per dollar.
AWS, AWS Trainium, https://aws.amazon.com/ai/machine-learning/trainium/
Why it works: connects infrastructure cost to the model maker's business loop, close to the framework's serving-economics theme.

> Among major cloud providers, OCI offers the highest capacity of high performance local NVMe storage for more frequent checkpointing during training runs, resulting in faster recovery from failures.
OCI, AI infrastructure, https://www.oracle.com/ai-infrastructure/
Why it works: spec, then mechanism, then outcome, in one sentence (with a scoped superlative).

> Distributed training does not fail gracefully. When one GPU lags, the entire job slows.
CoreWeave, CoreWeave Mission Control, https://www.coreweave.com/mission-control
Why it works: a two-sentence problem statement every training lead recognizes.

> ²Goodput is defined as the amount of compute time spent doing meaningful work.
CoreWeave, CoreWeave Mission Control, https://www.coreweave.com/mission-control
Why it works: a footnoted definition makes the metric auditable.

> Reservations for the baseline / Flex Reservations for guaranteed peaks / Spot for work that can tolerate interruption / On-Demand for best-effort top-ups when available
CoreWeave, CoreWeave Capacity Plans, https://www.coreweave.com/coreweave-capacity-plans
Why it works: one buying rule per option, the right shape for a Nebius capacity-options block. (Source entry sits in the type 19 pool; see Playbook 19.)

> 1-8 NVIDIA GPUs, pay-as-you-go, starting at $0.50/hr. Available in minutes.
Lambda, "Compare" page (product ladder), https://lambda.ai/cloud
Why it works: one rung, one line: size, term, price, time to access.

> Secure, low-latency links across AWS, Azure, GCP, OCI, and on-prem data centers
Lambda, "Supercomputers for superintelligence", https://lambda.ai/superintelligence
Why it works: additive, multi-cloud connectivity stated as a feature.

> Work with our team for the highest level of optimization and a dedicated, benchmarked endpoint. You bring the model and define the requirements, we handle the rest.
Crusoe, Crusoe Managed Inference / Intelligence Foundry, https://www.crusoe.ai/cloud/managed-inference
Why it works: the custom-model serving offer in plain terms, with benchmarking built in.

> Film and storytelling / Turn concepts into moving scenes / Generate cinematic shots, storyboards, and visual sequences from scripts, prompts, and reference frames.
fal, AI Video Models, https://fal.ai/video
Why it works: a use-case row written in production language, not model language.

> We're compatible with leading frameworks like ComfyUI and can tailor any pipeline to your geographic and performance targets.
Baseten, Rapid image generation at infinite scale, https://www.baseten.co/solutions/image-generation/
Why it works: names the artist's actual tool, a strong M&E hook.

> Your data stays yours, period. We never train our models on our enterprise customers' data.
fal, Generative media for enterprise, https://fal.ai/enterprise
Why it works: the IP reassurance in the right register, two sentences.

> Sometimes we need to scale up, but hyperscalers don't have any GPUs left. The low-cost local data centers have fragile reliability and stability. We were looking for a provider like DigitalOcean that sat between these two options, which had availability but also reliability at scale. (Sean Zhao, ACE Studio)
DigitalOcean, Gradient, https://www.digitalocean.com/products/gradient
Why it works: a music-AI customer states the positioning so the vendor does not have to.

## 9. Anti-patterns observed

- **Multipliers against your own old SKU as the reason to buy.** AWS P6 "over 20x the compute ... compared to P5en instances". Signals progress, not a reason to choose a provider.
- **Stale proof left live.** AWS P5 keeps 2023 testimonials and a "P4 instances" header.
- **Unsourced industry statistics.** "60-80% typical goodput on self-managed clusters" (AWS HyperPod).
- **"First" and "only" claims.** "The industry's first unified training system" (CoreWeave SUNK); "HyperPod is the only managed training service that offers both Slurm and Kubernetes on the same cluster" (AWS FAQ).
- **Absolutes and infinity.** "infinite scale", "100% uptime" brags (Baseten).
- **"Vision" numbers next to delivered ones.** Lambda "vision to get to 3GW+"; Nscale mixes live sites with a 1.35GW campus "targeted by early 2028".
- **Mismatched testimonial.** Baseten image page opens with a voice-model quote.
- **Hyperscaler comparison as a headline.** "Train and fine-tune models faster and more cost-effectively than hyperscalers." (Crusoe). Conflicts with the additive stance.
- **Conflicting numbers on one page.** OVHcloud 99.98% vs 99.5% SLA.

## 10. Nebius rules for this asset

**Adapting the skeleton**
- Hero H1 or subhead is the Copy Kit positioning sentence for that product, verbatim.
- Section 4 capability groups map to the three pillars: Build faster (train and adapt, familiar tools), Scale with confidence (health checks, recovery, capacity options, cost visibility), Own your intelligence (isolation, access and key controls, custom models).
- Section 5 on media solution pages: use-case rows in studio language, drawn from framework section 4 workloads. Examples: "Generative content production", "QA, playtesting and player support", "Content indexing, transcription, metadata enrichment, restoration and enhancement", "Speech synthesis and localization within a defined production workflow".
- Section 6 is mandatory: "Use familiar Slurm, Kubernetes and container workflows" and "Add Nebius alongside your existing infrastructure."
- Section 7 proof: one relevant case per page with its scope note (see evidence mapping below).
- Section 9 FAQ must cover: data and model control; what is included vs billed; lifecycle and billing differences between Jobs and Endpoints; supported models for Token Factory.

**Evidence that typically feeds each product page** (E-numbers as used across this library; see Playbook 03 section 10.4)
| Page | Evidence | Scope note to carry |
|---|---|---|
| GPU clusters, Managed Soperator | E2 Recraft 20B; E1 Higgsfield first run; ClusterMAX Platinum (Soperator singled out by SemiAnalysis) | Specific intervention; started, not completed |
| Blackwell GPU pages | E3 Recraft V4 migration to HGX B200 | A specific migration, not a universal promise |
| H100 pages | E5 Krisp | Versus its familiar A100 baseline; final models run on devices |
| Managed Kubernetes | E6 Wubble | Customer-index evidence; confirm permission |
| Token Factory | E8 Chatfuel | Messaging reference, not a Meta deployment |
| Storage | E7 Photoroom (300 TB storage reported) | Public source does not specify the full speed-comparison configuration |
| Custom speech pipelines | E4 Dubformer | Custom GPU pipeline, not Token Factory dubbing |

**Product-scope guardrails (Copy Kit and Claim Notes)**
- Serverless AI Jobs release resources when complete, with per-second billing for allocated resources. Active Endpoints consume allocated resources. Never write that Endpoints scale to zero or bill only on requests.
- Token Factory support is model- and deployment-specific. Never use it as shorthand for custom media models, and never claim image or video generation on it without a confirmed catalog entry.
- Tavily line only inside an agent use case: "Connect agents to current web information with Tavily search and retrieval."
- Roadmap features stay out of available-capability copy.
- ClusterMAX: the SemiAnalysis quote on Soperator ("Nebius's approach makes this stress-free for the operator.") is cleared per the Knowledge Hub digest and is the analyst-as-testimonial move CoreWeave makes on SUNK. Link the Nebius blog post, not the paywalled article.

**Illustrative Nebius outline: Managed Soperator page with an M&E angle**
1. Hero: "Train demanding models with high-performance GPUs and managed Slurm." CTA "Plan capacity for your next training run."
2. Proof band: Platinum line; E2 Recraft 20B tile; [second tile from register with baseline].
3. Pains (framework persona): slow experiments; unreliable runs; time lost connecting or debugging infrastructure.
4. Capabilities: "High-bandwidth networking; shared environments; health checks and recovery." Pillar text from Copy Kit section 2.
5. Use-case rows: "Train and post-train image, video, speech, music and world models."; "World models, simulation and foundation training."
6. Works with: Slurm, Kubernetes, containers. "Add Nebius alongside your existing infrastructure."
7. Proof: SemiAnalysis Soperator quote; Recraft story link.
8. Specs: [current GPU options and cluster sizes, dated, from product].
9. FAQ: [cost inclusions confirmed by product]; data and model control; support model.
10. Close: "Start with one model or production workload. Define the performance, cost and control requirements, then evaluate Nebius against them."

## 11. Skill spec hooks

**Inputs the skill must collect before drafting**
- Product or workload, and its Copy Kit positioning sentence.
- Target persona (builder or leader) and primary path (self-serve or conversation).
- Current specs, regions and availability from product, with date.
- Which register rows are cleared for this page.
- Confirmed inclusions and billing behavior (for FAQ and any "included" line).
- Supported model list if Token Factory is named.
- Docs and console URLs.

**Lint checklist**
- H1 or subhead equals the Copy Kit positioning sentence for the product.
- Every proof tile has value label, number, caption, source and date footnote.
- Every metric maps to a register ID (E1 to E8 for M&E pages, or ClusterMAX), with its scope note.
- Every compute multiplier states precision, configuration and baseline.
- No "scale to zero", "only billed on requests", "infinite", "100%", "fastest", "only", "the first", "industry's first", "guarantee", "free egress".
- Token Factory is not described as serving custom image, video or audio models unless a confirmed catalog entry is attached.
- Section 6 contains the additive line.
- No named-competitor comparison.
- No em-dash (U+2014).
- CTA labels come from the Copy Kit set or confirmed console/docs labels.
- Page carries a last-reviewed date; testimonials are dated within 18 months.
