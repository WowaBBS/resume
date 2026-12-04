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

**Engineering practice**

- Migrated the project between UE versions, updated third-party integrations, kept it running on Windows, Linux, macOS, iOS and Android.
- Automated tests on the backend and in C++: about 120 files and 15,000 lines, scenario checks (request → response → resulting state) for inventory, lobby, queues, and match start.
- A Docker/Kubernetes specification for the orchestrator, implemented together with the system administrator.
- CI/CD and builds for five platforms: every developer could build and test their own version.

**Scale**

- 15 matches/second with 20 players each; 10,000 concurrent players (architected for 100,000); up to 34 orchestrators and 30 servers each (architecture: 500 and 100).
