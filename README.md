# Knowledge packs

Offline reference packs for local AI models, free for everyone. Each pack is one Markdown file, made from openly licensed references.

| Pack | Size | What is in it |
|------|------|---------------|
| [Reverse engineering](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/reverse-engineering.md) | 21.2 MB | Step-by-step courses (x86, x64, ARM, embedded, Windows), malware analysis walkthroughs, Android and iOS apps, Go internals and debugging, firmware extraction (binwalk, unsquashfs, UBI), fuzzing, and guides for Ghidra, Binary Ninja, radare2, Rizin, x64dbg, WinDbg, GDB, angr, Frida and more |
| [Security](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/security.md) | 17.9 MB | MITRE ATT&CK techniques, groups and tools, web and API security, secure coding, Sigma detection rules |
| [Windows](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/windows.md) | 7.1 MB | Win32 programming and internals, Sysinternals |
| [Linux](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/linux.md) | 14.2 MB | Linux kernel documentation |
| [macOS](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/macos.md) | 1.3 MB | XNU kernel, Apple Silicon internals (boot flow, GPU, Device Tree) from Asahi Linux, security settings with checks and fixes, Santa |
| [Programming](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/programming.md) | 31 MB | Python, Rust, Go, Kotlin, Dart, TypeScript, PowerShell, PostgreSQL, Git |
| [Web](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/web.md) | 19.5 MB | HTML, CSS and JavaScript from MDN Web Docs |
| [Networking](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/networking.md) | 1.8 MB | TCP/IP, routing and BGP, DNS and DNSSEC, TLS, HTTP, Ethernet and Wi-Fi from the open CNP3 textbook; the Wireshark user guide; CoreDNS server docs |
| [APIs](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/api.md) | 1.2 MB | OpenAPI (Swagger) specification, gRPC concepts and guides, the GraphQL specification, and mitmproxy for reading and changing HTTP and HTTPS traffic |
| [Games](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/games.md) | 1.7 MB | Game Boy hardware (Pan Docs), the MAME debugger for game reverse engineering, writing libretro/RetroArch emulator cores |
| [Game tool methods (guide)](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/game-methods.md) | 0.1 MB | An original guide in 18 chapters: the five ways game tools work, mapping a client, finding game state in memory, signatures that survive updates, running code inside a game, hooking, script engines and what an unlocker is, Unity, Unreal Engine, Java and Android, network protocols, bot design, how games detect tools, data files and emulators, a practice lab, and a table of top games with engine, supported interfaces, community tools and protection |
| [Game modding and automation](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/game-modding.md) | 2.4 MB | The Game Hacking Academy course (memory, debugging, code caves, DLL injection, bots), function hooking (Detours, MinHook, SafetyHook, PolyHook), script and mod loaders (UE4SS, Harmony, Reloaded-II, MelonLoader, REFramework), Unity IL2CPP tools (Il2CppDumper, Cpp2IL, Il2CppInterop), Godot RE Tools, console game decompilation (decomp-toolkit, splat), navigation meshes (Recast and Detour), Lua 5.1 and LuaJIT, and automation by screen and input (PyAutoGUI, Airtest, Poco, MaaFramework) |
| [World of Warcraft API](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/wow-api.md) | 3.3 MB | Addon programming from the Warcraft Wiki: secure execution and tainting, protected functions, secret values, secure templates, macros, the TOC format and how-to guides. API reference: functions with parameters and return values, widgets, events and their values, console variables and enumerations |
| [Minecraft](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/minecraft.md) | 6.1 MB | Bedrock add-ons, commands and the Script API (Minecraft Creator), Java Edition mods (NeoForge), servers and plugins (Paper, Folia, Velocity), bots over the network (Mineflayer) and pathfinding (Baritone) |
| [Roblox](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/roblox.md) | 8.5 MB | Roblox Creator Docs (scripting, data stores, networking, security against exploiters), the full engine API reference (classes, data types, enums) and the Luau language |
| [More games](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/raw/knowledge-packs/game-scripting.md) | 3.1 MB | Plugin and scripting APIs: Final Fantasy XIV (Dalamud, FFXIVClientStructs), Counter-Strike 2 (CounterStrikeSharp, Source 2 Viewer), Terraria (tModLoader), Stardew Valley (SMAPI), Cyberpunk 2077 (redscript), EVE Online (ESI) and Steam (ArchiSteamFarm) |

## How to use them

1. Download a pack. If your browser shows the text instead, save the page as a file.
2. In the app, open **Settings > Knowledge Library** and add the file.
3. Add only the packs you need, because every pack makes the search a little slower.
4. Ask a question. The chat shows which passages were used, so you can check the answer.

The Knowledge Library is new and not in the released app yet. It is on the [feat/knowledge-library](https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform/tree/feat/knowledge-library) branch. The packs are plain text, so they also work in other apps that can search documents.

## Sources and licenses

Every pack starts with a list of its sources, their copyright holders, licenses and versions, and each page names its source. The pages stay under the license of their source, so check it before you reuse them. The full license texts are in the packs or in [licenses](licenses).

In the reverse engineering pack, pages that did not change for more than three years have the year in their title, so you know which ones to check for newer versions.

The game tool methods guide is original work by VortexQ8 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its chapters and the practice programs are in [guides/game-methods](guides/game-methods). It teaches methods and how protection works, and gives no steps against a particular online game.

Headings were moved, and pictures and page settings were removed. None of the sources endorses this collection. Use what you learn only on systems that you own or have permission to test.

To build the packs yourself, install PyYAML and `pdftotext`, then run `build_packs.py` with a folder of source clones and an output folder. Run `fetch_wiki.py` with the same folder first to download the Warcraft Wiki pages. The guide is built from the `guides` folder next to the script. Clone the sources with their history (`git clone --filter=blob:none`) to get the years.
