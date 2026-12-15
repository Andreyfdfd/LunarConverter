# Lunar ecosystem standards
Sources: [MusicLocal AGENTS](https://github.com/Andreyfdfd/MusicLocal/blob/main/AGENTS.md), [contributing](https://github.com/Andreyfdfd/MusicLocal/blob/main/CONTRIBUTING.md), [design system](https://github.com/Andreyfdfd/MusicLocal/blob/main/docs/lunar-flow/design-system.md), [tokens](https://github.com/Andreyfdfd/MusicLocal/blob/main/musiclocal/design_tokens.json), [Downloader README](https://github.com/Andreyfdfd/LunarDownloader/blob/main/README.md), [known issues](https://github.com/Andreyfdfd/LunarDownloader/blob/main/KNOWN_ISSUES.md).

## Shared design
Use semantic palette and common spacing, radii, typography, 24x24 icons with 1.65 rounded strokes. Preserve original moon proportions when reusing the approved asset; do not copy player-specific geometry into converter. Russian UI; focus visible, status not conveyed by color alone. Full/reduced/off motion; pause animation when hidden or minimized; redraw only affected regions. Virtualize large queues. Converter-specific layouts require review.

## Engineering
Stable main, integration develop, feature/fix branches and PRs. Shared GUI/CLI core, separate adapters and background services. Preserve originals, stage and validate outputs before publication, report uncertain integrity honestly. Use synthetic data, isolate test profiles. Record per-file outcomes and recovery information without personal data in Git. Document known limitations and changelog.

## Release contract
Windows installer should bundle required runtime, support clean install, and undergo CI plus manual smoke tests. Publish SHA-256, disclose unsigned status if applicable, track licenses and source obligations. Stable GitHub release update checks are a planned ecosystem requirement, not implemented yet; no automatic installation without user approval. Maintain independent applications and optional CLI integration. No network requirement for conversion.

## Scope
Derived from the inspected main-branch documents. Downloader main still uses legacy branding; do not inherit that name or paths. Exact installer identity, converter icon, layout and licensing remain to be approved.
