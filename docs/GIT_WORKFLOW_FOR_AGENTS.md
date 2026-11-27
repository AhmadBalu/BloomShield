# Posting to the BloomShield repository — instructions for an AI agent

Written for an agent (or a human) that has been asked to commit and push changes.
Read this before running any git command.

## 1. Where the repo is

| Item | Value |
|---|---|
| Working directory | `/root/bloomshield Latest` (note the space — always quote it) |
| Remote | `https://github.com/AhmadBalu/BloomShield.git` |
| Default branch | `main` |
| Account | `AhmadBalu` |
| Commit identity | `AhmadBalu <ahmad@balu>` |

Cloning elsewhere is fine; all paths below are relative to the repo root.

## 2. Authentication

The remote is a **plain HTTPS URL with no embedded token**. Authentication is supplied
separately and must never be written into the repo.

Recommended, in order:

1. **`gh` CLI already authenticated** — check with `gh auth status`.
   `git push` then works with no further setup.
2. **`GH_TOKEN` environment variable** — set by the operator in their shell profile.
   Do not echo it, do not write it to a file, do not commit it.
3. **Never**: paste a token into chat, put it in a remote URL, or store it in
   `.git-credentials` inside the repo.

If authentication is missing, **stop and ask the operator** to run `gh auth login`.
Do not create or guess a token.

## 3. The commit loop

```bash
cd "/root/bloomshield Latest"

git status --short                    # what changed
git add <specific paths>              # prefer explicit paths over `git add -A`
git diff --cached --stat              # sanity check the staged set

# secret scan — must print nothing
git diff --cached | grep -nE 'ghp_|github_pat_|sk-[A-Za-z0-9]{20,}|BEGIN (RSA|OPENSSH|EC) PRIVATE KEY|password[[:space:]]*=' || echo "clean"

git commit -m "<area>: <what changed and why>"
git push origin main

git log --oneline -1                  # record the SHA
git ls-remote origin main             # confirm the remote moved to that SHA
```

Report the commit SHA and a one-line summary of what changed. Do not claim a push
succeeded without the `ls-remote` check.

## 4. Never commit

- `.env`, `.env.*` (only `.env.example` is allowed), `*_env.sh`, any credentials file
- `node_modules/`, `.next/`, `*.tsbuildinfo`, build output
- `data/` — raw and derived datasets are gitignored; commit the **fetch script**, not the data
- Anything containing a token, password, API key, or a private key

If a secret was already committed, say so immediately and treat it as compromised;
do not silently rewrite history.

## 5. Branch rules

- Work on `main` only if the operator said so. Otherwise branch: `git switch -c <area>/<topic>`.
- **Never force-push `main`.** Never rewrite published history.
- Other branches may belong to teammates (`hakim/frontend-mvp`, etc.) — do not delete or
  force-push them.
- Do not touch unrelated files in a commit; keep the diff scoped to the task.

## 6. Two web apps — know which one you are changing

| Directory | What it is | Deployed? |
|---|---|---|
| `webapp/` | Next 15 — the **live** site at bloom-shield.com | **Yes** — systemd unit `bloomshield`, `next start` on 127.0.0.1:3000 |
| `frontend/` | Next 16 — the v4 marketing rebuild | No |

Deploying `webapp/` (only when explicitly asked):

```bash
cd "/root/bloomshield Latest/webapp"
npm run build
sudo systemctl restart bloomshield
systemctl is-active bloomshield          # expect: active
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:3000/   # expect: 200
```

The Apache vhost also serves `taqyimat.net` — **do not modify Apache config.**

## 7. Conventions

- Commit messages: `area: what changed` (e.g. `ar: replace انفجار with ازدهار`, `webapp: add Arabic toggle`).
- Never commit contact-bearing decks or documents containing personal data.
- Do not "fix" unrelated formatting in the same commit.
- Numbers in any content must be measured or explicitly labelled as simulated — never invented.
