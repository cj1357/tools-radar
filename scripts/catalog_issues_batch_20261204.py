# -*- coding: utf-8 -*-
"""
Catalog GitHub Issues #12, #13, #14, #19, #20 into all_tools.json and editorial_reviews.json.
"""

import json
import os

BASE_DIR = r"d:\_projectsTYweb\tools-radar"
all_tools_file = os.path.join(BASE_DIR, "data", "all_tools.json")
editorial_file = os.path.join(BASE_DIR, "data", "editorial_reviews.json")

NEW_TOOLS = [
    {
        "id": "giky-api",
        "name": "Giky API",
        "tagline": "Unified pay-as-you-go REST API for asynchronous text-to-video, image-to-video, and image generation",
        "summary": "Giky API is a hosted REST API designed for developers integrating text-to-video, image-to-video, and image generation into applications or agent workflows. Using bearer-token authentication and a shared asynchronous task-submission/polling flow across supported models, teams can submit renders, check job status, and retrieve output clips while estimating per-image or per-second costs upfront via prepaid credits ($1 = 100 credits).",
        "url": "https://gikyapi.com/",
        "github_url": "",
        "source": "github_issue",
        "category": "web-scraping-apis",
        "tags": ["Video API", "Image API", "REST API", "AI Video", "Developer Tools", "Pay As You Go"],
        "pricing_model": "Usage-based",
        "starting_price": "1",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": False,
        "signal_score": 83,
        "verdict": "A straightforward, developer-focused asynchronous media generation REST API with transparent prepaid credit pricing ($1 = 100 credits) and public cross-provider rate tables.",
        "deployment_format": "Hosted REST API (Bearer Auth)",
        "extensibility": "Unified Async Video/Image Endpoints & Published Rate Catalog",
        "install_command": "",
        "architecture_summary": "Giky API exposes a unified asynchronous REST workflow across multiple generative video and image models. Applications authenticate with a bearer API key, POST generation jobs, and poll task status until the rendered media clip is ready.",
        "architecture_note": "Usage-based billing with prepaid credits ($1 = 100 credits). Published per-image and per-second video rates vary by model, resolution, and duration.",
        "date_added": "2026-12-04",
        "featured": False,
        "key_features": [
            {
                "title": "Text-to-Video & Image-to-Video",
                "description": "Supports text prompts and reference images across compatible video models through one API contract."
            },
            {
                "title": "Shared Asynchronous Task Workflow",
                "description": "Uses a consistent submit-and-poll job lifecycle across supported models with bearer API key authentication."
            },
            {
                "title": "Published Per-Second & Per-Image Pricing",
                "description": "Publishes transparent prepaid credit rates ($1 = 100 credits) alongside cross-provider comparison tables."
            }
        ],
        "use_cases": [
            "Backend services adding programmatic text-to-video or image-to-video rendering without maintaining separate vendor SDKs.",
            "AI agent pipelines estimating generation costs upfront from model, resolution, and clip duration."
        ],
        "pros": [
            "Unified asynchronous task schema across multiple video and image models",
            "Transparent published per-image and per-second rates with prepaid credits ($1 = 100 credits)",
            "Dedicated video documentation and pricing breakdown pages"
        ],
        "cons": [
            "Closed hosted API requiring prepaid credits and a bearer API key",
            "Video generation costs vary significantly by model and output settings"
        ],
        "target_audience": "Backend developers, SaaS builders, and AI agent engineers integrating generative video/image APIs.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "How does Giky API handle video rendering and billing?",
                "a": "Applications authenticate via bearer API key, submit an asynchronous generation task, and retrieve the clip once finished. Billing uses prepaid credits ($1 = 100 credits) with published per-image and per-second rates."
            },
            {
                "q": "Where are the video docs and rate tables?",
                "a": "Documentation is published at https://gikyapi.com/docs/videos/ and live pricing at https://gikyapi.com/pricing/."
            }
        ]
    },
    {
        "id": "theoremos",
        "name": "TheoremOS",
        "tagline": "AGPL-3.0 Lean 4 formal proof research workbench, agent replay viewer, and verification CLI",
        "summary": "TheoremOS is an open-source (AGPL-3.0) Lean 4 research workbench developed by WestlakeNLP at Westlake University. It enables researchers and engineers to inspect mathematical formalizations, trace a single agent or team's proof attempts, and verify complete original goals with Lean diagnostics before recording an accepted proof. Users can test preset browser replays without an account or API key, or run local proof checks on Linux via Git, Bun, Elan, and Bubblewrap.",
        "url": "https://theoremos.top/en/",
        "github_url": "https://github.com/HuggingMath/theorem-os",
        "source": "github_issue",
        "category": "ai-agents",
        "tags": ["Lean 4", "Formal Verification", "AI Agents", "CLI", "Open Source", "Math"],
        "pricing_model": "Open Source",
        "stars": 3,
        "primary_alternative": "",
        "is_self_hostable": True,
        "no_signup_required": True,
        "signal_score": 88,
        "verdict": "A rigorous, academic-grade AGPL-3.0 workbench for formal Lean 4 proof verification—preserving full attempt provenance, diagnostics, and sandboxing without trusting unverified agent claims.",
        "deployment_format": "Web Workbench & Linux CLI (Bun + Lean 4 / Elan)",
        "extensibility": "Lean 4 / Mathlib Checking, Bubblewrap Sandboxing & Reproducible Replay CLI",
        "install_command": "git clone https://github.com/HuggingMath/theorem-os.git\ncd theorem-os\nbun install --frozen-lockfile\nelan toolchain install leanprover/lean4:v4.36.0",
        "architecture_summary": "TheoremOS pairs a web workbench (app.theoremos.top) with an AGPL-3.0 CLI runtime built on Bun, Node.js 22+, Python 3, Elan/Lean 4, and Bubblewrap sandboxing. Every run preserves source statements, intermediate attempts, and Lean diagnostics, verifying the complete original goal before accepting a proof.",
        "architecture_note": "Preset browser replays run without an account or model API key, and local example replays run offline on Linux without Mathlib or model keys. Hosted runs for new problems require beta access and a user-supplied API key.",
        "date_added": "2026-12-04",
        "featured": False,
        "key_features": [
            {
                "title": "Zero-Login Browser Proof Replay",
                "description": "Inspect step-by-step agent proof attempts and Lean check receipts directly in the browser (e.g., natural number goals) without an account or API key."
            },
            {
                "title": "Host-Verified Original Goal Checking",
                "description": "Preserves source, attempts, and diagnostics while verifying the complete original Lean 4 goal prior to marking any proof accepted."
            },
            {
                "title": "Local Linux CLI & Sandboxed Execution",
                "description": "Runs local example replays via Bun, Elan (Lean 4), and Bubblewrap user-namespace sandboxing without needing external model keys."
            }
        ],
        "use_cases": [
            "Formal verification researchers auditing multi-step AI agent Lean 4 proof trajectories and compiler diagnostics.",
            "Teams reproducing archived Lean proof kits locally on Linux with pinned Lean toolchains."
        ],
        "pros": [
            "Open-source AGPL-3.0 workbench and CLI backed by WestlakeNLP (Westlake University)",
            "Preset browser replays and local example verification require zero API keys or accounts",
            "Host verifies complete original goals to prevent agent proof-cheating"
        ],
        "cons": [
            "Local CLI replay execution targets Linux (requires Git, Bun, Node.js 22+, Python 3, Bubblewrap, and Elan)",
            "Hosted runs for new problems require early-access beta approval and a user-supplied model API key"
        ],
        "target_audience": "Formal verification researchers, Lean 4 / Mathlib practitioners, and AI reasoning agent developers.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "Can I try TheoremOS without an API key or local install?",
                "a": "Yes. The preset browser replay at https://app.theoremos.top/practice.html?lang=en runs without an account or API key."
            },
            {
                "q": "What is required to run the CLI locally?",
                "a": "Local example replays run on Linux using Git, Bun, Node.js 22+, Python 3, util-linux, Bubblewrap (with user namespaces enabled), and Elan."
            }
        ]
    },
    {
        "id": "zelo",
        "name": "Zelo",
        "tagline": "MIT-licensed TypeScript/NestJS/React multi-tenant SaaS foundation with modular Business Cores",
        "summary": "Zelo is an open-source (MIT) multi-tenant Business OS foundation built on TypeScript 5.9, NestJS 10, React 19, and Prisma 5.22. It lets engineering teams reuse shared platform services—including tenant authentication, RBAC, subscriptions, audit trails, and an admin shell—while plugging in independent domain Business Cores (such as the included Example Tickets Core) and optional AI/MCP capabilities.",
        "url": "https://jinpen-g.github.io/Zelo-website/en/harness/",
        "github_url": "https://github.com/JinPen-G/Zelo",
        "source": "github_issue",
        "category": "frameworks-libraries",
        "tags": ["TypeScript", "NestJS", "React", "SaaS Starter", "Multi-Tenant", "Open Source", "MCP"],
        "pricing_model": "Open Source",
        "stars": 43,
        "primary_alternative": "",
        "is_self_hostable": True,
        "no_signup_required": True,
        "signal_score": 86,
        "verdict": "A clean, well-structured MIT foundation for teams building multi-tenant NestJS + React SaaS platforms without reinventing auth, RBAC, and subscription plumbing.",
        "deployment_format": "Self-Hosted Monorepo (NestJS 10 + React 19 + Prisma)",
        "extensibility": "Modular Business Cores, Governed Open APIs & Optional AI/MCP Setup",
        "install_command": "git clone https://github.com/JinPen-G/Zelo.git",
        "architecture_summary": "Zelo separates platform infrastructure (platform-api in NestJS/Prisma and platform-admin in React) from pluggable Business Cores. Identity, RBAC, workspace switching, canonical object references, and subscriptions live in the shared base while domain modules ship independently.",
        "architecture_note": "MIT-licensed open-source foundation. Requires Node.js (>=22.12), MySQL setup, and custom domain development—this is a self-hosted software foundation rather than a hosted SaaS service.",
        "date_added": "2026-12-04",
        "featured": False,
        "key_features": [
            {
                "title": "Shared Multi-Tenant Base Services",
                "description": "Provides tenant authentication, RBAC permissions, workspace switching, subscriptions, and an admin shell out of the box."
            },
            {
                "title": "Independent Pluggable Business Cores",
                "description": "Isolates domain APIs, migrations, and admin UIs as autonomous packages (demonstrated via the Example Tickets Core)."
            },
            {
                "title": "Optional AI & MCP Capabilities",
                "description": "Supports optional AI and Model Context Protocol integration with explicit host configuration."
            }
        ],
        "use_cases": [
            "Engineering teams starting a multi-tenant B2B SaaS or internal operations portal on NestJS and React.",
            "Developers building modular domain packages that share unified identity, RBAC, and billing."
        ],
        "pros": [
            "Permissive MIT license with modern TypeScript 5.9, NestJS 10, React 19, and Prisma 5.22 stack",
            "Clean separation between shared platform shell and pluggable Business Cores",
            "Zero business Cores required just to run the base foundation"
        ],
        "cons": [
            "Requires self-managed Node.js (>=22.12), MySQL setup, and domain engineering",
            "Not a turnkey hosted SaaS product"
        ],
        "target_audience": "Full-stack TypeScript, NestJS, and React developers building multi-tenant SaaS products.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "What tech stack does Zelo use?",
                "a": "Zelo is built with TypeScript 5.9, NestJS 10, React 19, and Prisma 5.22, requiring Node.js (>=22.12) and MySQL."
            },
            {
                "q": "Is Zelo a hosted service or open-source code?",
                "a": "It is an MIT-licensed open-source software foundation that you self-host and extend with your own domain Business Cores."
            }
        ]
    },
    {
        "id": "sharkfoto-image-compressor",
        "name": "SharkFoto Image Compressor",
        "tagline": "Free, no-signup online batch image compressor with quality presets and preview",
        "summary": "SharkFoto Image Compressor is a free, account-free web utility for reducing image file sizes before publishing websites or product pages. Users can upload images in batches, select a compression level, preview the output, and download the optimized files directly from the browser.",
        "url": "https://sharkfoto.com/free-tools/image/compressor/",
        "github_url": "",
        "source": "github_issue",
        "category": "design-ui",
        "tags": ["Image Compression", "Design Tools", "Frontend", "Free Tool", "Web Performance"],
        "pricing_model": "Free",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": True,
        "signal_score": 78,
        "verdict": "A clean, signup-free online batch image compressor for quick pre-publish asset optimization.",
        "deployment_format": "Hosted Web Utility",
        "extensibility": "Browser Batch Upload & Compression Level Presets",
        "install_command": "",
        "architecture_summary": "Delivered as a hosted browser tool inside SharkFoto's free utilities suite with no account creation or software installation required.",
        "architecture_note": "Free online compression utility; no CLI, API, or open-source repository is provided.",
        "date_added": "2026-12-04",
        "featured": False,
        "key_features": [
            {
                "title": "Batch Image Compression",
                "description": "Supports uploading multiple images together to shrink file weights prior to web publishing."
            },
            {
                "title": "Adjustable Compression & Preview",
                "description": "Lets users choose a compression level and preview results before downloading."
            },
            {
                "title": "Free & Account-Free",
                "description": "Runs directly in the browser without requiring sign-up or payment."
            }
        ],
        "use_cases": [
            "Web developers and content editors shrinking landing page images before deployment.",
            "E-commerce sellers compressing product photos in batches without desktop software."
        ],
        "pros": [
            "Free to use with zero account registration",
            "Supports batch compression with visual preview before downloading"
        ],
        "cons": [
            "Hosted web tool without CLI, public API, or self-hosted source code"
        ],
        "target_audience": "Web developers, designers, and site editors optimizing images for faster page loads.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "Does SharkFoto Image Compressor require an account?",
                "a": "No. You can upload batches, choose a compression level, preview, and download optimized images free without signing up."
            }
        ]
    },
    {
        "id": "whizi",
        "name": "Whizi",
        "tagline": "Multi-model AI workspace uniting 280+ models including GPT, Claude, Gemini, Grok, and DeepSeek",
        "summary": "Whizi is a unified multi-model AI workspace for Web, iOS, and Android that brings 280+ models—including GPT, Claude, Gemini, Grok, DeepSeek, Llama, and Kimi—into a single subscription without requiring users to manage API keys. Users can switch models mid-conversation while preserving context, compare two models side by side on the same prompt, chat with PDFs/files, and generate images or videos.",
        "url": "https://whizi.io/",
        "github_url": "",
        "source": "github_issue",
        "category": "ai-tools",
        "tags": ["AI Workspace", "Multi-Model", "ChatGPT", "Claude", "Gemini", "DeepSeek", "PDF Chat"],
        "pricing_model": "Paid",
        "starting_price": "15.99",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": False,
        "signal_score": 81,
        "verdict": "A convenient all-in-one multi-model subscription workspace for users who want GPT, Claude, Gemini, and image/video tools in one chat thread without juggling multiple $20 plans or API keys.",
        "deployment_format": "Hosted Web, iOS & Android Apps",
        "extensibility": "280+ AI Models, Side-by-Side Comparison & PDF/File Chat",
        "install_command": "",
        "architecture_summary": "Whizi operates as a hosted cross-platform application (Web, iOS, Android) using predictable monthly credit plans rather than raw per-token API billing.",
        "architecture_note": "Paid subscription plans start with a 7-day intro ($0.99 Starter, $1.99 Pro, $4.99 Powerhouse), then Starter $15.99/mo ($10.99/mo yearly), Pro $29.99/mo, and Powerhouse $49.99/mo.",
        "date_added": "2026-12-04",
        "featured": False,
        "key_features": [
            {
                "title": "Mid-Chat Model Switching & Comparison",
                "description": "Switch between 280+ models (GPT, Claude, Gemini, Grok, DeepSeek) mid-conversation without losing context, or run two models side by side."
            },
            {
                "title": "Document & PDF Research",
                "description": "Upload PDFs and long reports to query documents directly and run source-backed deep research."
            },
            {
                "title": "Unified Image & Video Creation",
                "description": "Access image generation (e.g., Nano Banana, OpenAI GPT Image) on Pro/Powerhouse and voice/video on Powerhouse."
            }
        ],
        "use_cases": [
            "Writers, researchers, and developers comparing Claude vs. GPT answers on the same prompt in one window.",
            "Users consolidating multiple $20/month AI subscriptions into a single monthly credit plan."
        ],
        "pros": [
            "Accesses 280+ text, image, and video models without managing separate API keys",
            "Preserves conversation context when switching models mid-thread",
            "Available across Web, iOS, and Android with a $0.99 7-day Starter intro"
        ],
        "cons": [
            "Closed-source paid subscription (no permanent free tier)",
            "Higher-tier image/video capabilities require Pro or Powerhouse plans"
        ],
        "target_audience": "Professionals, writers, researchers, and developers seeking multi-model AI access in one app.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "How is Whizi priced?",
                "a": "Whizi offers a 7-day intro ($0.99 Starter, $1.99 Pro, $4.99 Powerhouse), followed by monthly plans starting at $15.99/month ($10.99/month billed yearly)."
            },
            {
                "q": "Do I need my own OpenAI or Anthropic API keys?",
                "a": "No. Whizi handles model access via monthly credit plans across Web, iOS, and Android."
            }
        ]
    }
]

NEW_REVIEWS = {
    "giky-api": {
        "article_title": "Giky API Overview: Unified Async Video Generation Endpoints and Transparent Credit Economics",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "Giky API offers a clean asynchronous REST interface for text-to-video and image-to-video rendering—backed by published per-second rates ($1 = 100 credits) and cross-provider price tables.",
        "chapters": [
            {
                "id": "unified-async-video-rest",
                "number": "01",
                "title": "Unified Async Video & Image Endpoints",
                "content": "Integrating generative video models often forces developers to maintain incompatible SDKs for every provider. Giky API unifies text-to-video, image-to-video, and image generation behind a consistent bearer-authenticated REST workflow: submit a render task, poll job status, and retrieve the finished clip."
            },
            {
                "id": "prepaid-credit-transparency",
                "number": "02",
                "title": "Prepaid Credit Economics and Published Rate Tables",
                "content": "Instead of hiding token or GPU math behind opaque tiers, Giky API sells prepaid credits ($1 = 100 credits) and publishes exact per-image and per-second video rates across supported models, resolutions, and durations—even benchmarking its published catalog side by side against providers like Kie.ai and WaveSpeedAI."
            },
            {
                "id": "cost-estimation-for-agents",
                "number": "03",
                "title": "Predictable Budgeting for SaaS and AI Agents",
                "content": "Because task pricing scales predictably from model choice and output parameters, backend services and autonomous agents can estimate render costs before submitting requests."
            },
            {
                "id": "operational-verdict-giky",
                "number": "04",
                "title": "Operational Verdict: Practical Async Media API",
                "content": "For engineering teams looking to wire generative video into products via standard REST without per-seat commitments, Giky API delivers transparent pricing and clean async ergonomics."
            }
        ],
        "tool_id": "giky-api",
        "model_used": "editorial-team",
        "generated_at": "2026-12-04T14:30:00.000000+00:00"
    },
    "theoremos": {
        "article_title": "TheoremOS Architecture: Verifiable Lean 4 Agent Proofs, Replay Provenance, and Sandboxed Checking",
        "reading_time": "5 min read",
        "editorial_verdict_callout": "Built by WestlakeNLP under AGPL-3.0, TheoremOS pairs browser-based proof replay with strict host-verified Lean 4 checking and Bubblewrap sandboxing.",
        "chapters": [
            {
                "id": "verifying-agent-proofs",
                "number": "01",
                "title": "Beyond Unchecked AI Proofs: Host-Verified Lean 4 Goals",
                "content": "LLM-driven theorem provers can hallucinate tactics or silently weaken theorem statements if evaluation relies on surface text. TheoremOS addresses this by preserving the original statement, every intermediate agent attempt, and Lean compiler diagnostics—verifying the complete original goal on the host before accepting a proof."
            },
            {
                "id": "browser-replay-and-cli",
                "number": "02",
                "title": "Zero-Key Browser Replays and Sandboxed Linux CLI",
                "content": "Curious researchers can inspect preset replays directly in the browser without an account or API key. For local verification on Linux, the AGPL-3.0 repository uses Bun, Node.js 22+, Python 3, Elan (Lean 4), and Bubblewrap user-namespace isolation—allowing example replays to verify cleanly without external model keys."
            },
            {
                "id": "academic-transparency",
                "number": "03",
                "title": "Open Provenance and Pinned Proof Kits",
                "content": "Developed at WestlakeNLP (Westlake University), TheoremOS also publishes pinned Lean proof kits (such as the Dimitrov example) so external researchers can reproduce runs deterministically."
            },
            {
                "id": "operational-verdict-theoremos",
                "number": "04",
                "title": "Operational Verdict: High-Rigor Formal Proof Workbench",
                "content": "For formal verification teams and AI reasoning researchers, TheoremOS sets a high bar for reproducibility, sandboxing, and honest verification."
            }
        ],
        "tool_id": "theoremos",
        "model_used": "editorial-team",
        "generated_at": "2026-12-04T14:30:00.000000+00:00"
    },
    "zelo": {
        "article_title": "Zelo Architecture: Modular Business Cores on NestJS, React, and Prisma",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "Zelo offers a clean MIT-licensed NestJS 10 + React 19 multi-tenant foundation—decoupling shared auth/RBAC/billing from pluggable Business Cores.",
        "chapters": [
            {
                "id": "multi-tenant-saas-plumbing",
                "number": "01",
                "title": "Eliminating Repeated Multi-Tenant SaaS Plumbing",
                "content": "Every B2B SaaS or internal business platform starts with the same boilerplate: tenant isolation, RBAC, subscriptions, and an admin shell. Zelo packages these shared platform services into an MIT-licensed NestJS 10, React 19, and Prisma 5.22 monorepo."
            },
            {
                "id": "autonomous-business-cores",
                "number": "02",
                "title": "Pluggable Business Cores and Optional AI/MCP",
                "content": "Domain modules plug into the Zelo base as independent Business Cores (illustrated by the included Example Tickets Core with its own APIs, migrations, and admin views), while optional AI and MCP integrations remain explicitly configurable by the host team."
            },
            {
                "id": "self-hosted-prerequisites",
                "number": "03",
                "title": "Self-Hosted Foundation Prerequisites",
                "content": "Zelo is explicitly positioned as a self-hosted software foundation rather than a managed cloud service—requiring Node.js (>=22.12), MySQL setup, and custom domain engineering."
            },
            {
                "id": "operational-verdict-zelo",
                "number": "04",
                "title": "Operational Verdict: Solid Open-Source SaaS Starting Point",
                "content": "For TypeScript teams wanting MIT-licensed multi-tenancy and modular domain boundaries on NestJS and React, Zelo provides a disciplined architectural baseline."
            }
        ],
        "tool_id": "zelo",
        "model_used": "editorial-team",
        "generated_at": "2026-12-04T14:30:00.000000+00:00"
    },
    "sharkfoto-image-compressor": {
        "article_title": "SharkFoto Image Compressor Overview: Free Batch Optimization Without Sign-Up",
        "reading_time": "3 min read",
        "editorial_verdict_callout": "SharkFoto Image Compressor delivers fast, account-free batch image compression and visual preview right in the browser.",
        "chapters": [
            {
                "id": "pre-publish-image-weight",
                "number": "01",
                "title": "Fast Pre-Publish Image Compression",
                "content": "Uncompressed screenshots and product photos bloat web bundles and slow down page loads. SharkFoto Image Compressor offers a zero-signup browser workflow to shrink image sizes before publishing."
            },
            {
                "id": "batch-and-preview",
                "number": "02",
                "title": "Batch Uploads, Compression Levels, and Visual Preview",
                "content": "Users can drop in batches of images, select a compression level, inspect the preview to ensure visual quality holds up, and download optimized assets immediately."
            },
            {
                "id": "scope-boundaries-sharkfoto",
                "number": "03",
                "title": "Simple Web Utility Scope",
                "content": "Built as a free browser tool within SharkFoto's utility suite, it requires no registration and has no CLI or self-hosted distribution."
            },
            {
                "id": "operational-verdict-sharkfoto",
                "number": "04",
                "title": "Operational Verdict: Handy Zero-Friction Bookmark",
                "content": "For quick, everyday batch image shrinking without installing desktop software or creating accounts, SharkFoto Image Compressor gets the job done cleanly."
            }
        ],
        "tool_id": "sharkfoto-image-compressor",
        "model_used": "editorial-team",
        "generated_at": "2026-12-04T14:30:00.000000+00:00"
    },
    "whizi": {
        "article_title": "Whizi Overview: Consolidating 280+ AI Models With Mid-Thread Switching and Side-by-Side Comparison",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "Whizi replaces multiple $20/month AI subscriptions with a single credit-based workspace—supporting mid-chat switching across 280+ models on Web, iOS, and Android.",
        "chapters": [
            {
                "id": "subscription-fragmentation",
                "number": "01",
                "title": "Solving AI Subscription Fragmentation",
                "content": "Relying on separate ChatGPT Plus, Claude Pro, and Gemini Advanced plans quickly stacks up to $60+/month with fragmented chat histories. Whizi unifies 280+ models—including GPT, Claude, Gemini, Grok, DeepSeek, Llama, and Kimi—inside one workspace with no user API keys needed."
            },
            {
                "id": "mid-chat-switching-and-comparison",
                "number": "02",
                "title": "Mid-Conversation Switching and Side-by-Side Prompts",
                "content": "Users can switch models mid-thread without losing conversation context, or send a single prompt to two models simultaneously to compare outputs side by side—alongside PDF/file chat, deep research, and image/video generation on higher tiers."
            },
            {
                "id": "credit-tiers-and-trial",
                "number": "03",
                "title": "Predictable Credit Tiers and 7-Day Intro",
                "content": "Plans use monthly credits instead of raw token billing, beginning with a 7-day intro ($0.99 Starter, $1.99 Pro, $4.99 Powerhouse) before renewing from $15.99/month ($10.99/month billed yearly)."
            },
            {
                "id": "operational-verdict-whizi",
                "number": "04",
                "title": "Operational Verdict: Strong Multi-Model Consolidation",
                "content": "For individuals and creators who routinely cross-check Claude, GPT, and Gemini across Web and mobile devices, Whizi offers practical convenience at a lower combined price."
            }
        ],
        "tool_id": "whizi",
        "model_used": "editorial-team",
        "generated_at": "2026-12-04T14:30:00.000000+00:00"
    }
}

def run():
    with open(all_tools_file, "r", encoding="utf-8") as f:
        tools = json.load(f)

    new_ids = {t["id"] for t in NEW_TOOLS}
    tools = [t for t in tools if t.get("id") not in new_ids]
    for t in reversed(NEW_TOOLS):
        tools.insert(0, t)

    with open(all_tools_file, "w", encoding="utf-8") as f:
        json.dump(tools, f, ensure_ascii=False, indent=2)
    print(f"SUCCESS: all_tools.json saved with {len(tools)} tools.")

    with open(editorial_file, "r", encoding="utf-8") as f:
        reviews = json.load(f)

    reviews.update(NEW_REVIEWS)

    with open(editorial_file, "w", encoding="utf-8") as f:
        json.dump(reviews, f, ensure_ascii=False, indent=2)
    print(f"SUCCESS: editorial_reviews.json saved with {len(reviews)} reviews.")

if __name__ == "__main__":
    run()
