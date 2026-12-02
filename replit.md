# Discord Message Relay Bot

Python Discord bot that relays messages from a configured Discord account through per-channel webhooks.

## Run & Operate

- `pnpm --filter @workspace/api-server run dev` — run the API server (port 5000)
- `pnpm run typecheck` — full typecheck across all packages
- `pnpm run build` — typecheck + build all packages
- `pnpm --filter @workspace/api-spec run codegen` — regenerate API hooks and Zod schemas from the OpenAPI spec
- `pnpm --filter @workspace/db run push` — push DB schema changes (dev only)
- Required env: `DATABASE_URL` — Postgres connection string

### Discord bot

- `python3 discord-bot/main.py` — start the Discord relay bot
- `DISCORD_TOKEN` is required in Replit Secrets

## Stack

- pnpm workspaces, Node.js 24, TypeScript 5.9
- API: Express 5
- DB: PostgreSQL + Drizzle ORM
- Validation: Zod (`zod/v4`), `drizzle-zod`
- API codegen: Orval (from OpenAPI spec)
- Build: esbuild (CJS bundle)

## Where things live

- `discord-bot/main.py` — bot commands, relay logic, and SQLite persistence
- `discord-bot/README.md` — Arabic setup and Discord permissions guide
- `discord-bot/bot_data.sqlite3` — runtime configuration database, ignored by Git

## Architecture decisions

- Webhook URLs are stored per guild and channel in a local SQLite database and are never printed in bot messages or logs.
- Relay processing ignores bot/webhook messages and invokes `!help` before checking relay rules so the help command remains usable.
- Relay authorization is evaluated from the message author's current server permissions: the server owner and Administrator users are relayed.

## Product

The Discord bot lets administrators configure per-channel webhooks, enable or disable relaying, exclude channels, and inspect status. It relays messages from the server owner and current Administrator users, including attachments when Discord permits them.

## User preferences

_Populate as you build — explicit user instructions worth remembering across sessions._

## Gotchas

_Populate as you build — sharp edges, "always run X before Y" rules._

## Pointers

- See the `pnpm-workspace` skill for workspace structure, TypeScript setup, and package details
