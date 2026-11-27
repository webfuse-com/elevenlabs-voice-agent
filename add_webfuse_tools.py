# Adds the eight Webfuse browser tools to your ElevenLabs agent.
# Usage: ELEVENLABS_API_KEY=sk_... python3 add_webfuse_tools.py agent_...
# Safe to run twice: tools that already exist are reused, not duplicated.
import json, os, sys, urllib.request, urllib.error

KEY = os.environ.get("ELEVENLABS_API_KEY")
if not KEY or len(sys.argv) != 2:
    sys.exit("Usage: ELEVENLABS_API_KEY=sk_... python3 add_webfuse_tools.py agent_...")
AGENT = sys.argv[1]
BASE = "https://api.elevenlabs.io/v1/convai"

TOOLS = json.loads(r"""[
    {
        "type": "client",
        "name": "take_dom_snapshot",
        "description": "Take a snapshot of the currently browsed web page. That means, serlialize its DOM to HTML in order to analyze the inherent UI.",
        "expects_response": false,
        "response_timeout_secs": 1,
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "type": "client",
        "name": "click",
        "description": "Click an element in the web page.",
        "expects_response": true,
        "response_timeout_secs": 1,
        "parameters": {
            "type": "object",
            "properties": {
                "target": {
                    "type": "string",
                    "description": "The unique CSS selector of the element to click."
                }
            },
            "required": [
                "target"
            ]
        }
    },
    {
        "type": "client",
        "name": "type",
        "description": "Type to an element in the web page.",
        "expects_response": true,
        "response_timeout_secs": 7,
        "parameters": {
            "type": "object",
            "properties": {
                "target": {
                    "type": "string",
                    "description": "The unique CSS selector of the element to type to."
                },
                "text": {
                    "type": "string",
                    "description": "Text to type."
                }
            },
            "required": [
                "target",
                "text"
            ]
        }
    },
    {
        "type": "client",
        "name": "navigate",
        "description": "Navigate to a different website by URL.",
        "expects_response": true,
        "response_timeout_secs": 15,
        "parameters": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "URL to navigate to."
                }
            },
            "required": [
                "url"
            ]
        }
    },
    {
        "type": "client",
        "name": "scroll",
        "description": "Scroll in the page or a certain element. The element will be scrolled to by using                         element.scrollIntoView({ behavior: 'smooth', block: 'center' });",
        "expects_response": true,
        "response_timeout_secs": 7,
        "parameters": {
            "type": "object",
            "properties": {
                "target": {
                    "type": "string",
                    "description": "Requires a CSS selector of the element you'd like to scroll to."
                },
                "amount": {
                    "type": "integer",
                    "description": "Requires an amount of pixels to vertically scroll (negative scrolls up)."
                }
            },
            "required": [
                "target",
                "amount"
            ]
        }
    },
    {
        "type": "client",
        "name": "mouse_move",
        "description": "Move the mouse pointer to a certain pixel coordinate.",
        "expects_response": false,
        "response_timeout_secs": 1,
        "parameters": {
            "type": "object",
            "properties": {
                "target": {
                    "type": "string",
                    "description": "CSS selector of element to center mouse pointer over."
                }
            },
            "required": [
                "target"
            ]
        }
    },
    {
        "type": "client",
        "name": "text_select",
        "description": "Select a specific part of text in the page to emphasise it.",
        "expects_response": true,
        "response_timeout_secs": 1,
        "parameters": {
            "type": "object",
            "properties": {
                "target": {
                    "type": "string",
                    "description": "The CSS selector of the element to highlight."
                },
                "text": {
                    "type": "string",
                    "description": "The text in the selected element to highlight."
                }
            },
            "required": [
                "target",
                "text"
            ]
        }
    },
    {
        "type": "client",
        "name": "get_current_location",
        "description": "Get the URL of the currently browsed web page.",
        "expects_response": true,
        "response_timeout_secs": 7,
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]""")

def api(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        sys.exit(f"{method} {path} failed ({e.code}): {e.read().decode()[:300]}")

existing = {t["tool_config"]["name"]: t["id"] for t in api("GET", "/tools").get("tools", [])}
ids = []
for cfg in TOOLS:
    if cfg["name"] in existing:
        print(f"  {cfg['name']:<22} already exists, reusing it")
        ids.append(existing[cfg["name"]])
    else:
        ids.append(api("POST", "/tools", {"tool_config": cfg})["id"])
        print(f"  {cfg['name']:<22} created")

# Keep any tools the agent already has, then add ours
agent = api("GET", f"/agents/{AGENT}")
current = agent["conversation_config"]["agent"]["prompt"].get("tool_ids") or []
merged = current + [i for i in ids if i not in current]
api("PATCH", f"/agents/{AGENT}", {"conversation_config": {"agent": {"prompt": {"tool_ids": merged}}}})
print(f"Done. {len(ids)} Webfuse tools are attached to {AGENT}. Start a new conversation to use them.")
