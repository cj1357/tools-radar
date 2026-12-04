# -*- coding: utf-8 -*-
"""
Send cataloging confirmation emails to LobbyClip (jimmysenior360@gmail.com)
and Mailbox Evidence Checker (orderreliabilitysprint@gmail.com).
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

EMAILS = [
    {
        "from": FROM_EMAIL,
        "to": ["jimmysenior360@gmail.com"],
        "subject": "Re: Tool submission: LobbyClip — hotel-lobby AI videos",
        "html": """
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; line-height: 1.6; color: #1e293b; max-width: 640px; margin: 0 auto; padding: 24px; border: 1px solid #e2e8f0; border-radius: 8px;">
  <div style="border-bottom: 2px solid #0ea5e9; padding-bottom: 12px; margin-bottom: 20px;">
    <h2 style="margin: 0; color: #0f172a; font-size: 20px;">ToolsRadar Developer &amp; AI Radar</h2>
    <p style="margin: 4px 0 0; color: #64748b; font-size: 14px;">Editorial Review &amp; Standard Listing Confirmation</p>
  </div>

  <p>Hi there,</p>

  <p>Thank you for submitting <strong>LobbyClip</strong>! We have reviewed your product and pricing page, and LobbyClip is now live as a standard free directory listing under <strong>AI &amp; Machine Learning</strong>:</p>

  <p style="margin: 16px 0;">
    <a href="https://lordorange.top/tool/lobbyclip/" style="background-color: #0ea5e9; color: #ffffff; text-decoration: none; padding: 10px 20px; border-radius: 6px; font-weight: 600; display: inline-block;">View Live LobbyClip Profile &rarr;</a>
  </p>

  <ul style="padding-left: 20px; color: #334155;">
    <li><strong>Core Workflow:</strong> Covers two-photo hotel-lobby-style AI video creation (1–15 second MP4 downloads in 480p/720p across three aspect ratios).</li>
    <li><strong>Accurate Pricing &amp; Trial Disclosure:</strong> Notes one-time non-expiring credit packs starting at $4.99 (no subscription), plus the one-time 3-second 480p Google trial available daily 16:00–10:00 Beijing time (UTC+8).</li>
    <li><strong>Scope Clarity:</strong> Explicitly states that LobbyClip is a hosted web application without open-source code or a public API.</li>
    <li><strong>Signal Score:</strong> 80/100.</li>
  </ul>

  <p>Optional Markdown badge if useful:</p>
  <pre style="background: #f8fafc; border: 1px solid #cbd5e1; padding: 10px 12px; border-radius: 6px; font-size: 12px; overflow-x: auto; color: #0f172a;"><code>[![Featured on ToolsRadar](https://lordorange.top/badge/lobbyclip.svg)](https://lordorange.top/tool/lobbyclip/)</code></pre>

  <div style="border-top: 1px solid #e2e8f0; padding-top: 16px; margin-top: 32px; font-size: 13px; color: #64748b;">
    <p style="margin: 0;">Best regards,</p>
    <p style="margin: 4px 0 0; font-weight: 600; color: #334155;">ToolsRadar Editorial Team</p>
    <p style="margin: 2px 0 0;"><a href="https://lordorange.top" style="color: #0ea5e9; text-decoration: none;">lordorange.top</a> &bull; <a href="mailto:hello@lordorange.top" style="color: #0ea5e9; text-decoration: none;">hello@lordorange.top</a></p>
  </div>
</div>
""",
        "text": """ToolsRadar Developer & AI Radar
Standard Listing Confirmation

Hi there,

Thank you for submitting LobbyClip! LobbyClip is now live as a standard directory listing under AI & Machine Learning:
https://lordorange.top/tool/lobbyclip/

- Core Workflow: Two-photo hotel-lobby-style AI video creation (1-15s MP4s in 480p/720p across three aspect ratios).
- Pricing & Trial: One-time credit packs from $4.99 (no subscription, non-expiring credits) and the 3-second 480p Google trial available 16:00-10:00 UTC+8.
- Scope Clarity: Hosted web app without open-source code or public API.

Optional badge:
[![Featured on ToolsRadar](https://lordorange.top/badge/lobbyclip.svg)](https://lordorange.top/tool/lobbyclip/)

Best regards,
ToolsRadar Editorial Team
https://lordorange.top • hello@lordorange.top
"""
    },
    {
        "from": FROM_EMAIL,
        "to": ["orderreliabilitysprint@gmail.com"],
        "subject": "Re: Tool submission | Mailbox Evidence Checker",
        "html": """
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; line-height: 1.6; color: #1e293b; max-width: 640px; margin: 0 auto; padding: 24px; border: 1px solid #e2e8f0; border-radius: 8px;">
  <div style="border-bottom: 2px solid #0ea5e9; padding-bottom: 12px; margin-bottom: 20px;">
    <h2 style="margin: 0; color: #0f172a; font-size: 20px;">ToolsRadar Developer Radar</h2>
    <p style="margin: 4px 0 0; color: #64748b; font-size: 14px;">Editorial Review &amp; Tool Cataloging Confirmation</p>
  </div>

  <p>Hi Robert,</p>

  <p>Thank you for submitting <strong>Mailbox Evidence Checker</strong> to ToolsRadar! We have reviewed your demo repository, browser folder-count CSV converter, and written-order terms, and the tool is now officially cataloged under <strong>DevTools &amp; CLI</strong>:</p>

  <p style="margin: 16px 0;">
    <a href="https://lordorange.top/tool/mailbox-evidence-checker/" style="background-color: #0ea5e9; color: #ffffff; text-decoration: none; padding: 10px 20px; border-radius: 6px; font-weight: 600; display: inline-block;">View Live Mailbox Evidence Checker Profile &rarr;</a>
  </p>

  <ul style="padding-left: 20px; color: #334155;">
    <li><strong>Offline Python 3.11+ Audit:</strong> Highlights comparing before-and-after folder counts, skips, alias destinations, and matching ISO cutoffs from redacted JSON exports locally without touching live mail credentials.</li>
    <li><strong>Free Samples &amp; Licensing:</strong> Notes the free browser CSV-to-JSON converter and fictional sample ZIP alongside the $39 one-time internal organization license by written order (and separate MSP terms).</li>
    <li><strong>Signal Score:</strong> Rated <strong>83/100</strong> for strict cutoff discipline and offline privacy hygiene.</li>
  </ul>

  <p>Optional Markdown badge if helpful for your demo page or README:</p>
  <pre style="background: #f8fafc; border: 1px solid #cbd5e1; padding: 10px 12px; border-radius: 6px; font-size: 12px; overflow-x: auto; color: #0f172a;"><code>[![Featured on ToolsRadar](https://lordorange.top/badge/mailbox-evidence-checker.svg)](https://lordorange.top/tool/mailbox-evidence-checker/)</code></pre>

  <div style="border-top: 1px solid #e2e8f0; padding-top: 16px; margin-top: 32px; font-size: 13px; color: #64748b;">
    <p style="margin: 0;">Best regards,</p>
    <p style="margin: 4px 0 0; font-weight: 600; color: #334155;">ToolsRadar Editorial Team</p>
    <p style="margin: 2px 0 0;"><a href="https://lordorange.top" style="color: #0ea5e9; text-decoration: none;">lordorange.top</a> &bull; <a href="mailto:hello@lordorange.top" style="color: #0ea5e9; text-decoration: none;">hello@lordorange.top</a></p>
  </div>
</div>
""",
        "text": """ToolsRadar Developer Radar
Editorial Review & Tool Cataloging Confirmation

Hi Robert,

Thank you for submitting Mailbox Evidence Checker to ToolsRadar! Your tool is now cataloged under DevTools & CLI:
https://lordorange.top/tool/mailbox-evidence-checker/

- Offline Python 3.11+ Audit: Compares before-and-after folder counts, skips, alias destinations, and matching ISO cutoffs from redacted JSON exports locally.
- Samples & Licensing: Highlights the free browser CSV converter and fictional sample ZIP, plus the $39 one-time internal organization license by written order.
- Signal Score: 83/100.

Optional badge:
[![Featured on ToolsRadar](https://lordorange.top/badge/mailbox-evidence-checker.svg)](https://lordorange.top/tool/mailbox-evidence-checker/)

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
