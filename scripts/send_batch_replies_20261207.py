# -*- coding: utf-8 -*-
"""
Send 4 email replies (Mailbox Evidence Checker update + NotchNook Windows + Switchfrog + Agent Studio).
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
        "to": ["orderreliabilitysprint@gmail.com"],
        "subject": "Re: Tool submission | Mailbox Evidence Checker",
        "html": """<p>Hi Robert,</p>
<p>Done! We updated the <a href="https://lordorange.top/tool/mailbox-evidence-checker/">Mailbox Evidence Checker</a> profile:</p>
<ul>
  <li>The primary button now links directly to <code>https://robbzzilla.github.io/mailbox-evidence-checker-demo/#order</code> and reads <strong>"Request the $39 checker"</strong>.</li>
  <li>We also added a secondary <strong>"Try Free Demo"</strong> button linking straight to the free browser CSV converter (<code>https://robbzzilla.github.io/mailbox-evidence-checker-demo/</code>).</li>
</ul>
<p>Best regards,<br/>ToolsRadar Editorial Team</p>""",
        "text": """Hi Robert,

Done! We updated the Mailbox Evidence Checker profile (https://lordorange.top/tool/mailbox-evidence-checker/):
- The primary button now links directly to https://robbzzilla.github.io/mailbox-evidence-checker-demo/#order and reads "Request the $39 checker".
- We also added a secondary "Try Free Demo" button linking straight to https://robbzzilla.github.io/mailbox-evidence-checker-demo/.

Best regards,
ToolsRadar Editorial Team"""
    },
    {
        "from": FROM_EMAIL,
        "to": ["jorge@getnotchnook.com"],
        "subject": "Re: ToolsRadar submission — NotchNook Windows",
        "html": """<p>Hi Jorge,</p>
<p>Thank you for submitting <strong>NotchNook Windows</strong>! It is now cataloged under <strong>Productivity &amp; Workflow</strong>:</p>
<p><a href="https://lordorange.top/tool/notchnook-windows/">View Live NotchNook Windows Profile &rarr;</a></p>
<ul>
  <li>Highlights live Claude Code &amp; Codex session status, top-edge file drop tray, notes, timers, and media controls on Windows 10 22H2 / Windows 11 x64.</li>
  <li>Accurately reflects the 48-hour trial and one-time purchase covering up to two PCs.</li>
</ul>
<p>Optional badge: <code>[![Featured on ToolsRadar](https://lordorange.top/badge/notchnook-windows.svg)](https://lordorange.top/tool/notchnook-windows/)</code></p>
<p>Best regards,<br/>ToolsRadar Editorial Team</p>""",
        "text": """Hi Jorge,

Thank you for submitting NotchNook Windows! It is now cataloged under Productivity & Workflow:
https://lordorange.top/tool/notchnook-windows/

Optional badge:
[![Featured on ToolsRadar](https://lordorange.top/badge/notchnook-windows.svg)](https://lordorange.top/tool/notchnook-windows/)

Best regards,
ToolsRadar Editorial Team"""
    },
    {
        "from": FROM_EMAIL,
        "to": ["johnstein378@gmail.com"],
        "subject": "Re: Tool submission: Switchfrog",
        "html": """<p>Hi Darren,</p>
<p>Thank you for submitting <strong>Switchfrog</strong>! It is now cataloged under <strong>AI Agents &amp; Autonomous</strong>:</p>
<p><a href="https://lordorange.top/tool/switchfrog/">View Live Switchfrog Profile &rarr;</a></p>
<ul>
  <li>Covers human vs. AI browser agent classification (e.g., Claude in Chrome, OpenClaw), account/session attribution, real-time response, and Free tier availability.</li>
</ul>
<p>Optional badge: <code>[![Featured on ToolsRadar](https://lordorange.top/badge/switchfrog.svg)](https://lordorange.top/tool/switchfrog/)</code></p>
<p>Best regards,<br/>ToolsRadar Editorial Team</p>""",
        "text": """Hi Darren,

Thank you for submitting Switchfrog! It is now cataloged under AI Agents & Autonomous:
https://lordorange.top/tool/switchfrog/

Optional badge:
[![Featured on ToolsRadar](https://lordorange.top/badge/switchfrog.svg)](https://lordorange.top/tool/switchfrog/)

Best regards,
ToolsRadar Editorial Team"""
    },
    {
        "from": FROM_EMAIL,
        "to": ["gabrieldropship2001@gmail.com"],
        "subject": "Re: ToolsRadar submission – Agent Studio",
        "html": """<p>Hi Gabriel,</p>
<p>Thank you for submitting <strong>Agent Studio by STAR TEC</strong>! It is now cataloged as a standard listing under <strong>Productivity &amp; Workflow</strong>:</p>
<p><a href="https://lordorange.top/tool/agent-studio-star-tec/">View Live Agent Studio Profile &rarr;</a></p>
<ul>
  <li>Accurately reflects the $9.99 one-time offline utility, six workflow templates, approval rules, test cases, and TXT export—explicitly noting it does not embed an AI model or execute automated actions.</li>
</ul>
<p>Best regards,<br/>ToolsRadar Editorial Team</p>""",
        "text": """Hi Gabriel,

Thank you for submitting Agent Studio by STAR TEC! It is now cataloged under Productivity & Workflow:
https://lordorange.top/tool/agent-studio-star-tec/

Best regards,
ToolsRadar Editorial Team"""
    }
]

def send_all():
    if not API_KEY:
        print("ERROR: RESEND_API_KEY is not configured.")
        return False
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
        except Exception as e:
            print(f"FAILED to {payload['to'][0]}: {e}")

if __name__ == "__main__":
    send_all()
