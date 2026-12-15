# Lunar Converter
- Follow docs/lunar-standards.md and LUNAR_ROADMAP.md.
- Keep main stable; use feature/* or fix/* branches from develop and PRs into develop.
- Never overwrite or delete originals. Test with synthetic fixtures or copies, not personal libraries.
- GUI and CLI share the same conversion core. Offline by default; no telemetry without consent.
- Use Russian UI, shared Lunar design tokens, accessible focus and reduced/off motion.
- PowerShell scripts report stages and progress; interactive snippets use & { ... }.
- Run automated tests and report actual results; verify Windows GUI with real screenshots before acceptance.
- Do not commit user data, secrets, logs, environments or build binaries.
- Do not publish installers until dependency licensing and release checks are complete.
- Do not invoke Codex or ChatGPT Work without owner permission.

- End every development report with verified process status, CI/build/test results, pending dependencies, next step and required owner actions. Distinguish planned, running and completed work; never imply unattended continuation without an actual automation.
