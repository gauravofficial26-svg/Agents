# Agents

## AI Dailies (`ai-dailies/`)

A daily AI news and GitHub-repo briefing for video editors.

- **Home:** the private artifact https://claude.ai/artifact/GhpMWQEkDL7WcvU4ZkCDDY. Each story has a headline, a "for your edit" subcopy and the full story with links.
- **Schedule:** a Claude Code scheduled task runs `ai-dailies/AGENT.md` every day at 08:00 IST.
- **WhatsApp:** `ai-dailies/send_whatsapp.py` sends the headlines through CallMeBot. It needs the `CALLMEBOT_PHONE` and `CALLMEBOT_APIKEY` environment variables set on the cloud environment.

To change topics, tone or the number of stories, edit `ai-dailies/AGENT.md`.
