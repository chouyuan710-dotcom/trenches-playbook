# Scheduled diary scans

[Owner's handoff](https://github.com/chouyuan710-dotcom/trenches-playbook/issues/3) effective with the 2026-12-30 07:31 Beijing edition.

- **Claude runs Wallet Scan only.** Continue [Daily Flow](daily-flow/CLAUDE.md) on its existing schedule with its existing rules. If a scheduled job combines both scans, run the wallet part only.
- **Codex runs the X account scan.** If a scheduled Claude job requests [Social News Diary](diary/social-news-diary/README.md), exit that job before fetching posts or writing files. Do not backfill missed X runs, publish X reports, replace the X PDF or change X picks.
- Before publishing a wallet report, sync the latest `main`. Keep the X rows in `diary/README.md` and the X records in `diary/picks/` intact when merging wallet updates.
