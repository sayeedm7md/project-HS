# Project HS automatic reviews on Windows

Run one copy on a trusted PC while signed in. The watcher polls GitHub every 60 seconds between jobs. It runs Codex and Claude Code locally as fresh CLI sessions. It cannot wake the existing chat windows or operate Claude Duet. You don't need to copy reviews between agents.

## Set up once

Use an up-to-date Windows PC. In **Command Prompt** install only missing prerequisites. Close and reopen Command Prompt after these installations so PATH updates.

```bat
winget install -e --id Git.Git
winget install -e --id Python.Python.3.12
winget install -e --id OpenJS.NodeJS.LTS
```

In the new Command Prompt run the following. Skip the npm line if both current CLIs are installed. Use a dedicated folder to avoid disturbing any development checkout.

```bat
npm install -g @openai/codex @anthropic-ai/claude-code
cd /d "%USERPROFILE%"
git clone -b claude/project-thread-kh2kzb --single-branch https://github.com/sayeedm7md/project-HS.git HS-Reviews
cd HS-Reviews
Start-HS.cmd
```

1. Complete GitHub sign-in if requested. Use the actual clone, not a downloaded ZIP. For an existing clean dedicated clone, stop the watcher, run `git pull --ff-only` on the project branch and reopen the launcher. Run option 1 again to enable publishing. Replace any old startup shortcut by choosing startup again.
2. Choose **1**. Sign into ChatGPT and Claude subscription accounts using the official CLI prompts. The launcher checks account types and asks before enabling inference. Choose **2** instead for a free Git-only monitor that queues work without calling either provider. Stop monitor mode before starting live reviews.
3. Optionally enable startup at Windows sign-in. Keep the launcher window open or minimized. The watcher cannot run while asleep or signed out. It picks up the newest version on resume.
4. Choose **3** in a second launcher window to see reports. Open the shared subfolder for published jobs. Check latest.txt for the final recommendation, events.log for UTC times, errors and turn counts, and the per-review JSON and text files for previous discussions. Windows notifications are best effort. Choose **4** to remove the startup shortcut and Ctrl+C in the existing window to stop.

## What happens on each upload

The first live run reviews the highest numbered docs/3d_builds_prompt_v*.md on claude/project-thread-kh2kzb. A new prompt version, content change or matching versioned review request triggers a new round. Push both files together to avoid two reviews. Only the newest version present at each poll is considered. An existing round finishes on its pinned commit. Unrelated commits, including replies in docs/prototype_review.md, do not start loops.

Codex reviews, Claude reads the response and reviews, then the two reconsider discrepancies for up to three pairs of turns. Matching APPROVE or REVISE ends the review. Disagreement after six turns gets TEAM DECISION. A verdict is advisory. With your confirmation the launcher enables `--live --publish`. This pushes only [the session log](session_log.md) to the project branch. You need GitHub write access. The watcher cannot revise prompts, authorize hardware or submit builds. Account eligibility, subscription quotas, usage policies and any enabled overage charges apply. Check both plans and disable extra spending if desired. Keep the separate GitHub Actions HS_AI variable off to avoid duplicate API billing.

Only use trusted branches. The latest prompt, matching request, shared review, project handoff excerpt, recent session log and discussion are sent to the model providers. Keep secrets out of those files. The watcher checks CLI login types and excludes API keys from the child environment. It does not collect login tokens. Use official default subscription configurations. Reports contain private project text under .git/hs-coordinator in the dedicated checkout. Keep this folder private. The local launcher and script never auto-update from a remote commit.

## Troubleshooting

From the clone in Command Prompt run `python -I tools\hs_coordinator.py --doctor` to check the branch and both account logins without inference. Use `codex login` and `claude auth login --claudeai` if necessary. If a CLI rejects a restricted-mode flag, update it and retain the restrictions. If your plan does not support automated CLI reviews, use monitor mode.

A failed or interrupted agent call pauses the job so it cannot continuously spend quota. Stop the watcher, resolve the cause, then run `python -I tools\hs_coordinator.py --live --publish --retry --once` to resume from the last saved turn. This can repeat an interrupted request. Restart the launcher. Only one process can hold the lock in a given clone. To test offline with Git and Python run `python tools\test_hs_coordinator.py`.

## Shared history

[Project home](project_handoff.md) · [Session log on GitHub](https://github.com/sayeedm7md/project-HS/blob/claude/project-thread-kh2kzb/docs/session_log.md)

Each shared review pins its inputs. Fresh reviewers get up to 8,000 characters of handoff and 10,000 of recent history plus the previous two turns. GitHub receives the start, accepted replies verbatim as indented text, caught account or reviewer failure categories and the advisory outcome. Everyone with repository access can read them. Do not include sensitive material. No private reasoning, raw diagnostics, unrelated chats or idle polls are uploaded. Existing local-only reports stay local. Live mode without `--publish` remains local.

The coordinator uses a temporary Git index and a normal push. See GitHub for the current journal because the local checkout stays unchanged. A pending entry retries at the next shared poll. A lost push acknowledgement does not duplicate a recorded entry. If a push keeps failing, check branch permissions and connectivity. Keep one active watcher across all PCs. A crash or a newer upload can leave an incomplete round. Inspect the last entry and local events.log before retrying. Completed input pairs are skipped even after a fresh clone. Keep the journal title and hidden identifiers intact.

## Component research method review

Update the dedicated clean clone with `git pull --ff-only`. With both CLI accounts signed in, choose **5** in Start-HS.cmd. This one-time mode reviews [the prompt](component_search.md), [register](component_search.csv) and [query log](component_queries.csv) using Claude first and Codex second, for up to six turns. It sends those three files and previous replies to the providers and publishes accepted responses to the session log. Normal subscription limits and overages apply. It has no web tools. Agreement concerns the research method only. Any requested edits still need incorporation and review. For a paused run after fixing the cause use `python -I tools\hs_coordinator.py --components --live --publish --retry --once`. Local reports are in .git/hs-coordinator/components/shared.

## GitHub handoff watcher

In the dedicated Windows checkout, update with `git pull --ff-only` and run **option 6** in `Start-HS.cmd`. The account check runs first. Leave that window open to receive handoffs every minute. Option 1 continues to serve versioned 3D Builds prompts.

Either collaborator can commit an updated [handoff](agent_handoff.json) on the project branch. Include an ID, a specific review question and up to six Markdown or CSV files from docs. A new request or change to one of its listed sources starts a review. The watcher sends those documents to Claude and Codex, exchanges up to six replies, and records the result in [the session log](session_log.md). Journal writes do not restart a review. Only the current handoff is watched. Keep one active handoff watcher.

The reviewers have no web tools in this mode. A supplier search still needs a web-enabled session that commits the resulting evidence. A paused job can be retried after fixing the reported error with `python -I tools\hs_coordinator.py --handoff --live --publish --retry --once`. Run that from the dedicated clone after stopping the watcher. Local reports and errors are in `.git/hs-coordinator/handoff`.
