# -*- coding: utf-8 -*-
"""
Send 6 cataloging confirmation emails + 1 polite 404 link-check email for UltraTransfer (2026-11-30).
"""

import json
import os
import urllib.request
import urllib.error

def load_resend_api_key():
    key = os.environ.get("RESEND_API_KEY")
    if key:
        return key
    env_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".env"))
    if os.path.exists(env_file):
        with open(env_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("RESEND_API_KEY="):
                    return line.split("=", 1)[1].strip()
    return None

API_KEY = load_resend_api_key()
API_URL = "https://api.resend.com/emails"
FROM_EMAIL = "ToolsRadar Editorial Team <hello@lordorange.top>"

def make_catalog_email(to_addr, subject, greeting_name, tool_name, slug, category_name, score, highlights_html, highlights_text):
    profile_url = f"https://lordorange.top/tool/{slug}/"
    badge_url = f"https://lordorange.top/badge/{slug}.svg"
    html = f"""
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; line-height: 1.6; color: #1e293b; max-width: 640px; margin: 0 auto; padding: 24px; border: 1px solid #e2e8f0; border-radius: 8px;">
  <div style="border-bottom: 2px solid #0ea5e9; padding-bottom: 12px; margin-bottom: 20px;">
    <h2 style="margin: 0; color: #0f172a; font-size: 20px;">ToolsRadar Developer Radar</h2>
    <p style="margin: 4px 0 0; color: #64748b; font-size: 14px;">Editorial Review &amp; Tool Cataloging Confirmation</p>
  </div>

  <p>Hi {greeting_name},</p>

  <p>Thank you for submitting <strong>{tool_name}</strong> to ToolsRadar! Our editorial team has reviewed your official site and documentation, and <strong>{tool_name}</strong> is now officially cataloged under <strong>{category_name}</strong>.</p>

  <h3 style="color: #0f172a; font-size: 16px; margin-top: 24px; margin-bottom: 8px;">1. Live Tool Profile &amp; Technical Dossier</h3>
  <p>Your dedicated profile and 4-chapter technical overview are live across our directory:</p>
  <p style="margin: 16px 0;">
    <a href="{profile_url}" style="background-color: #0ea5e9; color: #ffffff; text-decoration: none; padding: 10px 20px; border-radius: 6px; font-weight: 600; display: inline-block;">View Live {tool_name} Profile &rarr;</a>
  </p>

  <p>Our listing covers:</p>
  <ul style="padding-left: 20px; color: #334155;">
    {highlights_html}
    <li><strong>Initial Signal Score:</strong> Rated <strong>{score}/100</strong>.</li>
  </ul>

  <h3 style="color: #0f172a; font-size: 16px; margin-top: 28px; margin-bottom: 8px;">2. Optional "Featured on ToolsRadar" Badge</h3>
  <p>If helpful, you are welcome to embed our dynamic SVG verification badge in your README or docs (entirely optional):</p>

  <p style="margin-bottom: 6px; font-size: 13px; font-weight: 600; color: #475569;">Markdown Snippet:</p>
  <pre style="background: #f8fafc; border: 1px solid #cbd5e1; padding: 10px 12px; border-radius: 6px; font-size: 12px; overflow-x: auto; color: #0f172a;"><code>[![Featured on ToolsRadar]({badge_url})]({profile_url})</code></pre>

  <p style="margin-top: 14px; margin-bottom: 6px; font-size: 13px; font-weight: 600; color: #475569;">HTML Snippet:</p>
  <pre style="background: #f8fafc; border: 1px solid #cbd5e1; padding: 10px 12px; border-radius: 6px; font-size: 12px; overflow-x: auto; color: #0f172a;"><code>&lt;a href="{profile_url}" target="_blank" rel="noopener"&gt;&lt;img src="{badge_url}" alt="Featured on ToolsRadar" /&gt;&lt;/a&gt;</code></pre>

  <p style="margin-top: 20px;">Feel free to reply directly to this thread anytime if any product details, pricing, or documentation links change.</p>

  <div style="border-top: 1px solid #e2e8f0; padding-top: 16px; margin-top: 32px; font-size: 13px; color: #64748b;">
    <p style="margin: 0;">Best regards,</p>
    <p style="margin: 4px 0 0; font-weight: 600; color: #334155;">ToolsRadar Editorial Team</p>
    <p style="margin: 2px 0 0;"><a href="https://lordorange.top" style="color: #0ea5e9; text-decoration: none;">lordorange.top</a> &bull; <a href="mailto:hello@lordorange.top" style="color: #0ea5e9; text-decoration: none;">hello@lordorange.top</a></p>
  </div>
</div>
"""
    text = f"""ToolsRadar Developer Radar
Editorial Review & Tool Cataloging Confirmation

Hi {greeting_name},

Thank you for submitting {tool_name} to ToolsRadar! Our editorial team has reviewed your official site and documentation, and {tool_name} is now officially cataloged under {category_name}.

1. Live Tool Profile & Technical Dossier
{profile_url}

Our listing covers:
{highlights_text}
- Initial Signal Score: Rated {score}/100.

2. Optional "Featured on ToolsRadar" Badge

Markdown Snippet:
[![Featured on ToolsRadar]({badge_url})]({profile_url})

HTML Snippet:
<a href="{profile_url}" target="_blank" rel="noopener"><img src="{badge_url}" alt="Featured on ToolsRadar" /></a>

Feel free to reply directly to this thread anytime if any product details, pricing, or documentation links change.

Best regards,
ToolsRadar Editorial Team
https://lordorange.top • hello@lordorange.top
"""
    return {
        "from": FROM_EMAIL,
        "to": [to_addr],
        "subject": subject,
        "html": html,
        "text": text
    }

EMAILS = [
    make_catalog_email(
        to_addr="ben@getpoptin.com",
        subject="Re: ToolsRadar submission: Poptin MCP",
        greeting_name="Ben",
        tool_name="Poptin MCP",
        slug="poptin-mcp",
        category_name="APIs & Web Scraping",
        score=85,
        highlights_html="""<li><strong>Remote Streamable HTTP &amp; OAuth:</strong> Covers secure OAuth client setup via <code>developers.poptin.com/docs/mcp</code> across Claude, ChatGPT, Cursor, VS Code, Windsurf, and Codex.</li>
        <li><strong>Marketing Capabilities:</strong> Highlights email campaign drafting for review, popup/form conversion insights, audience segmentation, and coupon creation.</li>
        <li><strong>Transparent Tiering:</strong> Notes MCP availability on Poptin's Free and Growth plans, with actions dependent on account and client permissions.</li>""",
        highlights_text="""- Remote Streamable HTTP & OAuth: Covers secure OAuth client setup via developers.poptin.com/docs/mcp across Claude, ChatGPT, Cursor, VS Code, Windsurf, and Codex.
- Marketing Capabilities: Highlights email campaign drafting for review, popup/form conversion insights, audience segmentation, and coupon creation.
- Transparent Tiering: Notes MCP availability on Poptin's Free and Growth plans, with actions dependent on account and client permissions."""
    ),
    make_catalog_email(
        to_addr="huymgofficial@gmail.com",
        subject="Re: ToolsRadar submission: CSV Change Report",
        greeting_name="Minh Huy",
        tool_name="CSV Change Report",
        slug="csv-change-report",
        category_name="DevTools & CLI",
        score=81,
        highlights_html="""<li><strong>Key-Matched Offline Python 3:</strong> Highlights zero-dependency local execution on comma-separated UTF-8 CSVs, key-matched alignment (SKU/ID) ignoring row reordering, and leading-zero preservation.</li>
        <li><strong>Integrity Checks &amp; Output:</strong> Covers blank/duplicate key detection and CSV/HTML change reports (v1.1) leaving source files intact.</li>
        <li><strong>Pricing &amp; Demo:</strong> Accurately lists the US$12 one-time Gumroad download alongside the free browser demo and worked inventory example.</li>""",
        highlights_text="""- Key-Matched Offline Python 3: Highlights zero-dependency local execution on comma-separated UTF-8 CSVs, key-matched alignment (SKU/ID) ignoring row reordering, and leading-zero preservation.
- Integrity Checks & Output: Covers blank/duplicate key detection and CSV/HTML change reports (v1.1) leaving source files intact.
- Pricing & Demo: Accurately lists the US$12 one-time Gumroad download alongside the free browser demo and worked inventory example."""
    ),
    make_catalog_email(
        to_addr="yandong9713@gmail.com",
        subject="Re: ToolsRadar submission: TrustIP IP Blacklist Checker",
        greeting_name="TrustIP Team",
        tool_name="TrustIP IP Blacklist Checker",
        slug="trustip-ip-blacklist-checker",
        category_name="DevOps & Cloud",
        score=80,
        highlights_html="""<li><strong>Per-DNSBL Transparency:</strong> Highlights individual blocklist responses—separating <code>listed</code>, <code>not listed</code>, and <code>query failed</code> for sending IPv4 addresses.</li>
        <li><strong>Self-Hosted Mail Context:</strong> Covers SMTP bounce troubleshooting alongside companion IP Lookup, Proxy Checker, PTR, and delisting guides.</li>
        <li><strong>Scope Clarity:</strong> Notes free, zero-signup browser access (JavaScript required for live lookups) and IPv4 mail blocklist scope.</li>""",
        highlights_text="""- Per-DNSBL Transparency: Highlights individual blocklist responses—separating listed, not listed, and query failed for sending IPv4 addresses.
- Self-Hosted Mail Context: Covers SMTP bounce troubleshooting alongside companion IP Lookup, Proxy Checker, PTR, and delisting guides.
- Scope Clarity: Notes free, zero-signup browser access (JavaScript required for live lookups) and IPv4 mail blocklist scope."""
    ),
    make_catalog_email(
        to_addr="abdullahalkan3@gmail.com",
        subject="Re: Free directory submission — DataSimula, a local test-fixture generator",
        greeting_name="Abdullah",
        tool_name="DataSimula",
        slug="datasimula",
        category_name="Testing & Benchmarks",
        score=82,
        highlights_html="""<li><strong>Schema-Driven &amp; Negative Fixtures:</strong> Covers valid API payloads and deliberately invalid examples paired with expected failure paths.</li>
        <li><strong>Pairwise &amp; Multi-Table Exports:</strong> Highlights Boolean/enum pairwise coverage, linked tables, and CSV, JSON, JSONL, and SQLite SQL exports.</li>
        <li><strong>Pricing Clarity:</strong> Accurately notes that the hosted browser generator is currently free for a limited time.</li>""",
        highlights_text="""- Schema-Driven & Negative Fixtures: Covers valid API payloads and deliberately invalid examples paired with expected failure paths.
- Pairwise & Multi-Table Exports: Highlights Boolean/enum pairwise coverage, linked tables, and CSV, JSON, JSONL, and SQLite SQL exports.
- Pricing Clarity: Accurately notes that the hosted browser generator is currently free for a limited time."""
    ),
    make_catalog_email(
        to_addr="gaurav@agentbarn.dev",
        subject="Re: Tool submission: Agent Barn",
        greeting_name="Gaurav",
        tool_name="Agent Barn",
        slug="agent-barn",
        category_name="AI Agents & Autonomous",
        score=89,
        highlights_html="""<li><strong>Self-Hosted Kubernetes Control Plane:</strong> Highlights Apache-2.0 Helm deployment, one isolated pod per agent, PostgreSQL encrypted credentials, and per-agent LiteLLM virtual keys.</li>
        <li><strong>Chat &amp; Enterprise Tool Integration:</strong> Covers Slack, Microsoft Teams, Telegram, Discord, and email access across Jira, GitHub, Confluence, Bitbucket, and Gmail.</li>
        <li><strong>Governance &amp; Attribution:</strong> Notes full conversation/tool-call logs, role isolation, and per-agent token spend visibility.</li>""",
        highlights_text="""- Self-Hosted Kubernetes Control Plane: Highlights Apache-2.0 Helm deployment, one isolated pod per agent, PostgreSQL encrypted credentials, and per-agent LiteLLM virtual keys.
- Chat & Enterprise Tool Integration: Covers Slack, Microsoft Teams, Telegram, Discord, and email access across Jira, GitHub, Confluence, Bitbucket, and Gmail.
- Governance & Attribution: Notes full conversation/tool-call logs, role isolation, and per-agent token spend visibility."""
    ),
    make_catalog_email(
        to_addr="pratyushnirwan123@gmail.com",
        subject="Re: Tool submission — Patchwork (open-source engineering ticketing)",
        greeting_name="Pratyush",
        tool_name="Patchwork",
        slug="patchwork",
        category_name="Open Source Alternatives",
        score=84,
        highlights_html="""<li><strong>Zero-Docker Native Deployment:</strong> Highlights native Windows and Linux self-hosting on Node.js (&gt;=20), PostgreSQL (LISTEN/NOTIFY &amp; GIN search), and MinIO.</li>
        <li><strong>Keyboard-First Workflows:</strong> Covers <code>Ctrl+K</code> labeled command bar, slash commands, Kanban WIP gauges, and HMAC-SHA256 webhooks.</li>
        <li><strong>Licensing &amp; Stage:</strong> Accurately notes AGPL-3.0 open-source licensing with zero seat limits and current <code>v0.8.1-beta</code> status.</li>""",
        highlights_text="""- Zero-Docker Native Deployment: Highlights native Windows and Linux self-hosting on Node.js (>=20), PostgreSQL (LISTEN/NOTIFY & GIN search), and MinIO.
- Keyboard-First Workflows: Covers Ctrl+K labeled command bar, slash commands, Kanban WIP gauges, and HMAC-SHA256 webhooks.
- Licensing & Stage: Accurately notes AGPL-3.0 open-source licensing with zero seat limits and current v0.8.1-beta status."""
    ),
    {
        "from": FROM_EMAIL,
        "to": ["maher_1115@hotmail.com"],
        "subject": "Re: Free editorial submission — UltraTransfer (open-source MCP developer utility)",
        "html": """
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; line-height: 1.6; color: #1e293b; max-width: 640px; margin: 0 auto; padding: 24px; border: 1px solid #e2e8f0; border-radius: 8px;">
  <div style="border-bottom: 2px solid #f59e0b; padding-bottom: 12px; margin-bottom: 20px;">
    <h2 style="margin: 0; color: #0f172a; font-size: 20px;">ToolsRadar Editorial Team</h2>
    <p style="margin: 4px 0 0; color: #64748b; font-size: 14px;">Submission Link Verification Needed</p>
  </div>

  <p>Hi Maher,</p>

  <p>Thank you for submitting <strong>UltraTransfer</strong> to ToolsRadar.</p>

  <p>During our verification check today, both your GitHub repository (<code>https://github.com/mmxb8/UltraTransfer</code>) and project website (<code>https://mmxb8.github.io/UltraTransfer/</code>) returned <strong>404 Not Found</strong> (though the PyPI package <code>ultratransfer-mcp</code> is still visible). Because we require working source/homepage URLs before publishing a directory listing, we have paused cataloging UltraTransfer for now.</p>

  <p>If you have moved the repository or updated the homepage URL, please reply to this email with the live links and we will be happy to complete the review.</p>

  <div style="border-top: 1px solid #e2e8f0; padding-top: 16px; margin-top: 32px; font-size: 13px; color: #64748b;">
    <p style="margin: 0;">Best regards,</p>
    <p style="margin: 4px 0 0; font-weight: 600; color: #334155;">ToolsRadar Editorial Team</p>
    <p style="margin: 2px 0 0;"><a href="https://lordorange.top" style="color: #0ea5e9; text-decoration: none;">lordorange.top</a> &bull; <a href="mailto:hello@lordorange.top" style="color: #0ea5e9; text-decoration: none;">hello@lordorange.top</a></p>
  </div>
</div>
""",
        "text": """ToolsRadar Editorial Team
Submission Link Verification Needed

Hi Maher,

Thank you for submitting UltraTransfer to ToolsRadar.

During our verification check today, both your GitHub repository (https://github.com/mmxb8/UltraTransfer) and project website (https://mmxb8.github.io/UltraTransfer/) returned 404 Not Found (though the PyPI package ultratransfer-mcp is still visible). Because we require working source/homepage URLs before publishing a directory listing, we have paused cataloging UltraTransfer for now.

If you have moved the repository or updated the homepage URL, please reply to this email with the live links and we will be happy to complete the review.

Best regards,
ToolsRadar Editorial Team
https://lordorange.top • hello@lordorange.top
"""
    }
]

def send_all():
    if not API_KEY:
        print("ERROR: RESEND_API_KEY is not configured.")
        return False
    ok = True
    for payload in EMAILS:
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(API_URL, data=data, headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "User-Agent": "ToolsRadar-Mail-Dispatcher/1.0"
        })
        try:
            with urllib.request.urlopen(req) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                print(f"SUCCESS to {payload['to'][0]}: ID = {res.get('id')}")
        except urllib.error.HTTPError as e:
            print(f"HTTP ERROR to {payload['to'][0]} ({e.code}): {e.read().decode('utf-8')}")
            ok = False
        except Exception as e:
            print(f"FAILED to {payload['to'][0]}: {e}")
            ok = False
    return ok

if __name__ == "__main__":
    send_all()
