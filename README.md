# MonsterForge

Build original monsters from 3D parts, then export them for 3D printing or games.

- **1,368 sculpted parts**: bodies, heads, eyes, mouths, horns, ears, noses, arms, legs, wings, tails, fins, spikes, armour, accessories and oddities
- Parts snap onto the creature, mirror left and right, and can be moved, resized and recoloured
- Exports STL (printing), GLB (game engines) and OBJ
- Works offline. No account, no tracking, no ads

## Install (Windows 10/11, 64-bit)

Download `MonsterForge-Setup-<version>.exe` from the project's download page and run it.

**"Windows protected your PC"?** The installer isn't code-signed, because certificates cost money every year, so Windows doesn't recognise the publisher. That message says "unknown", not "infected". You can check for yourself:

1. **Compare the checksum** with the one on the download page:

   ```powershell
   Get-FileHash .\MonsterForge-Setup-0.5.0.exe -Algorithm SHA256
   ```

2. **Scan it** with your antivirus or on virustotal.com.
3. **Read the code and build it yourself** (below).

If you're not comfortable, don't run it. Building from source gives you the same app.

## Is it safe? What to look at

| Claim | Where to check |
|---|---|
| The app window can't reach the internet | `desktop/app/main.mjs`: `onBeforeRequest` cancels everything except the local server |
| The local server can't be reached from your network | `apps/server/src/desktop.ts`: listens on `127.0.0.1` only |
| Nothing is collected | No analytics or update code; see `apps/server/src/privacy/legal/desktop/privacy.md` |
| Your work stays in one folder | `%APPDATA%\MonsterForge` |

## Build from source

You need [Node.js](https://nodejs.org) 22 or newer.

```powershell
npm install
npm run dev                # development: http://localhost:5173
```

The Windows installer:

```powershell
npm run build
cd desktop
npm install
npm run dist               # desktop/release/MonsterForge-Setup-<version>.exe
```

Checks: `npm test -w @monsterforge/server`, `npm test -w @monsterforge/web`, and `npm run db:generate` followed by `npm run typecheck`.

Two builds of the same source aren't byte-for-byte identical (timestamps differ), so their checksums will differ too.

## What's in here

| Folder | Contents |
|---|---|
| `apps/web` | The editor (React, three.js) |
| `apps/server` | Local server and file storage (Express) |
| `desktop` | The Windows app (Electron) |
| `packages/shared` | Data formats shared by both sides |
| `storage/assets` | The parts library (GLB models, previews, sockets) |
| `tools/blender/sculpt` | The code that sculpts every part in Blender |

`apps/server` also contains accounts, moderation and policy drafts for a possible online version. The desktop app doesn't use them. The files in `apps/server/src/privacy/legal/drafts` are unfinished drafts, not terms that apply to anyone.

## Licence

- Code: [MIT](LICENSE)
- Parts library: [CC BY 4.0](LICENSE-ASSETS.md). Creatures you build with it are yours, no credit needed
- Bundled open-source packages: [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt)

Provided as is, without warranty. Printed models are not toys and may contain small or sharp parts.

MonsterForge was developed with the help of an AI assistant. It is an independent project, not connected to any game, film, toy or printer company.
