# Core foundation

Initial increment only, not a complete 0.1 release.
TXT to MD preserves literal text in a fenced block. MD to TXT currently exports raw Markdown source, not rendered plain text. UTF-8 only; 32 MiB input limit. Output publication requires filesystem hard-link support (e.g. NTFS). No overwrite. Queue, cancellation, legacy encodings, semantic Markdown conversion and dependency discovery remain pending.
