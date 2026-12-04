# -*- coding: utf-8 -*-
"""
Catalog LobbyClip (lobbyclip) and Mailbox Evidence Checker (mailbox-evidence-checker)
into all_tools.json and editorial_reviews.json.
"""

import json
import os

BASE_DIR = r"d:\_projectsTYweb\tools-radar"
all_tools_file = os.path.join(BASE_DIR, "data", "all_tools.json")
editorial_file = os.path.join(BASE_DIR, "data", "editorial_reviews.json")

NEW_TOOLS = [
    {
        "id": "lobbyclip",
        "name": "LobbyClip",
        "tagline": "AI video generator turning two photos into 1-15 second hotel-lobby-style MP4 clips",
        "summary": "LobbyClip is a focused web-based AI video generator that transforms two uploaded photos into short 1–15 second hotel-lobby-style videos with generated audio for friends, couples, and pets. Users can export MP4 clips in 480p or 720p across three aspect ratios without recurring subscriptions, using one-time credit packs starting at $4.99 (where 480p consumes 1 credit and 720p consumes 2 credits, with non-expiring credits). Google sign-in includes one lifetime 3-second 480p trial during the daily 16:00–10:00 Beijing time (UTC+8) trial window.",
        "url": "https://www.lobbyclip.com/",
        "github_url": "",
        "source": "submission",
        "category": "ai-tools",
        "tags": ["AI Video", "Image to Video", "MP4", "Social Video", "Pay As You Go"],
        "pricing_model": "Paid",
        "starting_price": "4.99",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": False,
        "no_signup_required": False,
        "signal_score": 80,
        "verdict": "A straightforward, subscription-free AI video generator scoped tightly to playful two-photo hotel-lobby clips—backed by transparent one-time credit packs ($4.99+) and a lifetime 3-second trial.",
        "deployment_format": "Hosted Web Application",
        "extensibility": "Browser Upload & MP4 Video Export (480p / 720p, 3 Aspect Ratios)",
        "install_command": "",
        "architecture_summary": "LobbyClip runs as a hosted browser application (no public source repository or external API), handling photo ingestion, 1–15 second video synthesis with generated audio, and MP4 downloads across three aspect ratios.",
        "architecture_note": "Closed-source hosted web tool with no API or open-source repository. Paid one-time credit packs start at $4.99 (1 video at 480p; 720p costs 2 credits), and purchased credits never expire.",
        "date_added": "2026-12-04",
        "featured": False,
        "key_features": [
            {
                "title": "Two-Photo AI Video Generation",
                "description": "Transforms two uploaded photos (friends, couples, or pets) into 1–15 second hotel-lobby-style MP4 videos with generated audio."
            },
            {
                "title": "Flexible Resolution & Aspect Ratios",
                "description": "Supports 480p (1 credit) and 720p (2 credits) outputs across three aspect ratios with direct MP4 downloads."
            },
            {
                "title": "Non-Expiring One-Time Credit Packs",
                "description": "Pay-as-you-go pricing from $4.99 (1 video) up to Starter ($33.99 for 10 videos) and Studio packs—no recurring subscription."
            },
            {
                "title": "Lifetime 3-Second Google Trial",
                "description": "Google sign-in grants one lifetime 3-second 480p trial available between 16:00 and 10:00 the following day, Beijing time (UTC+8)."
            }
        ],
        "use_cases": [
            "Creators and social media users turning two photos of friends, couples, or pets into quick 9:16 or square vertical MP4 clips.",
            "Occasional users preferring a single $4.99 one-time credit purchase over recurring monthly AI video subscriptions."
        ],
        "pros": [
            "No recurring subscription required—one-time credit packs starting at $4.99 never expire",
            "Clear, honest scope and transparent trial window disclosure (16:00–10:00 UTC+8)",
            "Supports 480p/720p MP4 downloads across three aspect ratios with generated audio"
        ],
        "cons": [
            "Closed-source hosted app with no public GitHub repository or developer API",
            "Lifetime free trial is limited to one 3-second 480p clip during specific daily hours (UTC+8)"
        ],
        "target_audience": "Social media creators and everyday users looking for quick two-photo AI video clips without monthly subscriptions.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "How does LobbyClip pricing work?",
                "a": "LobbyClip uses one-time credit packs with no subscription, starting at $4.99 for 1 480p video (720p uses 2 credits). Purchased credits never expire."
            },
            {
                "q": "Is there a free trial?",
                "a": "Yes. Signing in with Google includes one lifetime 3-second 480p trial, available daily from 16:00 to 10:00 the following day, Beijing time (UTC+8)—it is not a daily recurring quota."
            },
            {
                "q": "Does LobbyClip offer an API or open-source repository?",
                "a": "No. Per the maker's disclosure, LobbyClip is a hosted web application with no open-source code, public repository, or API."
            }
        ]
    },
    {
        "id": "mailbox-evidence-checker",
        "name": "Mailbox Evidence Checker",
        "tagline": "Offline Python 3.11+ CLI reconciling redacted folder counts, skips, and alias destinations after mailbox migrations",
        "summary": "Mailbox Evidence Checker is an offline Python 3.11+ command-line tool built for IT teams and administrators to verify mailbox migration completeness—such as cutovers between Amazon WorkMail, Google Workspace, and Microsoft 365. Given redacted JSON evidence batches (which can be prepared locally in the browser using the free companion folder-count CSV converter), the checker compares before-and-after folder counts, validates matching microsecond-precision cutoff timestamps, flags skipped items and alias mismatches, and writes a repeatable local audit report.",
        "url": "https://robbzzilla.github.io/mailbox-evidence-checker-demo/",
        "github_url": "https://github.com/robbzzilla/mailbox-evidence-checker-demo",
        "source": "submission",
        "category": "developer-tools",
        "tags": ["Python", "CLI", "Email Migration", "Audit", "Offline", "IT Ops", "Developer Tools"],
        "pricing_model": "Paid",
        "starting_price": "39",
        "stars": 0,
        "primary_alternative": "",
        "is_self_hostable": True,
        "no_signup_required": False,
        "signal_score": 83,
        "verdict": "A rigorous, privacy-conscious offline Python CLI for IT migration audits—enforcing strict cutoff timestamp alignment and redacted JSON inputs rather than touching live mailbox credentials.",
        "deployment_format": "Offline Python 3.11+ CLI (ZIP by Written Order)",
        "extensibility": "Browser CSV-to-JSON Converter, Redacted JSON Batch & Local Audit Report",
        "install_command": "# Free browser CSV-to-JSON converter & fictional sample ZIP:\n# https://robbzzilla.github.io/mailbox-evidence-checker-demo/\n# Full Python 3.11+ offline checker ($39 one-time internal org license) via written order.",
        "architecture_summary": "Mailbox Evidence Checker separates data preparation from verification: admins convert redacted UTF-8 or Shift JIS CSV folder counts in a local browser tool (keeping data off remote servers) and run the offline Python 3.11+ CLI to cross-check source vs. target counts, cutoffs, skips, and alias mappings.",
        "architecture_note": "Delivered as a private ZIP with SHA-256 verification after a $39 one-time internal-use written order (MSP client migrations require separate MSP terms). A fictional sample ZIP and browser converter are publicly inspectable.",
        "date_added": "2026-12-04",
        "featured": False,
        "key_features": [
            {
                "title": "Before-and-After Folder Count Reconciliation",
                "description": "Compares mapped source and destination folder counts (accounting for approved exclusions) to spot missing or mismatched mailbox items."
            },
            {
                "title": "Strict Cutoff Timestamp & Skip Verification",
                "description": "Requires matching ISO timestamps across source and target snapshots and records skipped items or missing destination counts."
            },
            {
                "title": "Alias Destination Auditing",
                "description": "Flags alias mappings pointing to incorrect target mailboxes or unverified blank destinations."
            },
            {
                "title": "Redacted Offline Execution",
                "description": "Processes redacted JSON exports strictly offline on Python 3.11+ without connecting to live mail servers or uploading customer mailbox files."
            }
        ],
        "use_cases": [
            "IT administrators auditing Google Workspace, Microsoft 365, or Amazon WorkMail cutovers before signing off on a migration.",
            "Teams preparing repeatable post-migration reconciliation evidence alongside existing transfer tools.",
            "Privacy-sensitive organizations verifying redacted folder counts and alias mappings locally without cloud SaaS access."
        ],
        "pros": [
            "Runs 100% offline on Python 3.11+ using redacted JSON exports—zero live credential exposure",
            "Free browser CSV-to-JSON converter (supporting UTF-8 and Windows-31J/Shift JIS) and fictional sample ZIP available to inspect upfront",
            "One-time $39 internal-use license per organization with SHA-256 ZIP verification"
        ],
        "cons": [
            "Full checker requires a $39 written order by email (and MSP client work requires separate MSP licensing)",
            "Relies on administrator-supplied complete exports at matching cutoffs; does not verify message body integrity or live mail delivery"
        ],
        "target_audience": "IT administrators, systems engineers, and migration leads auditing enterprise mailbox cutovers.",
        "comparison_vs_alt": "",
        "faqs": [
            {
                "q": "How does Mailbox Evidence Checker work?",
                "a": "You prepare a redacted JSON batch (using the free local browser CSV converter if needed) containing source/target folder counts, skips, aliases, and matching ISO cutoffs, then run the offline Python 3.11+ CLI to produce a repeatable audit report."
            },
            {
                "q": "What does the $39 license cover?",
                "a": "The $39 one-time fee (by written order to orderreliabilitysprint@gmail.com) covers internal use by one organization. Separate MSP licensing terms apply for client migration work, and a $69 Sign-Off Kit is also offered."
            },
            {
                "q": "Can I inspect a sample before ordering?",
                "a": "Yes. A fictional sample ZIP, preview image, sample report, and the browser folder-count CSV converter are publicly available on the demo repo and GitHub Pages site."
            }
        ]
    }
]

NEW_REVIEWS = {
    "lobbyclip": {
        "article_title": "LobbyClip Overview: Two-Photo Hotel-Lobby AI Video Generation and Pay-As-You-Go Credit Economics",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "LobbyClip skips bloated subscription tiers in favor of simple one-time credit packs ($4.99+)—delivering quick 1–15 second two-photo MP4 clips for social sharing.",
        "chapters": [
            {
                "id": "focused-two-photo-video-workflow",
                "number": "01",
                "title": "A Narrow, Playful Workflow: Two Photos to 1–15 Second MP4s",
                "content": "Rather than competing as an all-purpose film studio suite, LobbyClip focuses on one playful social-video format: turning two uploaded photos of friends, couples, or pets into short 1–15 second hotel-lobby-style AI videos complete with generated audio. Users pick 480p or 720p output across three aspect ratios and download standard MP4 files directly from the browser."
            },
            {
                "id": "pay-once-credit-model",
                "number": "02",
                "title": "Subscription-Free Pricing: Non-Expiring One-Time Credit Packs",
                "content": "Many consumer AI video apps lock casual users into recurring monthly plans with expiring quotas. LobbyClip takes a pay-once approach starting at $4.99 for a single 480p video (with 720p consuming 2 credits), scaling to Starter ($33.99 for 10 videos) and larger packs whose credits never expire. Google sign-in also includes one lifetime 3-second 480p trial during the daily 16:00–10:00 UTC+8 window."
            },
            {
                "id": "explicit-technical-boundaries",
                "number": "03",
                "title": "Scope Boundaries: Closed Hosted App Without API or Open Source",
                "content": "In keeping with transparent directory documentation, LobbyClip is strictly a hosted web application with no open-source repository or developer API, and makes no claim of feature parity with broad professional suites like Runway. For casual creators who want one-off social clips without ongoing billing, that simplicity is an asset."
            },
            {
                "id": "operational-verdict-lobbyclip",
                "number": "04",
                "title": "Operational Verdict: Low-Commitment Option for One-Off AI Clips",
                "content": "If you need a quick, subscription-free way to generate two-photo hotel-lobby clips with predictable one-time pricing and a quick 3-second trial to verify output style first, LobbyClip provides a clean, focused experience."
            }
        ],
        "tool_id": "lobbyclip",
        "model_used": "editorial-team",
        "generated_at": "2026-12-04T14:20:00.000000+00:00"
    },
    "mailbox-evidence-checker": {
        "article_title": "Mailbox Evidence Checker Analysis: Redacted Migration Audits, Cutoff Precision, and Offline Python Verification",
        "reading_time": "4 min read",
        "editorial_verdict_callout": "Built for high-stakes mailbox cutovers, Mailbox Evidence Checker enforces strict ISO cutoff matching and redacted offline JSON verification on Python 3.11+ without ever touching live mail credentials.",
        "chapters": [
            {
                "id": "post-migration-evidence-gap",
                "number": "01",
                "title": "The Post-Migration Audit Gap: Counts, Skips, and Alias Drift",
                "content": "Moving an organization across Amazon WorkMail, Google Workspace, or Microsoft 365 rarely fails loudly—instead, silent issues creep in when a handful of skipped items go undocumented, a destination folder count lags behind, or an alias quietly routes to the wrong mailbox. Mailbox Evidence Checker gives IT teams a repeatable offline audit pass to review alongside their migration tool."
            },
            {
                "id": "cutoff-precision-and-redacted-json",
                "number": "02",
                "title": "Verification Mechanics: Redacted JSON Batches and Microsecond Cutoffs",
                "content": "To keep sensitive mailbox data completely off third-party servers, admins first convert redacted CSV counts (supporting both UTF-8 and Windows-31J/Shift JIS) inside a client-side browser converter, then run the offline Python 3.11+ CLI locally. Notably, the tool treats missing or mismatched source/target ISO cutoff timestamps as unverified—preventing stale exports from masquerading as clean cutover proof."
            },
            {
                "id": "written-order-licensing-and-samples",
                "number": "03",
                "title": "Commercial Packaging: $39 Internal License, Samples, and Scope Limits",
                "content": "Before ordering, engineers can inspect the free browser converter, preview image, sample report, and fictional sample ZIP on GitHub. The production Python 3.11+ release is licensed at $39 one-time for internal use by one organization via written email order (delivered as a SHA-256-verified ZIP), with separate MSP terms for client migrations. It explicitly scopes to count/skip/alias reconciliation rather than message-body integrity or live SMTP delivery."
            },
            {
                "id": "operational-verdict-mailbox-checker",
                "number": "04",
                "title": "Operational Verdict: Disciplined Audit Hygiene for IT Cutovers",
                "content": "For IT leads and sysadmins who want defensible, repeatable migration sign-off evidence without handing OAuth tokens or raw mailboxes to external SaaS dashboards, Mailbox Evidence Checker offers disciplined engineering hygiene at a modest flat price."
            }
        ],
        "tool_id": "mailbox-evidence-checker",
        "model_used": "editorial-team",
        "generated_at": "2026-12-04T14:20:00.000000+00:00"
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
