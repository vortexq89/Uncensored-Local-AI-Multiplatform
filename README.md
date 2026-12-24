# Knowledge packs

Offline reference packs for local AI models, free for everyone. Each pack is one Markdown file, made from openly licensed references.

| Pack | Size | What is in it |
|------|------|---------------|
| [Reverse engineering](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/reverse-engineering.md) | 21.2 MB | Step-by-step courses (x86, x64, ARM, embedded, Windows), malware analysis walkthroughs, Android and iOS apps, Go internals and debugging, firmware extraction (binwalk, unsquashfs, UBI), fuzzing, and guides for Ghidra, Binary Ninja, radare2, Rizin, x64dbg, WinDbg, GDB, angr, Frida and more |
| [Security](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/security.md) | 17.9 MB | MITRE ATT&CK techniques, groups and tools, web and API security, secure coding, Sigma detection rules |
| [Windows](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/windows.md) | 7.1 MB | Win32 programming and internals, Sysinternals |
| [Linux](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/linux.md) | 14.2 MB | Linux kernel documentation |
| [macOS](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/macos.md) | 1 MB | XNU kernel, security settings with checks and fixes, Santa |
| [Programming](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/programming.md) | 31 MB | Python, Rust, Go, Kotlin, Dart, TypeScript, PowerShell, PostgreSQL, Git |
| [Web](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/web.md) | 19.5 MB | HTML, CSS and JavaScript from MDN Web Docs |

## How to use them

1. Download a pack. If your browser shows the text instead, save the page as a file.
2. In the app, open **Settings > Knowledge Library** and add the file.
3. Add only the packs you need, because every pack makes the search a little slower.
4. Ask a question. The chat shows which passages were used, so you can check the answer.

The Knowledge Library is new and not in the released app yet. It is on the [feat/knowledge-library](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/tree/feat/knowledge-library) branch. The packs are plain text, so they also work in other apps that can search documents.

## Sources and licenses

Every pack starts with a list of its sources, their copyright holders, licenses and versions, and each page names its source. The pages stay under the license of their source, so check it before you reuse them. The full license texts are in the packs or in [licenses](licenses).

In the reverse engineering pack, pages that did not change for more than three years have the year in their title, so you know which ones to check for newer versions.

Headings were moved, and pictures and page settings were removed. None of the sources endorses this collection. Use what you learn only on systems that you own or have permission to test.

To build the packs yourself, install PyYAML and `pdftotext`, then run `build_packs.py` with a folder of source clones and an output folder. Clone the sources with their history (`git clone --filter=blob:none`) to get the years.
