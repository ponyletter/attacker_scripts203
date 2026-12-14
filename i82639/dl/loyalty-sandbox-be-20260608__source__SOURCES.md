# Source code backup — loyalty-sandbox-be — 2026-06-08

Each repo captured as:
- `<repo>.bundle`            git bundle --all (every branch + tag + full history, incl. unpushed)
- `<repo>.uncommitted.patch` git diff HEAD (staged+unstaged tracked changes) — empty if clean
- `<repo>.untracked.tgz`     untracked non-ignored files — absent if none

Restore: `git clone <repo>.bundle <dir>` → `git checkout <branch>` →
         `git apply <repo>.uncommitted.patch` → extract untracked tgz.

| Repo | Branch | HEAD | Dirty | Origin |
|------|--------|------|-------|--------|
| explorer | main | d35111d | 4 | https://git02.smartosc.com/smart-wallet/smart-loyalty/explorer.git |
| go-nft-indexer | sandbox | 0dc69b4 | 2 | https://git02.smartosc.com/smart-wallet/smart-loyalty/go-nft-indexer.git |
| loyalty-be-admin | staging | 9f682f7 | 0 | https://git02.smartosc.com/smart-wallet/smart-loyalty/loyalty-be-admin.git |
| loyalty-be-mobile | feat/tour-les-jous | b42c197b | 5 | https://git02.smartosc.com/smart-wallet/smart-loyalty/loyalty-be-mobile.git |
| loyalty-be-vendor | feat/tour-les-jous | acaa440 | 6 | https://git02.smartosc.com/smart-wallet/smart-loyalty/loyalty-be-vendor.git |
| loyalty-be | feat/tour-les-jous | 105ad835 | 14 | https://git02.smartosc.com/smart-wallet/smart-loyalty/loyalty-be.git |
| loyalty-proxy-rpc | master | e01f626 | 0 | https://git02.smartosc.com/cuonglv/loyalty-proxy-rpc.git |
| shopify-be-app | staging | 6a930fa | 2 | https://git02.smartosc.com/smart-wallet/smart-loyalty/shopify-be-app.git |
| sw-indexer | feat/smart-loyalty-v1.0.1 | ab5b93c | 4 | https://git02.smartosc.com/smart-wallet/sw-indexer.git |
