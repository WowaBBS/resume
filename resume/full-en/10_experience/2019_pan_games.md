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

