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
