# ElevenLabs voice agent with Webfuse

Give your ElevenLabs agent access to the full web. The customer opens a
Webfuse link, a voice widget appears in the corner, and your ElevenLabs agent
reads, clicks, types and navigates on the live page while the customer
watches and hears every step. No code to host: it all runs in the customer's
own browser.

**Step-by-step guide:** https://www.webfuse.com/guides/webfuse-for-elevenlabs

| Path | What it is |
| --- | --- |
| `prompt.txt` | A system prompt that keeps the agent acting on the live page. |
| `tools/` | The eight browser tools, in the format the ElevenLabs dashboard expects. |
| `add_webfuse_tools.py` | Adds the same eight tools to your agent through the ElevenLabs API. Python 3, no extra packages. |
| `extension/` | The Webfuse extension that shows the voice widget in every session of your Space and runs the tool calls on the page. |

## Quick start

You need a Webfuse Studio account and an ElevenLabs account with Agents.

1. **Create an Automation Space** in [Webfuse Studio](https://webfuse.com/studio):
   open Spaces and start from the Automation card.
2. **Create your ElevenLabs agent** and paste `prompt.txt` as its system prompt.
   Note the agent ID (`agent_...`).
3. **Add the browser tools.** Either paste each file in `tools/` as a client
   tool in the agent editor, or run the script once:

   ```bash
   ELEVENLABS_API_KEY=sk_... python3 add_webfuse_tools.py agent_...
   ```

   Running it again does not create duplicates.
4. **Install the extension.** Zip the contents of `extension/`, install it on
   your Space under Extensions, and set its `AGENT_KEY` setting to your agent ID.
5. **Start a session** in your Space and browse to any website. The widget
   appears in the corner, muted: click the microphone and ask
   *"What's on this page?"*

## Paste the exact JSON

The ElevenLabs dashboard expects tools in its own export format (`type`,
`name`, a `parameters` list, `response_timeout_secs`), not the JSON Schema
format from the API docs. If you write a tool by hand and the dashboard
rejects it, or the widget never receives it, this is almost always why.

## Phone agents

For an agent on a call, connect ElevenLabs to the Webfuse Session MCP server
(`https://session-mcp.webfuse.com/mcp`, Bearer token: your Space's Automation
key) instead of using the widget. The customer still opens a session link you
send them, and the agent drives that session. The guide covers the setup and
how to pass the session ID safely.

## Make it yours

The widget is an example, based on
[webfuse-com/extension-elevenlabs-sdk](https://github.com/webfuse-com/extension-elevenlabs-sdk).
Restyle it, or add custom tools for the journeys your customer cares about;
see the [Webfuse extension docs](https://dev.webfuse.com/extensions/).
