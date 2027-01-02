# Scheduled diary scans

Both writers follow [AGENTS.md](AGENTS.md):

@AGENTS.md

**For now Claude writes both reports** (first paragraph of AGENTS.md), until the owner says that Codex is back. The points below are the usual rotation.

For Claude this means:

[Owner's handoff](https://github.com/chouyuan710-dotcom/trenches-playbook/issues/3) effective with the 2026-12-30 07:31 Beijing edition.

- **Claude writes the wallet report.** Continue [Daily Flow](daily-flow/CLAUDE.md) on its existing schedule with its existing rules. If a scheduled job combines both scans, run the wallet part only.
- **Codex writes the X report.** A scheduled Claude job for [Social News Diary](diary/social-news-diary/README.md) runs `python3 diary/standin.py` first. Unless it says MISSING and names Claude, exit before fetching posts or writing files. Claude never writes an older X edition later and never changes an X report, PDF or pick of Codex.
- Not finished with the wallet report ten minutes before 08:00 or 20:00? Run `python3 diary/standin.py take wallet Claude` and push the line.
- Before publishing a wallet report, sync the latest `main`. Keep the X rows in `diary/README.md` and the X records in `diary/picks/` intact when merging wallet updates.
