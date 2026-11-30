# -*- coding: utf-8 -*-
"""
Catalog 6 verified submissions received 2026-11-27 ~ 2026-11-30:
1. Poptin MCP (poptin-mcp)
2. CSV Change Report (csv-change-report)
3. TrustIP IP Blacklist Checker (trustip-ip-blacklist-checker)
4. DataSimula (datasimula)
5. Agent Barn (agent-barn)
6. Patchwork (patchwork)
"""

import json
import os

BASE_DIR = r"d:\_projectsTYweb\tools-radar"
all_tools_file = os.path.join(BASE_DIR, "data", "all_tools.json")
editorial_file = os.path.join(BASE_DIR, "data", "editorial_reviews.json")

NEW_TOOLS = [
    {
        "id": "poptin-mcp",
        "name": "Poptin MCP",
        "tagline": "Official remote MCP server connecting AI assistants to Poptin email campaigns, popups, and audience segments",
        "summary": "Poptin MCP is the official Model Context Protocol integration for Poptin, enabling marketers and teams to manage email campaigns, popups, forms, audience segments, and lead-capture insights directly from compatible AI assistants such as Claude, ChatGPT, Cursor, Windsurf, VS Code, and Codex. Operating over Streamable HTTP with OAuth authentication, it lets AI clients draft newsletters for review, preview segments, generate coupons, and inspect popup conversion performance—with MCP availability listed on Poptin's Free and Growth plans.",
        "url": "https://www.poptin.com/mcp/",
        "github_url": "https://github.com/Poptin-LTD/Poptin-MCP",
        "source": "submission",
        "category": "web-scraping-apis",
        "tags": ["MCP", "Marketing", "Email Campaigns", "Popups", "OAuth", "AI Agents", "Freemium"],
        "pricing_model": "Freemium",
        "stars": 36,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": False,
        "signal_score": 85,
        "verdict": "A clean, official Streamable HTTP + OAuth MCP integration that brings Poptin's popup analytics, segmentation, and email campaign drafting directly into modern AI assistants.",
        "deployment_format": "Remote MCP Server (Streamable HTTP + OAuth)",
        "extensibility": "Model Context Protocol (Claude, ChatGPT, Cursor, VS Code, Codex, Windsurf)",
        "install_command": "",
        "architecture_summary": "Poptin MCP is delivered as a hosted remote MCP server using Streamable HTTP transport and OAuth 2.0 authentication. Rather than requiring local binary installation or static API keys in plaintext config files, compatible MCP clients authenticate directly with a user's Poptin account.",
        "architecture_note": "Available on Poptin Free and Growth plans; exact available actions inside the MCP client depend on the connected Poptin account permissions and the host AI client's MCP support.",
        "date_added": "2026-11-30",
        "featured": False,
        "key_features": [
            {
                "title": "Email Campaign Drafting & Scheduling",
                "description": "Prepare newsletters and announcements from templates or HTML, review audience targeting, send test emails, and confirm before sending or scheduling."
            },
            {
                "title": "Popup, Form & Conversion Insights",
                "description": "Query live popup and form views, conversion rates, and email campaign performance directly through conversational prompts."
            },
            {
                "title": "Audience Segmentation & Coupons",
                "description": "Preview and save audience segments based on contact properties, subscription status, and activity, plus create coupon codes for campaigns."
            },
            {
                "title": "Remote Streamable HTTP + OAuth",
                "description": "Connects securely via OAuth through developers.poptin.com/docs/mcp without running local server processes."
            }
        ],
        "use_cases": [
            "Marketing teams asking Claude or ChatGPT to review which popups converted best this month and draft follow-up campaigns.",
            "Growth operators building targeted audience segments and attaching promotional coupons through natural language.",
            "Developers and marketers inspecting lead-capture performance across forms inside Cursor or VS Code workflows."
        ],
        "pros": [
            "Official remote MCP implementation with OAuth authentication and MIT-licensed public documentation/repo",
            "Included on both Poptin Free and Growth plans without requiring a separate MCP-only subscription",
            "Supports wide MCP client compatibility (Claude, ChatGPT, Cursor, VS Code, Codex, Windsurf, Cline, Goose)"
        ],
        "cons": [
            "Requires a Poptin account and OAuth connection; available actions depend on account tier and client capabilities",
            "Hosted remote MCP service rather than a self-hosted local server"
        ],
        "target_audience": "Marketers, growth teams, and builders using Poptin alongside MCP-enabled AI assistants.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "How do I connect Poptin MCP?",
                "a": "Follow the setup guide at https://developers.poptin.com/docs/mcp to connect your compatible remote MCP client (such as Claude, ChatGPT, Cursor, or VS Code) via OAuth."
            },
            {
                "q": "Which Poptin plans include MCP access?",
                "a": "Poptin lists MCP availability on both its Free and Growth plans; exact supported actions depend on your account and MCP client."
            },
            {
                "q": "Is the Poptin MCP repository open source?",
                "a": "The public Poptin-LTD/Poptin-MCP repository on GitHub is MIT-licensed and provides documentation, client guides, and schemas for connecting to Poptin's remote Streamable HTTP MCP endpoint."
            }
        ]
    },
    {
        "id": "csv-change-report",
        "name": "CSV Change Report",
        "tagline": "Offline Python 3 tool that compares two CSV exports by SKU or ID and reports added, removed, and edited cells",
        "summary": "CSV Change Report is an offline Python 3 utility for comparing two comma-separated UTF-8 CSV exports using a stable key such as SKU, customer ID, or record number. Built to run locally with no extra Python packages, it matches records by key so reordered rows do not trigger false-positive diffs, preserves leading zeros in IDs, flags blank or duplicate keys before writing output, and saves a clean CSV or HTML report showing added rows, removed rows, and old vs. new cell values while keeping source files untouched.",
        "url": "https://huymgo.gumroad.com/l/csv-change-report",
        "github_url": "",
        "source": "submission",
        "category": "developer-tools",
        "tags": ["Python", "CLI", "CSV", "Diff", "Offline", "Data Comparison", "Developer Tools"],
        "pricing_model": "Paid",
        "starting_price": "12",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": False,
        "signal_score": 81,
        "verdict": "A practical, zero-dependency offline Python script for teams who need repeatable, key-matched CSV change audits without risking spreadsheet formula mangling or leading-zero loss.",
        "deployment_format": "Offline Python 3 Script",
        "extensibility": "CSV & HTML Change Report Exports (Standard Library Python 3)",
        "install_command": "",
        "architecture_summary": "CSV Change Report runs strictly offline using standard-library Python 3 with no third-party dependencies, keeping sensitive inventory or customer exports entirely on the user's device.",
        "architecture_note": "Expects comma-separated UTF-8 CSV files with matching column headers. Available as a US$12 one-time Gumroad download (includes script, instructions, two sample files, and expected report), with a free browser demo available for small snapshots.",
        "date_added": "2026-11-30",
        "featured": False,
        "key_features": [
            {
                "title": "Key-Matched Row Alignment",
                "description": "Matches records by a stable identifier (SKU, customer ID, or record number) so reordered rows are never flagged as false changes."
            },
            {
                "title": "Leading-Zero & Data Integrity Preservation",
                "description": "Preserves leading zeros in IDs and checks for blank or duplicate keys prior to generating the change report."
            },
            {
                "title": "Zero-Dependency Offline Python 3",
                "description": "Executes locally with Python 3 standard library only—no external packages or cloud file uploads required."
            },
            {
                "title": "CSV & HTML Audit Reports",
                "description": "Version 1.1 outputs either CSV or HTML reports showing one row per change with old and new values, leaving source CSVs intact."
            }
        ],
        "use_cases": [
            "E-commerce and operations teams auditing daily inventory or catalog CSV exports by SKU.",
            "Analysts reconciling customer or ledger exports where spreadsheet sorting would otherwise break row-by-row diffs.",
            "Privacy-conscious users who cannot upload internal CSV exports to online diff websites."
        ],
        "pros": [
            "Runs 100% offline with standard Python 3 and zero third-party packages",
            "Key-based matching ignores row reordering and preserves leading zeros in IDs",
            "Free browser demo and worked inventory example available before purchasing the US$12 bundle"
        ],
        "cons": [
            "Full offline Python bundle requires a US$12 one-time purchase on Gumroad",
            "Requires comma-separated UTF-8 CSVs with identical column names in both snapshots"
        ],
        "target_audience": "Developers, e-commerce operators, and analysts needing repeatable offline CSV diffs.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "Does CSV Change Report upload my files to a server?",
                "a": "No. The downloaded Python 3 script runs completely offline on your local device with no extra packages."
            },
            {
                "q": "What happens if rows are in a different order between exports?",
                "a": "Records are matched by your chosen stable key (such as SKU or record ID), so reordered rows do not appear as false changes, and leading zeros in IDs are preserved."
            },
            {
                "q": "What file format is required and what is the price?",
                "a": "It expects comma-separated UTF-8 CSV files with matching column headers. The full bundle is US$12 one-time on Gumroad, and a free browser demo is provided for small snapshots."
            }
        ]
    },
    {
        "id": "trustip-ip-blacklist-checker",
        "name": "TrustIP IP Blacklist Checker",
        "tagline": "Free browser-based DNSBL checker displaying per-list responses for mail server IPv4 addresses",
        "summary": "TrustIP IP Blacklist Checker is a free browser diagnostic utility built for developers and mail server operators troubleshooting SMTP bounces and deliverability issues, including self-hosted mail setups. By entering a sending server's IPv4 address from a bounce message or mail log, operators can check public email blocklists (DNSBLs) and view each list's individual status—listed, not listed, or query failed—helping pinpoint exact hits and retries.",
        "url": "https://trustip.org/ip-blacklist-check",
        "github_url": "",
        "source": "submission",
        "category": "security-devops",
        "tags": ["DNSBL", "Email Deliverability", "IPv4", "Mail Server", "DevOps", "Free Tool", "Self-Hosted Mail"],
        "pricing_model": "Free",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": True,
        "signal_score": 80,
        "verdict": "A straightforward, zero-signup IPv4 DNSBL lookup tool that separates 'not listed' from 'query failed' so mail operators never misread an unreachable blocklist as clean.",
        "deployment_format": "Hosted Web Utility (JavaScript Browser Lookup)",
        "extensibility": "Browser Form Lookup & Paired IP/Proxy Diagnostics",
        "install_command": "",
        "architecture_summary": "TrustIP IP Blacklist Checker runs as a hosted browser utility alongside TrustIP's companion IP Lookup (ASN/operator) and Proxy Checker tools. Live DNSBL lookups require JavaScript in the browser.",
        "architecture_note": "Strictly checks IPv4 addresses against public email DNSBLs. Each blocklist returns an independent status (listed, not listed, or query failed) rather than collapsing timeouts into clean passes.",
        "date_added": "2026-11-30",
        "featured": False,
        "key_features": [
            {
                "title": "Per-List DNSBL Breakdown",
                "description": "Displays each public email blocklist's response individually—distinguishing 'listed', 'not listed', and 'query failed'."
            },
            {
                "title": "Self-Hosted Mail Troubleshooting",
                "description": "Tailored for inspecting sending IPv4 addresses extracted directly from SMTP bounce messages or mail server logs."
            },
            {
                "title": "Companion Network Diagnostics",
                "description": "Links cleanly with TrustIP's IP Lookup (ASN and network operator) and Proxy Checker, plus PTR and delisting guides."
            },
            {
                "title": "Zero-Signup Free Access",
                "description": "Available immediately in the browser without registration, credit cards, or usage paywalls."
            }
        ],
        "use_cases": [
            "Operators running self-hosted Postfix/Mailcow/Stalwart servers diagnosing sudden SMTP rejection bounces.",
            "DevOps teams checking whether a newly provisioned cloud VPS IPv4 address carries prior DNSBL listings.",
            "Engineers verifying which specific blocklists timed out ('query failed') and require re-checking."
        ],
        "pros": [
            "Completely free with no account registration required",
            "Transparently separates 'query failed' from 'not listed' to prevent false confidence",
            "Includes practical troubleshooting guides for PTR records and blocklist removal"
        ],
        "cons": [
            "Live lookups require JavaScript in a browser and cover IPv4 mail blocklists only",
            "Blocklist status alone does not guarantee inbox placement (domain reputation and SPF/DKIM/DMARC also apply)"
        ],
        "target_audience": "DevOps engineers, sysadmins, and self-hosted mail server operators.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "What does 'query failed' mean on TrustIP IP Blacklist Checker?",
                "a": "It means that specific DNSBL operator did not return a usable answer during the query, so it should be retried or checked directly rather than treated as 'not listed'."
            },
            {
                "q": "Does it support IPv6 or require an account?",
                "a": "No account is required. Currently the tool queries IPv4 mail blocklists using your browser (JavaScript required for live lookups)."
            },
            {
                "q": "If all lists show 'not listed', will my emails always reach the inbox?",
                "a": "Not necessarily—TrustIP notes that email delivery also depends on other private blocklists, domain reputation, PTR records, and mail authentication (SPF/DKIM/DMARC)."
            }
        ]
    },
    {
        "id": "datasimula",
        "name": "DataSimula",
        "tagline": "Browser-based synthetic data and API test-fixture generator with JSON Schema and SQLite SQL export",
        "summary": "DataSimula is a browser-based synthetic data and test-fixture generator enabling developers to turn a JSON Schema, preset template, or dataset description into repeatable fictional test inputs. It supports generating valid API request bodies alongside deliberately invalid examples paired with expected failure paths, pairwise combinations of Boolean and enum settings, linked multi-table exports, and downloads in CSV, JSON, JSONL, or SQLite SQL—currently offered free for a limited time.",
        "url": "https://datasimula.com",
        "github_url": "",
        "source": "submission",
        "category": "testing-qa",
        "tags": ["Synthetic Data", "Test Fixtures", "JSON Schema", "SQLite", "API Testing", "Pairwise Testing"],
        "pricing_model": "Free",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": True,
        "signal_score": 82,
        "verdict": "A thoughtful browser fixture generator that goes beyond random lorem ipsum by producing invalid negative test payloads, pairwise enum/boolean coverage, and linked SQLite tables.",
        "deployment_format": "Hosted Browser Generator",
        "extensibility": "CSV, JSON, JSONL & SQLite SQL Exports; JSON Schema Input",
        "install_command": "",
        "architecture_summary": "DataSimula runs in the browser, offering pre-built operational templates (API request logs, webhook retries, payment lifecycles, database queries) alongside custom dataset descriptions and JSON Schema fixture synthesis.",
        "architecture_note": "The hosted browser generator is free for a limited time, allowing developers to evaluate generated test sets and JSON Schema fixtures without upfront contracts.",
        "date_added": "2026-11-30",
        "featured": False,
        "key_features": [
            {
                "title": "Valid & Deliberately Invalid API Fixtures",
                "description": "Generates compliant API request bodies from JSON Schema as well as negative test examples tagged with expected failures and field paths."
            },
            {
                "title": "Pairwise Boolean & Enum Coverage",
                "description": "Exercises combinations of Boolean flags and enum options using pairwise coverage to reduce redundant test cases."
            },
            {
                "title": "Linked Multi-Table Dataset Synthesis",
                "description": "Creates relationally linked tables across realistic engineering domains like webhook retries, idempotency checks, and payment lifecycles."
            },
            {
                "title": "Multi-Format Browser Exports",
                "description": "Exports generated datasets directly in CSV, JSON, JSONL, or SQLite SQL formats."
            }
        ],
        "use_cases": [
            "Backend engineers seeding integration test databases with linked SQLite SQL or JSONL datasets.",
            "API developers validating schema error handling with deliberately invalid negative fixtures.",
            "QA teams testing complex feature-flag and enum matrices using pairwise coverage."
        ],
        "pros": [
            "Generates both valid and deliberately invalid API examples with expected failure paths",
            "Supports pairwise Boolean/enum combinations and linked multi-table exports",
            "Supports CSV, JSON, JSONL, and SQLite SQL exports directly from the browser"
        ],
        "cons": [
            "Hosted generator is noted as free for a limited time (long-term pricing not yet fixed)",
            "Closed hosted web app without a self-hostable open-source repository"
        ],
        "target_audience": "Backend developers, API engineers, and QA automation practitioners.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "What export formats does DataSimula support?",
                "a": "DataSimula exports generated datasets in CSV, JSON, JSONL, and SQLite SQL."
            },
            {
                "q": "Can it generate negative test cases for API validation?",
                "a": "Yes. From a JSON Schema, it can generate both valid API request bodies and deliberately invalid examples paired with the expected failure and field path."
            },
            {
                "q": "Is DataSimula permanently free?",
                "a": "DataSimula states that the hosted browser generator is currently free for a limited time so developers can trial generated test sets before adopting it."
            }
        ]
    },
    {
        "id": "agent-barn",
        "name": "Agent Barn",
        "tagline": "Apache-2.0 self-hosted AI agent control plane for Slack, Teams, Telegram, and Discord on Kubernetes",
        "summary": "Agent Barn is an open-source (Apache-2.0) control plane for AI agents built by AAI Labs, designed to run inside your own Kubernetes cluster via Helm charts and PostgreSQL. Teams interact with agents directly inside Slack, Microsoft Teams, Telegram, Discord, or email while agents operate across Jira, GitHub, Confluence, Bitbucket, and Gmail. Each agent runs in its own pod with a dedicated LiteLLM virtual key, recording full conversation history, tool calls, domain events, and per-agent token spend.",
        "url": "https://agentbarn.dev",
        "github_url": "https://github.com/aai-labs/agent-barn",
        "source": "submission",
        "category": "ai-agents",
        "tags": ["AI Agents", "Kubernetes", "Self-Hosted", "Open Source", "Slack", "Helm", "LiteLLM"],
        "pricing_model": "Open Source",
        "stars": 114,
        "primary_alternative": "",
        "is_self_hostable": True,
        "no_signup_required": True,
        "signal_score": 89,
        "verdict": "A production-minded, Apache-2.0 Kubernetes control plane for teams who want Slack/Teams-native AI coworkers with strict pod isolation, encrypted credentials, and per-agent cost attribution.",
        "deployment_format": "Self-Hosted Kubernetes (Helm + PostgreSQL + LiteLLM)",
        "extensibility": "Versioned Markdown Agent Templates, Reusable Skills, Slack/Teams/Discord/Telegram & Jira/GitHub/Confluence",
        "install_command": "git clone https://github.com/aai-labs/agent-barn.git",
        "architecture_summary": "Agent Barn deploys inside your own Kubernetes namespace—housing the control plane, PostgreSQL (with encrypted-at-rest credentials), a LiteLLM model proxy, and one isolated pod per running agent supporting runtimes such as Hermes and OpenClaw.",
        "architecture_note": "Apache-2.0 open source. Outbound traffic routes through the self-operated LiteLLM proxy (e.g., to OpenRouter) and configured tool APIs; optional product usage analytics can be toggled off.",
        "date_added": "2026-11-30",
        "featured": False,
        "key_features": [
            {
                "title": "Chat-Native Multi-Channel Operations",
                "description": "Teams collaborate with AI coworkers inside Slack, Microsoft Teams, Telegram, Discord, or email without adopting a separate workspace."
            },
            {
                "title": "Pod-Isolated Kubernetes & LiteLLM Proxy",
                "description": "Runs one pod per agent in your cluster namespace, assigning each agent its own LiteLLM virtual key and per-agent token spend tracking."
            },
            {
                "title": "Reusable Markdown Templates & Tool Skills",
                "description": "Define agent roles, instructions, and guardrails in versioned Markdown bundles and connect Jira, GitHub, Confluence, Bitbucket, and Gmail."
            },
            {
                "title": "Multi-Tenant Roles & Complete Audit Trail",
                "description": "Provides data-layer tenant/role isolation alongside full conversation logs, tool-call traces, and domain-event history."
            }
        ],
        "use_cases": [
            "Engineering teams running automated weekly Jira/GitHub/Confluence delivery reports directly in Slack or Teams.",
            "Security-conscious organizations requiring encrypted-at-rest credentials and self-hosted Kubernetes pod isolation for AI agents.",
            "Platform teams attributing LLM token spend per agent rather than receiving one opaque monthly invoice."
        ],
        "pros": [
            "Permissive Apache-2.0 license with zero per-seat SaaS rent",
            "Strong enterprise architecture: Kubernetes pod isolation, PostgreSQL encrypted credentials, and per-agent LiteLLM virtual keys",
            "Integrates directly into Slack, Microsoft Teams, Telegram, and Discord where teams already work"
        ],
        "cons": [
            "Requires Kubernetes (or k3d) and Helm operational familiarity to self-host",
            "External LLM API and tool integration costs (e.g., via OpenRouter/LiteLLM) still apply separately"
        ],
        "target_audience": "Platform engineers, DevOps teams, and organizations deploying self-hosted multi-agent workflows.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "Where does Agent Barn run and what infrastructure does it require?",
                "a": "Agent Barn is self-hosted in your own Kubernetes cluster namespace using Helm charts, Helmfile, PostgreSQL, and a LiteLLM proxy—running one pod per active agent."
            },
            {
                "q": "Which chat channels and developer tools are supported?",
                "a": "Users interact via Slack, Microsoft Teams, Telegram, Discord, or email, while agents connect to tools including Jira, GitHub, Confluence, Bitbucket, and Gmail."
            },
            {
                "q": "How does Agent Barn handle licensing and model keys?",
                "a": "It is open-source under the Apache-2.0 license. Each agent receives its own virtual key on your self-hosted LiteLLM proxy for per-agent token and cost attribution."
            }
        ]
    },
    {
        "id": "patchwork",
        "name": "Patchwork",
        "tagline": "AGPL-3.0 keyboard-first, self-hosted engineering ticketing and Kanban tracker without Docker",
        "summary": "Patchwork is an open-source (AGPL-3.0) engineering ticketing and Kanban issue-tracking system built to self-host natively on Windows and Linux without Docker containers. Powered by Node.js (>=20), PostgreSQL (using LISTEN/NOTIFY and GIN full-text search), and MinIO presigned uploads, it delivers keyboard-first navigation, a Ctrl+K command palette with slash commands, WIP capacity gauges, and HMAC-SHA256 webhooks with zero per-seat rent.",
        "url": "https://getpatchwork.in",
        "github_url": "https://github.com/Pratyush-Nirwan/patchwork",
        "source": "submission",
        "category": "open-source",
        "tags": ["Ticketing", "Kanban", "Issue Tracking", "Self-Hosted", "Open Source", "TypeScript", "PostgreSQL"],
        "pricing_model": "Open Source",
        "stars": 2,
        "primary_alternative": "Linear",
        "is_self_hostable": True,
        "no_signup_required": True,
        "signal_score": 84,
        "verdict": "A refreshing, zero-Docker self-hosted alternative to Jira and Linear—bringing fast Ctrl+K keyboard workflows and PostgreSQL-native real-time Kanban boards to native Windows and Linux servers.",
        "deployment_format": "Native Windows & Linux (Node.js + PostgreSQL + MinIO)",
        "extensibility": "HMAC-SHA256 Webhooks, Slash Commands & Ctrl+K Command Palette",
        "install_command": "git clone https://github.com/Pratyush-Nirwan/patchwork.git",
        "architecture_summary": "Patchwork runs natively on Windows and Linux using Node.js (>=20), PostgreSQL, and MinIO—eliminating Docker container overhead while leveraging PostgreSQL LISTEN/NOTIFY for live board updates and GIN indexes for full-text search.",
        "architecture_note": "Released under AGPL-3.0 (currently v0.8.1-beta) with AES-256-GCM setup tokens, MinIO presigned uploads, and all roles, boards, webhooks, and email digests unlocked without per-seat licensing.",
        "date_added": "2026-11-30",
        "featured": False,
        "key_features": [
            {
                "title": "Native Windows & Linux Without Docker",
                "description": "Installs and runs directly on Windows and Linux servers using Node.js 20+, PostgreSQL, and MinIO with zero containerization required."
            },
            {
                "title": "Keyboard-First Ctrl+K & Slash Commands",
                "description": "Spotlight-style Ctrl+K command bar with labeled pills, slash command hints, and fast issue panel navigation."
            },
            {
                "title": "Real-Time Kanban & WIP Gauges",
                "description": "Powered by PostgreSQL LISTEN/NOTIFY for live board updates, team/project ticket tracking, and WIP capacity gauges."
            },
            {
                "title": "Built-In Security & Full-Text Search",
                "description": "Includes PostgreSQL GIN full-text search, MinIO presigned attachment uploads, AES-256-GCM setup tokens, and HMAC-SHA256 webhooks."
            }
        ],
        "use_cases": [
            "Engineering teams wanting a fast, keyboard-driven Linear-style ticketing workflow hosted on internal Windows or Linux VMs without Docker.",
            "Organizations eliminating per-seat SaaS rent on Jira or Linear while keeping all boards, roles, and webhooks unlocked.",
            "Self-hosters already running PostgreSQL who prefer direct native process deployment."
        ],
        "pros": [
            "Zero Docker requirement—runs natively on both Windows and Linux",
            "AGPL-3.0 open-source license with all roles, Kanban boards, webhooks, and email digests included and no seat limits",
            "Clean engineering stack leveraging PostgreSQL LISTEN/NOTIFY, GIN search, and MinIO presigned URLs"
        ],
        "cons": [
            "Currently in beta (v0.8.1-beta) with an early GitHub community",
            "Requires provisioning Node.js (>=20), PostgreSQL, and MinIO natively on the host"
        ],
        "target_audience": "Software engineering teams, tech leads, and self-hosters seeking a lightweight alternative to Jira and Linear.",
        "comparison_vs_alt": "Unlike hosted per-seat SaaS platforms such as Linear and Jira, Patchwork runs natively on your own Windows or Linux infrastructure under AGPL-3.0 without Docker or per-user licensing fees.",
        "faqs": [
            {
                "q": "Does Patchwork require Docker to self-host?",
                "a": "No. Patchwork is explicitly built for native installation on Windows and Linux without Docker containers."
            },
            {
                "q": "What backend dependencies does Patchwork use?",
                "a": "It runs on Node.js (>=20), PostgreSQL (for storage, LISTEN/NOTIFY real-time updates, and GIN full-text search), and MinIO (for presigned uploads)."
            },
            {
                "q": "Are any features paywalled behind per-seat tiers?",
                "a": "No. Released under AGPL-3.0 (currently v0.8.1-beta), all features including roles, Kanban boards, webhooks, and email digests are unlocked with zero seat limits."
            }
        ]
    }
]

NEW_REVIEWS = {
    "poptin-mcp": {
        "article_title": "Poptin MCP Analysis: Streamable HTTP, OAuth Security, and Conversational Marketing Automation",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "Poptin MCP provides a clean, official remote MCP bridge—letting marketers manage popups, segments, and email campaigns via OAuth inside Claude, ChatGPT, or Cursor.",
        "chapters": [
            {
                "id": "conversational-marketing-ops",
                "number": "01",
                "title": "Bringing Lead Capture & Email Ops Into AI Assistants",
                "content": "Marketers routinely bounce between analytics dashboards, popup editors, and email campaign builders just to answer simple questions like which exit-intent popup converted best or to draft a quick follow-up newsletter. Poptin MCP exposes those core marketing workflows directly to MCP-enabled assistants—spanning Claude, ChatGPT, Cursor, VS Code, Windsurf, and Codex—so teams can inspect conversion metrics and prepare campaigns conversationally."
            },
            {
                "id": "streamable-http-oauth-architecture",
                "number": "02",
                "title": "Remote Architecture: Streamable HTTP Transport and OAuth 2.0",
                "content": "Rather than asking non-technical marketers to install local stdio binaries or paste long-lived API keys into JSON configs, Poptin operates a remote MCP server over Streamable HTTP authenticated via OAuth. Clients connect using the official endpoint documented at `developers.poptin.com/docs/mcp`, while the MIT-licensed `Poptin-LTD/Poptin-MCP` GitHub repository provides client setup guides and documentation."
            },
            {
                "id": "campaign-review-and-segmentation",
                "number": "03",
                "title": "Human-Reviewed Campaigns, Segmentation, and Plan Availability",
                "content": "Within the MCP session, assistants can draft email campaigns using existing templates or custom HTML, preview target segments based on contact properties and subscription status, send test emails, create coupon codes, and review popup or form results before a human confirms sending or scheduling. Poptin includes MCP support on both its Free and Growth plans, with exact capabilities governed by the connected account and client."
            },
            {
                "id": "operational-verdict-poptin-mcp",
                "number": "04",
                "title": "Operational Verdict: Frictionless Remote MCP for Existing Poptin Users",
                "content": "For growth teams already using Poptin for popups, forms, and email marketing, Poptin MCP is a zero-friction productivity upgrade. OAuth-secured remote connectivity removes local setup headaches while keeping campaign review and confirmation safely in human hands."
            }
        ],
        "tool_id": "poptin-mcp",
        "model_used": "editorial-team",
        "generated_at": "2026-11-30T10:22:00.000000+00:00"
    },
    "csv-change-report": {
        "article_title": "CSV Change Report Overview: Key-Matched Offline Python Diffs Without Spreadsheet Pitfalls",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "CSV Change Report delivers a focused offline Python 3 diff workflow—matching rows by SKU or ID and preserving leading zeros so inventory audits stay reliable.",
        "chapters": [
            {
                "id": "spreadsheet-diff-pitfalls",
                "number": "01",
                "title": "Why Line-by-Line Diffs and Spreadsheets Fail on Exported CSVs",
                "content": "Comparing two exported inventory or customer CSVs in plain `diff` or Excel frequently turns simple updates into noisy messes: reordered rows generate hundreds of false edits, and spreadsheet auto-formatting silently strips leading zeros from SKUs or IDs. CSV Change Report solves this narrow problem by matching rows strictly on a stable key such as SKU, customer ID, or record number."
            },
            {
                "id": "offline-python-standard-lib",
                "number": "02",
                "title": "Zero-Dependency Offline Execution & Pre-Report Key Validation",
                "content": "Packaged as a standalone Python 3 script requiring zero third-party libraries, the tool executes entirely on the user's local machine—keeping source CSVs untouched and confidential data off third-party web converters. Before writing a report, it validates matching column headers across comma-separated UTF-8 files and flags blank or duplicate keys that would otherwise corrupt reconciliation."
            },
            {
                "id": "csv-html-output-and-pricing",
                "number": "03",
                "title": "Actionable CSV/HTML Reports and Commercial Packaging",
                "content": "Version 1.1 outputs either a structured CSV or a readable HTML report listing one row per change alongside exact old and new cell values, added rows, and removed rows. Prospective buyers can test a free browser demo on small snapshots and inspect the worked inventory example prior to purchasing the US$12 one-time Gumroad bundle."
            },
            {
                "id": "operational-verdict-csv-diff",
                "number": "04",
                "title": "Operational Verdict: Clean, Repeatable Audits for Ops and Analysts",
                "content": "For operations managers, store owners, and analysts who regularly compare CSV snapshots by ID, CSV Change Report provides a reliable, zero-dependency local utility that eliminates manual VLOOKUP or fragile spreadsheet macros."
            }
        ],
        "tool_id": "csv-change-report",
        "model_used": "editorial-team",
        "generated_at": "2026-11-30T10:22:00.000000+00:00"
    },
    "trustip-ip-blacklist-checker": {
        "article_title": "TrustIP IP Blacklist Checker Overview: Per-DNSBL Transparency for Mail Server Troubleshooting",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "TrustIP IP Blacklist Checker gives self-hosted mail operators clear per-DNSBL answers—separating genuine clean checks from 'query failed' timeouts.",
        "chapters": [
            {
                "id": "smtp-bounce-diagnostics",
                "number": "01",
                "title": "Diagnosing SMTP Rejections on Self-Hosted Mail Servers",
                "content": "When a self-hosted mail server or freshly provisioned VPS encounters an SMTP bounce citing a public blocklist, operators need fast confirmation of which DNSBL flagged their sending IPv4 address. TrustIP IP Blacklist Checker provides a direct, no-signup browser lookup built around the exact IPv4 address extracted from bounce logs."
            },
            {
                "id": "distinguishing-failed-queries",
                "number": "02",
                "title": "Why Separating 'Not Listed' From 'Query Failed' Matters",
                "content": "Many generic blacklist checkers hide DNS timeouts behind a green checkmark, misleading admins into thinking an IP is clear when a query actually failed. TrustIP displays each public email blocklist's response independently—explicitly labeling `listed`, `not listed`, or `query failed` so operators know exactly which lists hit and which checks need retrying."
            },
            {
                "id": "holistic-deliverability-context",
                "number": "03",
                "title": "PTR Records, Delisting Steps, and Companion IP Tools",
                "content": "Alongside live JavaScript-powered DNSBL queries, the page links directly to TrustIP's IP Lookup (ASN and network operator), Proxy Checker, PTR record verification instructions, and blocklist removal guides—reminding operators that inbox delivery also depends on domain reputation and authentication."
            },
            {
                "id": "operational-verdict-trustip",
                "number": "04",
                "title": "Operational Verdict: Dependable Free Bookmark for DevOps & Sysadmins",
                "content": "Free, instant, and refreshingly honest about query failures and IPv4-only scope, TrustIP IP Blacklist Checker is a practical diagnostic bookmark for anyone maintaining self-hosted email infrastructure."
            }
        ],
        "tool_id": "trustip-ip-blacklist-checker",
        "model_used": "editorial-team",
        "generated_at": "2026-11-30T10:22:00.000000+00:00"
    },
    "datasimula": {
        "article_title": "DataSimula Overview: Pairwise Fixtures, Negative API Payloads, and Multi-Format Test Synthesis",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "DataSimula elevates browser test-data generation beyond dummy rows by producing invalid API fixtures with expected failure paths, pairwise combinations, and linked SQLite SQL.",
        "chapters": [
            {
                "id": "beyond-random-mock-rows",
                "number": "01",
                "title": "The Test-Fixture Gap: Why Random Mock Data Misses Edge Cases",
                "content": "Standard mock data generators excel at producing random names and emails, yet fall short when backend engineers need repeatable API request logs, linked relational tables, or edge-case payloads to verify schema validation errors. DataSimula targets these engineering workflows directly inside the browser."
            },
            {
                "id": "negative-cases-and-pairwise",
                "number": "02",
                "title": "JSON Schema Negative Payloads and Pairwise Matrix Coverage",
                "content": "Given a JSON Schema or dataset description, DataSimula synthesizes both valid API request bodies and deliberately invalid examples annotated with their expected failure and field path. Furthermore, it applies pairwise coverage across Boolean and enum combinations—helping QA and API teams test complex option matrices efficiently."
            },
            {
                "id": "linked-tables-and-export-formats",
                "number": "03",
                "title": "Linked Tables, Domain Templates, and SQLite/JSONL Exports",
                "content": "Beyond custom schemas, DataSimula ships ready-made starting templates covering webhook retries, idempotency checks, CI builds, payment lifecycles, and database queries. Datasets support linked tables and export directly to CSV, JSON, JSONL, or SQLite SQL—currently offered free for a limited time in the hosted browser tool."
            },
            {
                "id": "operational-verdict-datasimula",
                "number": "04",
                "title": "Operational Verdict: High-Utility Fixture Prototyping for Backend & QA",
                "content": "While long-term pricing after the limited-time free window remains to be seen, DataSimula's combination of negative API examples, pairwise coverage, and SQLite SQL output makes it immediately valuable for seeding integration tests."
            }
        ],
        "tool_id": "datasimula",
        "model_used": "editorial-team",
        "generated_at": "2026-11-30T10:22:00.000000+00:00"
    },
    "agent-barn": {
        "article_title": "Agent Barn Architecture: Pod-Isolated Kubernetes Control Plane for Chat-Native AI Coworkers",
        "reading_time": "5 min read",
        "editorial_verdict_callout": "Agent Barn combines chat-native Slack/Teams UX with serious Kubernetes engineering—isolating each AI agent in its own pod with encrypted credentials and per-agent LiteLLM cost tracking.",
        "chapters": [
            {
                "id": "chat-native-agent-control-plane",
                "number": "01",
                "title": "Meeting Teams in Slack, Teams, Discord, and Telegram",
                "content": "Forcing employees into yet another AI web portal slows down adoption. Agent Barn flips the model by placing AI coworkers directly inside Slack, Microsoft Teams, Telegram, Discord, and email—allowing teams to ask for weekly delivery reports, inspect Jira blockers, or schedule recurring summaries right inside existing channels."
            },
            {
                "id": "kubernetes-pod-and-litellm-isolation",
                "number": "02",
                "title": "Self-Hosted Kubernetes Isolation, PostgreSQL Encryption, and LiteLLM Keys",
                "content": "Under the hood, Agent Barn (Apache-2.0, built by AAI Labs) runs entirely inside your own Kubernetes namespace via Helm charts and Helmfile. Each running agent operates in an isolated pod (supporting runtimes like Hermes and OpenClaw) backed by PostgreSQL with encrypted-at-rest tool credentials and a dedicated virtual key on your self-hosted LiteLLM proxy—enabling per-agent token and spend attribution."
            },
            {
                "id": "versioned-markdown-templates-and-auditing",
                "number": "03",
                "title": "Versioned Markdown Templates, Enterprise Tools, and Full Auditability",
                "content": "Engineers define agent roles, instructions, and guardrails in versioned Markdown bundles and assign reusable skills spanning Jira, Confluence, GitHub, Bitbucket, and Gmail. Multi-tenant organization and per-agent access roles are enforced in the data layer alongside complete conversation logs, tool-call traces, and domain-event trails."
            },
            {
                "id": "operational-verdict-agent-barn",
                "number": "04",
                "title": "Operational Verdict: Enterprise-Grade Self-Hosted Agent Infrastructure",
                "content": "With zero per-seat licensing under Apache-2.0 and transparent outbound routing via your own LiteLLM proxy, Agent Barn is an impressive open-source control plane for engineering organizations comfortable operating Kubernetes and Helm."
            }
        ],
        "tool_id": "agent-barn",
        "model_used": "editorial-team",
        "generated_at": "2026-11-30T10:22:00.000000+00:00"
    },
    "patchwork": {
        "article_title": "Patchwork Architecture: Native Zero-Docker Engineering Ticketing on Node.js, PostgreSQL, and MinIO",
        "reading_time": "5 min read",
        "editorial_verdict_callout": "Patchwork proves self-hosted engineering ticketing doesn't need heavy Docker stacks—delivering Ctrl+K Kanban speed natively on Windows and Linux under AGPL-3.0.",
        "chapters": [
            {
                "id": "escaping-per-seat-and-docker-bloat",
                "number": "01",
                "title": "Escaping Per-Seat Rent and Mandatory Container Overhead",
                "content": "Engineering teams seeking alternatives to Linear or Jira often hit two roadblocks: steep per-seat SaaS pricing or self-hosted clones requiring multi-container Docker Compose orchestration. Patchwork takes a refreshingly direct native path—running directly on Windows and Linux servers with zero Docker containers and zero seat limits under AGPL-3.0."
            },
            {
                "id": "postgres-listen-notify-and-gin-search",
                "number": "02",
                "title": "System Stack: Node.js 20+, PostgreSQL LISTEN/NOTIFY, and MinIO",
                "content": "Built in TypeScript on Node.js (>=20), PostgreSQL, and MinIO, Patchwork extracts maximum capability from minimal moving parts. Live Kanban board synchronization leverages PostgreSQL `LISTEN/NOTIFY` rather than external message brokers, full-text ticket search uses PostgreSQL GIN indexes, and file attachments route via MinIO presigned uploads alongside AES-256-GCM setup tokens and HMAC-SHA256 webhooks."
            },
            {
                "id": "keyboard-first-kanban-ergonomics",
                "number": "03",
                "title": "Keyboard-First Navigation, Ctrl+K Labeled Pills, and WIP Gauges",
                "content": "Designed for daily engineering velocity, the interface centers around a Spotlight-style `Ctrl+K` command bar with slash-command ghost hints, labeled pills, slide-over ticket panels, and Kanban boards featuring WIP capacity gauges—unlocking all roles, boards, webhooks, and email digests out of the box."
            },
            {
                "id": "operational-verdict-patchwork",
                "number": "04",
                "title": "Operational Verdict: Lean Self-Hosted Ticketing Worth Watching",
                "content": "Although currently in beta (v0.8.1-beta) and requiring native Node.js, PostgreSQL, and MinIO setup, Patchwork's clean architecture and strict anti-bloat philosophy make it an appealing self-hosted contender against Linear and Jira."
            }
        ],
        "tool_id": "patchwork",
        "model_used": "editorial-team",
        "generated_at": "2026-11-30T10:22:00.000000+00:00"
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
