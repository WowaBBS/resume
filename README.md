<p align="right"><a href="README.ru.md">Русский</a> · <b>English</b>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>Short</b> · <a href="cv/savin_vladimir_cv_full_en.md">Full</a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="cv/savin_vladimir_cv_en.pdf">PDF</a> · <a href="cv/savin_vladimir_cv_en.docx">DOCX</a></p>

# Vladimir Savin

**Tech Lead / Senior C++ Programmer — Unreal Engine**

Remote (EU / worldwide) · open to occasional travel

Telephone: +7 917 143-51-22 · Email: wowabbs+hh1@gmail.com
Telegram: @wowabb · GitHub: github.com/WowaBBS

## Summary

Tech Lead / Senior C++ Programmer with 25 years in commercial software and 14 years in game development. Tech Lead since 2011: Studio MONO (INSOMNIA: The Ark), then 6 years 7 months at PAN GAMES on Unreal Engine (UE4 → UE5). Owned the architecture of ~45 subsystems, led a team of up to 30 engineers (6 C++ / 15 Blueprint) and shipped to five platforms. Strong in gameplay systems for RPGs and shooters (inventory, attributes and modifiers, saves, UI), client–server networking, developer tools, and backend services for online games. Comfortable diving into large unfamiliar codebases and doing refactoring of legacy code without a rewrite.

## Core Skills

- C++17 (primary), C++11/14, familiar with C++20; Unreal Engine 4/5, Blueprint, C#, Lua, PHP
- Gameplay: inventory, attributes and modifiers, save/load, UI, interactions
- Networking: replication, server-side validation, anti-cheat, digital signatures
- Backend: game server orchestration, matchmaking, metrics, monitoring, data layer (ORM)
- High-load services (highload): 10,000 concurrent players, 15 matches/s, multithreading, atomics, lock-free structures, sharding and scaling
- Security: cryptography (symmetric and asymmetric), digital signatures, incident analysis
- Tooling: profilers, editors, ImGui, logging and build systems
- Cross-platform: Windows, Linux, macOS, iOS, Android; CI/CD, Docker, Kubernetes
- Practices: code review, automated tests, mentoring, technical interviews, desktop applications

## Experience

### PAN GAMES — Tech Lead / Senior C++ Programmer
June 2019 – December 2025 · **BULLET YEETERS** (Steam, Epic Games Store)

Stack: C++, Unreal Engine 5, Blueprint, PHP, MySQL, C#, PlayFab, Azure, Docker, Kubernetes, CI/CD.

- **Architecture and team:** client–server game with ~45 subsystems; led up to 30 engineers (6 C++ / 15 Blueprint) — code reviews, interviews, mentoring. Designed APIs so that correct use was the easy path and typical mistakes cost less; owned technical decisions with their cost and risk.
- **Gameplay:** systems for RPGs and shooters — inventory, attributes and modifiers, saves, UI, interactions; prototypes of TPS/FPS/RTS and an ability system.
- **Networking and anti-cheat:** replicated inventory with minimized traffic; "smart client — dumb backend" — heavy work on the client, the server validates rules and digital signatures, with part of the validation duplicated client-side to avoid latency.
- **Developer platform:** JSON serialization on UE reflection aware of `UStruct`/`UProperty` — no hand-written serialization code, used for communication with any service; a single client–backend integration layer; a content loader bypassing the stock pipeline; logging and a UE log parser collecting logs from all servers and clients.
- **Integrations:** purchases via Steamworks and EOS SDKs (internal API used by every developer), IronSource and Tenjin for rewarded-ad purchases, GameAnalytics, Firebase, MMPs; keeping third-party integrations alive across UE and Android/macOS API migrations.
- **Backend:** a modular monolith on PHP with per-server service activation; game server orchestrator with resource-based shutdown and a pool of ready-to-play instances, matchmaking, inventory, friends and chats, monitoring with Telegram alerts, and a metrics/analytics platform. Own file-based queue and delivery ("rooms"): the client fetches only the remaining bytes via HTTP Range and gets 304 by ETag when nothing changed; up to 20,000 rooms — 100x less load and 1 s instead of 30–60.
- **Engineering practice:** automated tests on the backend and in C++ — about 120 files and 15,000 lines, scenario checks (request → response → resulting state) for inventory, lobby, queues, and match start; a Docker/Kubernetes specification for the orchestrator; CI/CD and builds for five platforms.
- **Scale:** 15 matches/second with 20 players each; 10,000 concurrent players (architected for 100,000); up to 34 orchestrators and 30 servers each (architecture: 500 and 100).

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

## Education

Samara State University, 1999–2005. Faculty of Mechanics and Mathematics, Computer Security. MSc equivalent.

**Languages:** Russian — native; English — **B2** (technical documentation and written communication: confident; limited speaking practice).

---

_Sources: `resume/ru/` (ru), `resume/en/` (en). PDF and DOCX are rebuilt automatically
whenever these files change._
