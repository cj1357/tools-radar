# -*- coding: utf-8 -*-
"""
1. Update mailbox-evidence-checker CTA URL/label & demo_url per Robert Hampton's request.
2. Catalog Issue #21 (Kunavo) + 3 email submissions (NotchNook Windows, Switchfrog, Agent Studio by STAR TEC).
"""

import json
import os

BASE_DIR = r"d:\_projectsTYweb\tools-radar"
all_tools_file = os.path.join(BASE_DIR, "data", "all_tools.json")
editorial_file = os.path.join(BASE_DIR, "data", "editorial_reviews.json")

NEW_TOOLS = [
    {
        "id": "kunavo",
        "name": "Kunavo",
        "tagline": "Independent prepaid OpenAI-compatible API gateway with per-key usage tracking and CSV exports",
        "summary": "Kunavo is an independent, prepaid OpenAI-compatible API gateway built for developers integrating LLM requests. Teams use a Kunavo API key backed by a single account prepaid balance, organize keys into groups with monthly spending limits, inspect per-key usage programmatically via the Usage API, and export usage records as CSV.",
        "url": "https://kunavo.com/",
        "github_url": "",
        "source": "github_issue",
        "category": "web-scraping-apis",
        "tags": ["API Gateway", "OpenAI Compatible", "Usage Tracking", "CSV Export", "Developer Tools", "Pay As You Go"],
        "pricing_model": "Usage-based",
        "starting_price": "1",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": False,
        "signal_score": 82,
        "verdict": "A straightforward, prepaid OpenAI-compatible API gateway focused on per-key spend limits, group budgets, Usage API visibility, and CSV exports.",
        "deployment_format": "Hosted OpenAI-Compatible REST API",
        "extensibility": "Usage API, Key Groups & CSV Usage Exports",
        "install_command": "",
        "architecture_summary": "Kunavo operates as a hosted OpenAI-compatible gateway routed against one account prepaid balance, adding per-key grouping, monthly spend caps, Usage API queries, and CSV export endpoints.",
        "architecture_note": "Paid prepaid usage model with no free inference tier. Documentation covers the API, usage endpoints, and key groups at kunavo.com/docs.",
        "date_added": "2026-12-07",
        "featured": False,
        "key_features": [
            {
                "title": "Prepaid OpenAI-Compatible Gateway",
                "description": "Send model requests using a Kunavo key drawn against a single account-wide prepaid balance."
            },
            {
                "title": "Per-Key Usage API & CSV Exports",
                "description": "Query current key consumption via the documented Usage API or export usage logs to CSV."
            },
            {
                "title": "Key Groups & Monthly Spending Limits",
                "description": "Organize API keys into groups with configurable monthly spending caps drawing from the shared balance."
            }
        ],
        "use_cases": [
            "Developers enforcing monthly spend caps per project or environment using key groups.",
            "Teams exporting OpenAI-compatible API usage logs as CSV for internal billing reconciliation."
        ],
        "pros": [
            "Clean OpenAI-compatible API interface with prepaid balance control",
            "Built-in Usage API, CSV export, and key-group monthly spending limits"
        ],
        "cons": [
            "Prepaid usage only with no free inference tier",
            "Closed hosted gateway without an open-source self-hosted release"
        ],
        "target_audience": "Developers and engineering teams managing multi-key LLM API budgets.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "Does Kunavo offer a free inference tier?",
                "a": "No. Kunavo uses a paid prepaid usage model without a free inference tier."
            },
            {
                "q": "How can I track key spending?",
                "a": "You can inspect per-key usage via the Usage API, organize keys into groups with monthly spending limits, and export usage data as CSV."
            }
        ]
    },
    {
        "id": "notchnook-windows",
        "name": "NotchNook Windows",
        "tagline": "Windows desktop pill showing live Claude Code and Codex session status alongside tray, notes, and media",
        "summary": "NotchNook Windows (published by lo.cafe) brings an interactive top-of-desktop pill to Windows 10 22H2 and Windows 11 x64. Beyond a file-drop tray, quick notes, timers, and media controls, it displays live status for connected Claude Code and Codex sessions so developers can monitor coding agents without switching windows.",
        "url": "https://notchnook.win/",
        "github_url": "",
        "source": "submission",
        "category": "productivity",
        "tags": ["Windows", "Desktop App", "Claude Code", "Codex", "Productivity", "Tray Utility"],
        "pricing_model": "Paid",
        "starting_price": "1",
        "stars": 0,
        "primary_alternative": "Notchzy",
        "is_self_hostable": False,
        "no_signup_required": True,
        "signal_score": 84,
        "verdict": "A polished Windows desktop overlay that pairs Dynamic-Island-style file tray, timers, and media controls with live Claude Code and Codex session monitoring.",
        "deployment_format": "Native Windows Desktop App (Win 10 22H2 & Win 11 x64)",
        "extensibility": "Claude Code & Codex Session Status, File Drop Tray & Media Controls",
        "install_command": "",
        "architecture_summary": "NotchNook Windows runs locally on Windows 10 22H2 and Windows 11 x64 as a top-edge overlay pill, surfacing coding agent session state, drag-and-drop file tray storage, notes, timers, and media playback.",
        "architecture_note": "Commercial Windows desktop app offering a 48-hour free trial followed by a one-time purchase covering up to two PCs.",
        "date_added": "2026-12-07",
        "featured": False,
        "key_features": [
            {
                "title": "Claude Code & Codex Session Monitor",
                "description": "View live status of connected coding agent sessions right from the desktop pill without alt-tabbing."
            },
            {
                "title": "Top-Edge File Drop Tray",
                "description": "Drag files into the desktop tray for temporary staging and retrieve them whenever needed."
            },
            {
                "title": "Notes, Timers & Media Controls",
                "description": "Access quick scratchpad notes, countdown timers, and media controls from the top of the screen."
            }
        ],
        "use_cases": [
            "Developers running long Claude Code or Codex tasks who want passive status visibility at the top of their Windows monitor.",
            "Power users staging temporary screenshots or files in a quick-access top-edge tray."
        ],
        "pros": [
            "One-time purchase covering up to 2 PCs after a 48-hour trial (no recurring subscription)",
            "Tracks Claude Code and Codex session status natively on Windows 10 22H2 and Windows 11 x64"
        ],
        "cons": [
            "Windows-only commercial binary (no Linux/macOS or open-source release)"
        ],
        "target_audience": "Windows developers using Claude Code or Codex, and desktop productivity users.",
        "comparison_vs_alt": "Alongside other Windows desktop pill apps like Notchzy, NotchNook Windows adds dedicated live status visibility for Claude Code and Codex sessions.",
        "faqs": [
            {
                "q": "What Windows versions are supported?",
                "a": "NotchNook Windows supports Windows 10 22H2 and Windows 11 x64."
            },
            {
                "q": "How is NotchNook Windows licensed?",
                "a": "It includes a 48-hour trial followed by a one-time purchase valid for up to two PCs."
            }
        ]
    },
    {
        "id": "switchfrog",
        "name": "Switchfrog",
        "tagline": "Detect AI browser agents in your product, identify which accounts they use, and respond in real time",
        "summary": "Switchfrog (backed by a16z speedrun) is an AI agent detection and analytics platform built for product, security, and growth teams whose customers use browser agents such as Claude in Chrome or OpenClaw. It classifies human vs. agent sessions across web pages, identifies which specific agent drives a session and which account it uses, and lets teams respond to agent activity in real time.",
        "url": "https://switchfrog.com/",
        "github_url": "",
        "source": "submission",
        "category": "ai-agents",
        "tags": ["AI Agents", "Agent Detection", "Analytics", "Security", "Browser Agents", "Free Tool"],
        "pricing_model": "Free",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": False,
        "signal_score": 85,
        "verdict": "A timely analytics and detection layer for SaaS teams—distinguishing human users from browser-driving AI agents like Claude in Chrome and OpenClaw in real time.",
        "deployment_format": "Hosted Web Analytics & Detection Platform",
        "extensibility": "Human vs. Agent Classification, Session Attribution & Real-Time Response",
        "install_command": "",
        "architecture_summary": "Switchfrog monitors web product sessions to classify human vs. AI browser agent traffic, attributing sessions to specific agents and customer accounts while enabling real-time responses.",
        "architecture_note": "Backed by a16z speedrun and currently listed with a Free tier at switchfrog.com.",
        "date_added": "2026-12-07",
        "featured": False,
        "key_features": [
            {
                "title": "Human vs. AI Agent Classification",
                "description": "Distinguishes human sessions from AI browser agents across product pages."
            },
            {
                "title": "Agent & Account Attribution",
                "description": "Identifies which agent drives a session (such as Claude in Chrome or OpenClaw), which account it uses, and what actions it takes."
            },
            {
                "title": "Real-Time Activity Response",
                "description": "Allows product and security teams to respond dynamically to live agent activity."
            }
        ],
        "use_cases": [
            "Product and growth teams measuring how AI browser agents navigate and convert inside their web app.",
            "Security teams identifying which customer accounts are being operated by automated browser agents."
        ],
        "pros": [
            "Purpose-built for modern browser-driving AI agents rather than legacy scraper bots",
            "Free tier available with backing from a16z speedrun"
        ],
        "cons": [
            "Closed hosted SaaS platform with no public GitHub repository"
        ],
        "target_audience": "Product, security, and growth teams at software companies seeing AI browser agent traffic.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "What does Switchfrog detect?",
                "a": "It classifies human vs. AI agent sessions across your pages, identifies which agent (e.g. Claude in Chrome or OpenClaw) and account is active, and supports real-time responses."
            }
        ]
    },
    {
        "id": "agent-studio-star-tec",
        "name": "Agent Studio by STAR TEC",
        "tagline": "Offline $9.99 instruction builder for planning structured AI assistant templates and TXT exports",
        "summary": "Agent Studio by STAR TEC is a lightweight, offline downloadable utility for planning structured, reusable AI assistant instructions without coding. It includes six workflow templates, customizable instruction blocks with approval rules and test cases, and plain TXT export. The utility works strictly offline and does not embed an AI model or execute automated actions.",
        "url": "https://payhip.com/b/Ek2hb",
        "github_url": "",
        "source": "submission",
        "category": "productivity",
        "tags": ["Prompt Engineering", "Workflow Templates", "Offline", "AI Instructions", "TXT Export"],
        "pricing_model": "Paid",
        "starting_price": "9.99",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": True,
        "signal_score": 77,
        "verdict": "An honest, offline prompt-planning utility ($9.99 one-time) for organizing reusable AI instructions, approval rules, and test cases into TXT exports.",
        "deployment_format": "Offline Downloadable Utility (Payhip)",
        "extensibility": "6 Workflow Templates, Approval Rules, Test Cases & TXT Export",
        "install_command": "",
        "architecture_summary": "Agent Studio runs offline as a standalone instruction-planning builder. It intentionally does not embed an LLM or execute automated external actions.",
        "architecture_note": "One-time $9.99 download via Payhip; closed-source utility designed for planning prompts and workflows rather than running them.",
        "date_added": "2026-12-07",
        "featured": False,
        "key_features": [
            {
                "title": "Six Reusable Workflow Templates",
                "description": "Provides six structured templates to organize AI assistant instructions without writing code."
            },
            {
                "title": "Approval Rules & Test Cases",
                "description": "Lets builders define customizable approval guardrails and test cases alongside instructions."
            },
            {
                "title": "Offline Execution & TXT Export",
                "description": "Works completely offline and exports clean TXT instruction files ready to paste into any assistant."
            }
        ],
        "use_cases": [
            "Non-coders and operators standardizing repeatable AI assistant prompts and approval checklists offline."
        ],
        "pros": [
            "Works 100% offline with zero subscriptions ($9.99 one-time)",
            "Honest scope: clearly states it plans prompts/workflows without embedding an AI model"
        ],
        "cons": [
            "Does not execute AI models or automated actions directly; closed-source paid download"
        ],
        "target_audience": "Operators and prompt builders organizing reusable AI assistant instructions offline.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "Does Agent Studio include a built-in AI model?",
                "a": "No. It works offline to plan structured instructions, approval rules, and test cases for TXT export rather than running AI models directly."
            }
        ]
    }
]

NEW_REVIEWS = {
    "kunavo": {
        "article_title": "Kunavo Overview: Prepaid OpenAI-Compatible API Gateway With Key Groups and Spend Caps",
        "reading_time": "3 min read",
        "editorial_verdict_callout": "Kunavo keeps LLM API cost governance simple—pairing an OpenAI-compatible gateway with prepaid balances, key-group monthly caps, and CSV usage exports.",
        "chapters": [
            {
                "id": "prepaid-llm-budget-control",
                "number": "01",
                "title": "Prepaid Balance Control Without Surprise Invoices",
                "content": "Managing multiple API keys across dev, staging, and production apps often risks runaway token bills. Kunavo routes OpenAI-compatible requests through a single prepaid account balance while letting developers organize keys into groups with explicit monthly spending limits."
            },
            {
                "id": "usage-api-and-csv",
                "number": "02",
                "title": "Usage API Visibility and CSV Reconciliation",
                "content": "Developers can inspect current key consumption programmatically via the Usage API or export usage data as CSV for straightforward internal reporting."
            },
            {
                "id": "transparent-paid-scope",
                "number": "03",
                "title": "Transparent Prepaid Model",
                "content": "Kunavo operates strictly as a paid prepaid gateway with no free inference tier, documented cleanly across its API, usage, and key-group guides."
            },
            {
                "id": "operational-verdict-kunavo",
                "number": "04",
                "title": "Operational Verdict: Clean Prepaid Gateway",
                "content": "For teams wanting drop-in OpenAI-compatible routing with group-level monthly caps and CSV exports, Kunavo is a focused, easy-to-adopt gateway."
            }
        ],
        "tool_id": "kunavo",
        "model_used": "editorial-team",
        "generated_at": "2026-12-07T10:30:00.000000+00:00"
    },
    "notchnook-windows": {
        "article_title": "NotchNook Windows Overview: Monitoring Claude Code and Codex From a Desktop Pill",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "NotchNook Windows brings a Dynamic-Island-style pill to Windows 10/11—combining a file tray and media controls with live Claude Code and Codex session status.",
        "chapters": [
            {
                "id": "passive-agent-visibility",
                "number": "01",
                "title": "Passive Agent Visibility Without Context Switching",
                "content": "Developers running autonomous Claude Code or Codex sessions often alt-tab repeatedly just to check if an agent finished or hit a prompt. NotchNook Windows places a lightweight status pill at the top of the screen showing live connected session status."
            },
            {
                "id": "tray-notes-and-media",
                "number": "02",
                "title": "Desktop File Tray, Notes, Timers, and Media",
                "content": "Beyond coding-agent telemetry, the pill doubles as a drag-and-drop file staging tray alongside quick notes, timers, and media playback controls."
            },
            {
                "id": "one-time-windows-licensing",
                "number": "03",
                "title": "One-Time Dual-PC Licensing",
                "content": "Supporting Windows 10 22H2 and Windows 11 x64, NotchNook Windows includes a 48-hour trial followed by a one-time purchase covering up to two PCs."
            },
            {
                "id": "operational-verdict-notchnook",
                "number": "04",
                "title": "Operational Verdict: Polished Windows Companion",
                "content": "For Windows developers working daily with Claude Code or Codex, NotchNook Windows offers practical ambient visibility with subscription-free licensing."
            }
        ],
        "tool_id": "notchnook-windows",
        "model_used": "editorial-team",
        "generated_at": "2026-12-07T10:30:00.000000+00:00"
    },
    "switchfrog": {
        "article_title": "Switchfrog Overview: Detecting and Attributing AI Browser Agents in Real Time",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "Backed by a16z speedrun, Switchfrog gives product and security teams real-time visibility into which AI browser agents—like Claude in Chrome or OpenClaw—are driving customer sessions.",
        "chapters": [
            {
                "id": "browser-agent-visibility-gap",
                "number": "01",
                "title": "The Browser Agent Visibility Gap",
                "content": "As users increasingly delegate web tasks to browser-driving agents like Claude in Chrome or OpenClaw, traditional product analytics blur automated agent actions together with human clicks. Switchfrog separates human vs. agent sessions across web pages."
            },
            {
                "id": "account-and-agent-attribution",
                "number": "02",
                "title": "Agent, Account, and Action Attribution",
                "content": "Switchfrog identifies which specific agent drives each session, which customer account it uses, where it navigates, and what actions it performs—enabling teams to respond in real time."
            },
            {
                "id": "free-tier-and-backing",
                "number": "03",
                "title": "Free Tier & Product Focus",
                "content": "Backed by a16z speedrun and offered with a Free tier, Switchfrog targets product, security, and growth teams adapting to agentic web traffic."
            },
            {
                "id": "operational-verdict-switchfrog",
                "number": "04",
                "title": "Operational Verdict: Timely Agentic Analytics",
                "content": "For SaaS teams seeing growing AI browser-agent usage, Switchfrog provides essential session-level clarity."
            }
        ],
        "tool_id": "switchfrog",
        "model_used": "editorial-team",
        "generated_at": "2026-12-07T10:30:00.000000+00:00"
    },
    "agent-studio-star-tec": {
        "article_title": "Agent Studio by STAR TEC Overview: Offline AI Instruction Planning and TXT Export",
        "reading_time": "3 min read",
        "editorial_verdict_callout": "Agent Studio by STAR TEC is a $9.99 offline utility for organizing reusable AI instructions, approval rules, and test cases into clean TXT exports.",
        "chapters": [
            {
                "id": "offline-instruction-planning",
                "number": "01",
                "title": "Structured Instruction Planning Without Coding",
                "content": "Agent Studio gives non-coders and operators six ready-made workflow templates to draft, structure, and refine reusable AI assistant instructions."
            },
            {
                "id": "approval-rules-and-txt-export",
                "number": "02",
                "title": "Approval Rules, Test Cases, and TXT Export",
                "content": "Builders can attach explicit approval rules and test cases to each instruction set and export plain TXT files offline."
            },
            {
                "id": "honest-offline-scope",
                "number": "03",
                "title": "Explicit Offline Scope",
                "content": "It works completely offline for a one-time $9.99 fee and intentionally does not embed an AI model or execute automated actions."
            },
            {
                "id": "operational-verdict-agent-studio",
                "number": "04",
                "title": "Operational Verdict: Simple Offline Prompt Organizer",
                "content": "For users seeking a lightweight offline template builder for AI instructions, Agent Studio offers clear, honest utility."
            }
        ],
        "tool_id": "agent-studio-star-tec",
        "model_used": "editorial-team",
        "generated_at": "2026-12-07T10:30:00.000000+00:00"
    }
}

def run():
    with open(all_tools_file, "r", encoding="utf-8") as f:
        tools = json.load(f)

    # 1. Update mailbox-evidence-checker per Robert Hampton's request
    for t in tools:
        if t.get("id") == "mailbox-evidence-checker":
            t["url"] = "https://robbzzilla.github.io/mailbox-evidence-checker-demo/#order"
            t["primary_cta_label"] = "Request the $39 checker"
            t["demo_url"] = "https://robbzzilla.github.io/mailbox-evidence-checker-demo/"
            print("Updated mailbox-evidence-checker CTA & demo_url.")
            break

    # 2. Insert new tools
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
