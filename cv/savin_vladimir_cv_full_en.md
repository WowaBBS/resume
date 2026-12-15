<p align="right"><a href="../README.ru.md">Русский</a> · <b>English</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../README.md">Short</a> · <b>Full</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="savin_vladimir_cv_en.pdf">PDF</a> · <a href="savin_vladimir_cv_en.docx">DOCX</a></p>

# Vladimir Savin

**Tech Lead / Senior C++ Programmer — Unreal Engine**

Remote (EU / worldwide) · open to occasional travel · +7 917 143-51-22 · wowabbs+hh1@gmail.com · Telegram @wowabb · github.com/WowaBBS

---

## Summary

Tech Lead / Senior C++ Programmer with 25 years in commercial software and 14 years in game development. Tech Lead since 2011: Studio MONO (INSOMNIA: The Ark), then 6 years 7 months at PAN GAMES on Unreal Engine (UE4 → UE5). Owned the architecture of ~45 subsystems, led a team of up to 30 engineers (6 C++ / 15 Blueprint) and shipped to five platforms. Strong in gameplay systems for RPGs and shooters (inventory, attributes and modifiers, saves, UI), client–server networking, developer tools, and backend services for online games. Comfortable diving into large unfamiliar codebases and refactoring legacy code without a rewrite.

## Core Skills

- C++17 (primary), C++11/14, familiar with C++20; Unreal Engine 4/5, Blueprint, C#, Lua, PHP
- Gameplay: inventory, attributes and modifiers, save/load, UI, interactions
- Networking: replication, server-side validation, anti-cheat, digital signatures
- Backend: game server orchestration, matchmaking, metrics, analytics, monitoring
- High-load services: 10,000 CCU, 15 matches/s, multithreading, atomics, lock-free structures, sharding
- Security: cryptography, digital signatures, incident analysis
- Tooling: profilers, ImGui, logging and build systems
- Practices: code review, automated tests, mentoring, technical interviews
- Cross-platform: Windows, Linux, macOS, iOS, Android; CI/CD, Docker, Kubernetes

## Experience

### PAN GAMES — Tech Lead / Senior C++ Programmer
June 2019 – December 2025 · **BULLET YEETERS** ([Steam](https://store.steampowered.com/app/3624020/BULLET_YEETERS), [Epic Games Store](https://store.epicgames.com/en-US/p/bullet-yeeters-438176))

Stack: C++, Unreal Engine 5, Blueprint, PHP, MySQL, C#, PlayFab, Azure, Docker, Kubernetes, CI/CD, Linux, SVN, Git.

**Architecture and team**

- Client–server game, boundaries of ~45 subsystems.
- Team of up to 30 engineers (6 C++ / 15 Blueprint): code reviews, technical interviews, mentoring.
- Designed APIs so that correct use was the easy path and typical developer mistakes cost less.
- Estimated the cost and risk of technical decisions before taking them.

**Gameplay**

- Systems for RPGs and shooters: inventory, attributes and modifiers, saves, UI, interactions.
- Prototypes of session-based shooters (TPS/FPS/RTS) and an ability system.

**Networking and anti-cheat**

- **pcap traffic analyser via PHP FFI** (libpcap/Npcap) — non-blocking capture integrated into the event loop, BPF filters, packet injection, Ethernet/IPv4/IPv6/TCP (with options)/UDP parsing; built to understand an in-game latency drop.
- Replicated inventory with incremental updates and item interaction rules: the full INSOMNIA feature set while minimizing traffic.
- "Smart client — dumb backend": computation on the client, the server validates rules and digital signatures, with part of the validation duplicated client-side to avoid latency.

**Developer platform**

- JSON serialization on Unreal Engine reflection aware of `UStruct`/`UProperty`: no hand-written serialization code; the tool was used for communication with any service.
- A single client–backend integration layer; a content loader bypassing the stock UE pipeline.
- Preloading of assets that the engine does not load automatically, plus deferred loading to save memory — against hitches and memory spikes.
- Logging and a UE log parser: collects logs from all servers and clients, searches keywords, computes statistics, discovers new events — this is how bugs that did not reproduce locally were caught.

**Integrations**

- Purchases via Steamworks and EOS SDKs: an internal purchase API used by every developer on the project.
- IronSource and Tenjin — rewarded-ad purchases, analytics and attribution.
- GameAnalytics, Firebase, MMPs — ran in parallel with the in-house metrics tooling.
- Keeping integrations alive across UE version migrations and Android/macOS API changes.

**Backend**

- A modular monolith on PHP: a single deployment, but each server enables only the services it needs — this is how services were split in practice and load was distributed.
- Modules are loosely coupled: if the data is not on this server, the client requests it from another — the system is designed for partial availability rather than hard calls.
- Designed but not proven in production: sharding entities across servers (player inventory, game queues) with duplication to another server for failover. Load was low enough to need only service separation.
- Queues: workers handle several components and can be launched separately.
- Thanks to PHP, hotfixes were applied on the server without a rebuild or redeploy.
- Game server orchestrator: full lifecycle, demand prediction, resource-based shutdown and a pool of ready-to-play instances, build delivery, map preloading, log collection.
- Matchmaking: server region selection, team formation by parameters.
- Inventory, friends and chats, monitoring with Telegram alerts, push notifications, metrics and analytics.

**Data layer:** declarative schema definition — tables, typed fields with defaults, primary keys, unique indexes, computed fields, migrations (Update/Upgrade) and transactions; a table manager with property access.

**Engineering practice**

- Migrated the project between UE versions, updated third-party integrations, kept it running on Windows, Linux, macOS, iOS and Android.
- Automated tests on the backend and in C++: about 120 files and 15,000 lines, scenario checks (request → response → resulting state) for inventory, lobby, queues, and match start.
- A Docker/Kubernetes specification for the orchestrator, implemented together with the system administrator.
- CI/CD and builds for five platforms: every developer could build and test their own version.

**Scale**

- 15 matches/second with 20 players each; 10,000 concurrent players (architected for 100,000); up to 34 orchestrators and 30 servers each (architecture: 500 and 100).

**Queue and data delivery on files ("rooms")**

- Each queue is a file on disk: header, then repeated blocks of packet size + binary packet.
- Served by nginx over plain HTTP without TLS — twice the download speed and latency of HTTPS; the payload is encrypted inside the file, and the encryption and signature keys are given only to clients allowed to read it.
- The client fetches only the remainder from its last offset (HTTP range); if the file has not changed it gets 304 Not Modified by ETag and downloads nothing. The status room is the exception: its whole body is sent on change.
- The client keeps a local copy and can work offline with the last known data.
- Two modes: queue and plain data; served through a CDN.
- Used for: a shared status room (maintenance, overload, which servers to connect to); per-client async response rooms; the project inventory room (tree, diffs, a new room once diffs pile up, the old one serving old sessions); the per-user inventory room following the project rules.
- Result: server load about 100 times lower, response time about 1 second instead of 30–60.
- Scale: up to 20,000 rooms at once, 10,000 clients, one poll per second; a session room is usually up to 32 KB (up to 256 KB for long sessions), the project room up to 500 MB, a user room usually under 30 KB.
- Planned: player and group chats on rooms, a score list following the "smart client, dumb backend" rule, and moving an inventory between servers as a single signed file.
- Separate queues for specific cases: Telegram delivery (non-sequential because of rate rules) and match/team build queues (regions, multi-region membership, several build parameters).

### Alersteam — Senior C++ Programmer
September 2018 – August 2023 · **Exoplanet First Contact** (Steam) · concurrent project

Stack: C++, OpenGL, Lua, PHP, CMake.

Scope: engine layer and developer tooling — build system, profiler, debug visualisation, third-party integrations.

- Built WBuild.php, a build system that runs a full build from all sources in every mode in minutes instead of hours ([github.com/WowaBBS/WBuild.php](https://github.com/WowaBBS/WBuild.php)).
- Built a low-overhead profiler with an interactive call tree; its data led to removing multiple bottlenecks.
- Built Debug3D for visualizing bones, physics, interaction zones, and scatterer, plus ImGui tools for debugging and content editing.
- Built the logging system with UE-style source management and an automatic object scatter system.
- Integrated Wwise, RenderDoc, CrashFix, HBAO, Tracy, Recast, Umbra, Cal3D, Theora, DevIL.

### Studio MONO — Lead Programmer / Tech Lead
January 2011 – December 2018 · **INSOMNIA: The Ark** (Steam)

Stack: Unreal Engine, Ogre3D, Bullet, C++, Blueprint, Lua, C#, PHP, shaders.

- **Inventory:** logical inventory with nested containers, slots, item behavior rules (including debuffs, effects, abilities) and integration with attributes, saves, and UI.
- **Attributes and modifiers:** calculation system covering all modifiers, with a calculation trace for debugging and anti-cheat protection.
- **Saves:** custom compressed format (JSON plus packed binary) with save-slot rotation; save and load under 100 ms.
- **UI:** interface state management on a dynamic finite state machine, letting developers change their own parts without conflicts.
- **Interactions:** loot, trading, workbenches, repair, switches, ladders.
- Ogre3D engine layer: shader-based lighting, particles, physics, animation, AI, Blender export plugin, asset building with LOD.
- Owned technical documentation, developer consulting, code review, internal tools, and automated gameplay tests.
- Publications: "How we stopped being afraid of Ogre and started making a game on it" — [habr.com/ru/companies/mono/articles/228139](https://habr.com/ru/companies/mono/articles/228139/)

### NetCracker — Lead Software Engineer
June 2010 – January 2015 · BSS/OSS for telecom · concurrent project

Stack: Java, Oracle, PostgreSQL, Spring, JUnit, CI/CD.

- Optimized a database query behind a report: generation time dropped from days to minutes.
- Refactored a PDF network-schema generator into 250+ classes instead of a class of static methods, keeping functionality and enabling extension.
- Built a mock-testing library so other teams could write their own automated tests, and a grant auditing system that analyzes the grant inheritance graph.
- Added a layer over the ORM: each row got a proxy object describing its behaviour according to its type (a field value), so rows behaved differently within the same table.

### Earlier, 2000–2010

- **Samara State University, Distance Learning Department** (2004–2010): e-learning server, textbook builder (led creation of ten textbooks), video conferencing, physics exam-prep system.
- **Samara State University, IT Analytics Center** (2005–2007): in-house CMS, alumni database, dozens of university websites. **Lecturer** (2005–2007): LabVIEW, C++, TCP/IP, cryptographic protocols.
- **VeloWaver** (2004–2005): cross-platform C++ game library for Win32, Windows CE, Symbian; several games.
- **Pixel** (2003–2004): TCP/IP stack from scratch (IP, TCP, UDP, ICMP, DHCP, ARP, NTP, DNS) for the Vigil OS; encryption, authorization, and remote control protocols for a video surveillance system.
- **Active Solutions** (2000–2001): PHP web framework, markup, database design.

## Projects

- **BULLET YEETERS** — [Steam](https://store.steampowered.com/app/3624020/BULLET_YEETERS) · [Epic Games Store](https://store.epicgames.com/en-US/p/bullet-yeeters-438176)
- **INSOMNIA: The Ark** — [Steam](https://store.steampowered.com/app/783170/INSOMNIA_The_Ark) · [MobyGames](https://www.mobygames.com/game/114363/insomnia-the-ark/credits/windows/)
- **Exoplanet First Contact** — [Steam](https://store.steampowered.com/app/531660/Exoplanet_First_Contact/)
- **WBuild.php** — [github.com/WowaBBS/WBuild.php](https://github.com/WowaBBS/WBuild.php) — build system for C++ projects; used in Exoplanet First Contact.
- **Research projects (personal)** — parsers, translators and language interpreters (an HTML parser tolerant of broken markup — [code in WLib.php](https://github.com/WowaBBS/WLib.php/tree/master/Src/WLib/XML); a FORTH-like interpreter); at school, two OSes for x286 and x386: scheduler, process isolation, file system, rendering optimisation.

## Education

Samara State University, 1999–2005. Faculty of Mechanics and Mathematics, Computer Security. MSc equivalent.

**Languages:** Russian — native; English — **B2** (technical documentation and written communication: confident; limited speaking practice).
