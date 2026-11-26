[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/yogio1/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/yogio1/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

# news-image-20261125

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261125) ![entry](https://img.shields.io/badge/entry-1024x1024%20PNG-success) ![license](https://img.shields.io/badge/license-MIT-green)

Deterministic PIL collage summing up Wednesday **25 November 2026**'s world news, entered in [make.fun's news-image-20261125](https://make.fun/bounty/news-image-20261125) ($100 pool, top 50 win rates share).

**Top story:** World stocks tumble (MSCI −2.35%, Nasdaq −3%, Nvidia −8% gives back half the CEO-return rally) as Trump's Section 301 tariffs on 14 trading partners land and the AI rally fades. Plus Gaza meningitis surge, Poland's planned no-fly zone, Cartagena hostage rescue, the Iowa lead-azide detonation, Congo rebel pull-back and the Karachi building collapse.

## How it works
- `entry-src.py` — deterministic PIL collage (no network, no randomness), 4 vision critique rounds.
- `main.ts` — validates the PNG (signature, ≤1 MiB, 1024×1024 IHDR) and copies it to `/output/entry.png`.

```
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License
MIT
