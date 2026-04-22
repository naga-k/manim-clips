---
name: gdrive
description: >
  Google Drive workflows backed by the gws CLI
  (https://github.com/googleworkspace/cli). Use this skill bundle whenever the
  user wants to download, upload, inspect, list, or share Google Drive files
  from the command line. Also use it when the user pastes a Drive share URL and
  asks to fetch the file, find a transcript, or move it locally.
---

# gdrive — Google Drive via `gws` CLI

Workflow layer over the `gws` Google Workspace CLI. This bundle does NOT
reimplement Drive API calls — it documents the right `gws` invocations and
wraps multi-step flows as thin scripts.

## Prerequisites

- `gws` on `$PATH` (`brew install googleworkspace-cli`)
- OAuth client JSON at `~/.config/gws/client_secret.json` plus a logged-in
  token (see [`references/setup.md`](references/setup.md) for the one-time
  setup)

Check state with:
```bash
gws auth status
```

## Sub-skills

- [`download`](download/SKILL.md) — download a Drive video and obtain its
  transcript (captions track, sibling Doc, or locally generated).

## Quick reference (one-shot Drive operations)

```bash
# Search
gws drive files list --params '{"q": "name contains '\''meeting'\''", "pageSize": 20}' --format table

# Inspect
gws drive files get --params '{"fileId": "<ID>", "fields": "id,name,mimeType,size,parents"}'

# Download binary (streaming). files.download is async/long-running — don't use it.
# --output is sandboxed to cwd; run this from the directory you want the file in.
gws drive files get --params '{"fileId": "<ID>", "alt": "media"}' --output out.mp4

# Export Google-native doc to plain text
gws drive files export --params '{"fileId": "<DOC_ID>", "mimeType": "text/plain"}' --output out.txt

# Discover any method's full parameter schema
gws schema drive.files.get
```

## Multi-account

`gws` keeps a single active account at `~/.config/gws/`. For parallel accounts,
store each account's credentials under a named path and select per invocation:

```bash
GOOGLE_WORKSPACE_CLI_CREDENTIALS_FILE=~/.config/gws/accounts/work.json \
  gws drive files list
```

The `download` sub-skill exposes this as a `--account PATH` flag.
