# AI Dailies: daily run instructions

The scheduled task runs these steps every day at 08:00 IST. Edit this file
to change what the agent looks for. The next run picks up your changes.

- **Artifact (the agent's home):** https://claude.ai/artifact/GhpMWQEkDL7WcvU4ZkCDDY
- **Reader:** a video editor who wants to keep up with AI and use it in their work.
- **Language:** English. Plain, practical, no hype.

## 1. Find out what's already covered

Use `ArtifactData` `list` on the artifact's `stories` collection (newest dates)
so you don't repeat a story or repo from the last 7 days. Today's date (IST)
is the edition date: `YYYY-MM-DD`.

## 2. Research (last 24 to 72 hours)

Run several `WebSearch` calls in one turn (mode "extended" for news). Cover:

| Track key   | Topic |
|-------------|-------|
| `video`     | AI video generation: Veo, Sora, Kling, Runway, MiniMax, LTX, Wan, open models |
| `tools`     | AI in Premiere Pro, After Effects, DaVinci Resolve, CapCut, Final Cut, Descript, Avid |
| `audio`     | Voice cloning, dubbing, music generation, noise cleanup, transcription, music licensing |
| `vfx`       | Upscaling, rotoscoping, frame interpolation, colour, relighting, background removal |
| `film`      | AI in film, TV, studios, festivals, unions, box office |
| `marketing` | AI in ads, social video, brand content, creator economy, platform rules |
| `uiux`      | AI in Figma, design tools, motion design, UI/UX workflows |
| `github`    | New open-source repos for editors (see step 3) |
| `headsup`   | Only when needed: scams, licence or legal changes, security warnings |

Also include major general AI news (new frontier models, big launches) when
it matters to creative work.

Prefer primary sources (official blogs, release notes, papers) and reputable
outlets. Drop anything you can't date to the last few days, or that only one
low-quality blog reports. Never invent facts, numbers or dates.

## 3. GitHub repos

Use `gh api -X GET "search/repositories?q=<terms>+created:>YYYY-MM-DD&sort=stars&order=desc&per_page=10"`
with a cutoff about 14 days back. Search terms: video editing, video generation,
comfyui video, text-to-speech, voice cloning, dubbing, subtitles whisper,
upscaling video, davinci resolve, premiere, after effects, ffmpeg ai, motion graphics.
Read a candidate's README with
`curl -sL https://raw.githubusercontent.com/<owner>/<repo>/HEAD/README.md | head -c 3000`.

**Reject** repos that repackage paid software ("X for Windows 10/11",
"portable x64 prebuilt", "setup", "crack", "free download") or that contain no
real source code. These are malware lures. Pick 2 to 4 genuinely useful repos.

## 4. Write the edition (8 to 12 stories)

Each story is one document in the `stories` collection, with doc id
`YYYY-MM-DD-NN` (NN = 01, 02…, in priority order, most useful to an editor first):

```json
{
  "date": "YYYY-MM-DD",
  "order": 1,
  "track": "tools",
  "source": "Short source name(s)",
  "headline": "News headline, max ~90 characters",
  "subcopy": "One or two sentences: how this helps a video editor in their work.",
  "body": ["Paragraph 1: what happened, with facts and dates", "Paragraph 2: details", "Paragraph 3: caveats"],
  "tryIt": "One concrete way to use it in an edit this week.",
  "repo": {"name": "owner/repo", "url": "https://github.com/owner/repo", "stars": 123, "license": "MIT", "created": "YYYY-MM-DD"},
  "links": [{"label": "Source title", "url": "https://..."}]
}
```

`repo` is only for GitHub stories; omit it otherwise. All URLs must be `https://`.
Also set `editions/YYYY-MM-DD`:
`{"date", "title" (one-line theme of the day), "intro" (2 sentences), "whatsapp": "pending"}`.
Write everything in one `ArtifactData` `batch`.

## 5. Send the brief

### 5a. Email (always)

Save today's stories as files with `ArtifactData` `query` (collection `stories`,
`where` date == today, `out_dir` = a scratch dir), then build the email:

```
python3 ai-dailies/build_email.py <out_dir>/stories YYYY-MM-DD "<edition title>" "<intro>" > email.html
```

Send it with the Gmail connector tool `send_message` to the account's own address
(the address the Gmail connector is signed in as, the owner of this artifact):
`to` = that address, `subject` = `AI Dailies · <D Mon>: <edition title>`,
`htmlBody` = the contents of email.html, `body` = a one-line plain-text fallback
with the artifact link. Then set `email` to `"sent"` or `"failed"` on `editions/YYYY-MM-DD`.
If no Gmail tool is available, mark `email: "failed"` and say so at the end.

### 5b. WhatsApp (once CallMeBot is set up)

Write the message to a scratch file in this format (WhatsApp markdown):

```
*AI Dailies · 27 Nov*
<edition title>

*1. <headline>*
<subcopy>

*2. <headline>*
<subcopy>

…

Full stories + links: https://claude.ai/artifact/GhpMWQEkDL7WcvU4ZkCDDY
```

Separate stories with a blank line (the sender splits on blank lines). Then run:

```
python3 ai-dailies/send_whatsapp.py <file>
```

Then update `editions/YYYY-MM-DD` with `whatsapp`: `"sent"` or `"failed"`. If the
script says `CALLMEBOT_PHONE`/`CALLMEBOT_APIKEY` are missing, mark it `"failed"`
and carry on. Email is the backup until WhatsApp works.

## 6. Finish: your final message is the email

The scheduled task emails your final message to the owner. Make it the
brief itself, in this shape:

```
AI Dailies · <D Mon YYYY>: <edition title>

1. <headline>
   For your edit: <subcopy>
   Full story: https://claude.ai/artifact/GhpMWQEkDL7WcvU4ZkCDDY#s-<doc id>

2. …

Open AI Dailies: https://claude.ai/artifact/GhpMWQEkDL7WcvU4ZkCDDY
Delivery: email <sent/failed/not available> · WhatsApp <sent/failed>
```

Don't commit or push anything during a daily run.
