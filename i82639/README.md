# Loyalty Sandbox BE — Backup (2026-06-08)

Full backup of the `loyalty-sandbox-be` server pulled to this machine.

- **Source host:** `loyalty-sandbox-be` (52.221.194.158, user `ubuntu`) — alias in `~/.ssh/config`
- **Date:** 2026-06-08
- **Total size:** 1.4G (556M data/config + 878M source)
- **Integrity:** every archive verified against `SHA256SUMS` after transfer (`sha256sum -c`)
- **Permissions:** this directory is `700`; secrets in `p1/` are `600`. Keep it that way.

> ⚠️ This backup contains **credentials and private keys** (`.env` files, `loyalty.pem`).
> Do not commit to git, do not copy to shared storage unencrypted.

---

## ⚠️ Critical facts (read before restoring)

1. **Live data lives under `/mnt/data/projects/` on the server, NOT `/var/www/projects/`.**
   Every running container's compose dir and bind mount points to `/mnt/data`.
   The `/var/www/projects` tree is a **stale older copy** (smaller, older) and was *not*
   used as the source — except item `07` (see below), which only exists there.

2. **The "main Postgres (port 15432)" and the "mobile Postgres volume" are the same
   running container** (`postgres:16`, DB `golang`, volume `loyalty-be-mobile_postgres`).
   The authoritative restore source is the logical dump `01_*`. The raw volume tar `02_*`
   is a supplementary hot copy.

3. **MongoDB and the NFT-indexer Postgres were captured as cold file copies**, not
   `mongodump`/`pg_dump` — their containers were stopped / not running at backup time,
   so copying a quiescent data dir is the consistent, safe choice.

4. **No TLS certificates were found inside the projects.** SSL is terminated elsewhere
   (or certs live outside these dirs). Track them down separately before a full rebuild.

5. **Restore credentials are inside `p1/08-10_configs.tgz`** (the `.env` files). This README
   intentionally does not hardcode passwords — read them from the extracted `.env`.

---

## Contents

### P0 — Business data (unrecoverable if lost)

| File | What | How it was made |
|------|------|-----------------|
| `p0/01_postgres_pg_dumpall.sql.gz` | Full Postgres cluster (live, port 15432) | `pg_dumpall` — logical, consistent |
| `p0/01_postgres_golang.dump` | DB `golang` only, custom format | `pg_dump -Fc` (use `pg_restore`) |
| `p0/02_vol_loyalty-be-mobile_postgres.tgz` | Raw `loyalty-be-mobile_postgres` volume | tar of `_data` (hot copy — prefer `01_*`) |
| `p0/03_mongodb_main.tgz` | MongoDB main (`be-eventeum-mongo`) | cold tar (container was stopped) |
| `p0/04_mongodb_noti.tgz` | MongoDB notification (`be-mongo-noti`) | cold tar (stopped) |
| `p0/05_vol_go-nft-indexer_postgres_nft.tgz` | NFT indexer Postgres volume | cold tar (no running container) |
| `p0/06_minio_images.tgz` | MinIO user uploads (live `/mnt/data`, 62M) | cold tar |
| `p0/07_legacy_db-loyalty_postgresql.tgz` | Orphan/legacy main PG data dir | cold tar (only copy, from `/var/www`, no container) |

### P1 — Config & secrets (needed to rebuild)

| File | What |
|------|------|
| `p1/08-10_configs.tgz` | All live `.env`, all `docker-compose*.y*ml`, and the full `cmd/nginx/` dir (nginx.conf + sites/*.conf). Paths preserved relative to `/`. |
| `p1/11_loyalty.pem` | Deploy / blockchain private key (`/home/ubuntu/loyalty.pem`) |

### P2 — Optional (transient)

| File | What |
|------|------|
| `p2/12_vol_loyalty-be-mobile_rabbitmq.tgz` | RabbitMQ data (queues usually re-creatable) |

### Source code — `source/` (878M)

All 9 projects are git repos (remotes on `git02.smartosc.com`). Several had **uncommitted
changes and feature branches with no upstream**, so source was backed up despite being on git.

Captured per repo (see `source/SOURCES.md` for the branch/HEAD/dirty table):
- `<repo>.bundle`            — `git bundle --all`: every branch, tag, and full history (incl. unpushed commits)
- `<repo>.uncommitted.patch` — `git diff HEAD` (staged+unstaged tracked changes); absent if clean
- `<repo>.untracked.tgz`     — untracked, non-gitignored files; absent if none

Bundles verified by test-clone (full history + all branches restored OK).

**Why not a raw file sync:** live `/mnt/data/projects` is **49G** — dominated by
`sw-indexer/data/` (46G blockchain index, regenerable) and `node_modules` (~1.3G).
Bundles capture the actual source + history in 878M.

Restore a repo:
```bash
git clone source/loyalty-be.bundle loyalty-be
cd loyalty-be && git checkout feat/tour-les-jous
git apply ../source/loyalty-be.uncommitted.patch       # if present
tar xzf ../source/loyalty-be.untracked.tgz             # if present
```

### Not included (intentional)
- **sw-indexer `data/`** (46G blockchain index) and all `node_modules` — regenerable.
- Redis caches, Kafka volume, container logs (~57G), Docker images/overlay2 — transient / reproducible.

---

## Restore notes

Inspect before restoring. List a tar without extracting:
```bash
tar tzf p0/03_mongodb_main.tgz | head
```

### Postgres (recommended — from logical dump)
```bash
# whole cluster (roles + all DBs)
gunzip -c p0/01_postgres_pg_dumpall.sql.gz | psql -h <host> -p 15432 -U postgres

# or just the golang DB
pg_restore -h <host> -p 15432 -U postgres -d golang --clean --if-exists p0/01_postgres_golang.dump
```

### Postgres / NFT-indexer / RabbitMQ (from raw volume tar)
Each tar contains a top-level `_data/` dir = the Docker volume contents.
```bash
docker volume create loyalty-be-mobile_postgres
tar xzf p0/02_vol_loyalty-be-mobile_postgres.tgz -C /var/lib/docker/volumes/loyalty-be-mobile_postgres
# (same pattern for 05_*_postgres_nft and 12_*_rabbitmq, into their respective volumes)
```

### MongoDB (cold copy → bind mount)
Each tar contains `mongodb/` (or `mongodb_noti/`) with a `data/` subdir.
```bash
# restore the data dir, then point the mongo container's bind mount at it
tar xzf p0/03_mongodb_main.tgz -C /mnt/data/projects/loyalty-be/db
tar xzf p0/04_mongodb_noti.tgz -C /mnt/data/projects/loyalty-be/db
docker start be-eventeum-mongo be-mongo-noti
```

### MinIO images
```bash
tar xzf p0/06_minio_images.tgz -C /mnt/data/projects/loyalty-be-admin/assets/public
```

### Configs / secrets
```bash
# extract relative to / (or to a scratch dir to inspect first)
mkdir -p /tmp/cfg && tar xzf p1/08-10_configs.tgz -C /tmp/cfg
```

---

## Verify this backup
```bash
sha256sum -c SHA256SUMS
```
