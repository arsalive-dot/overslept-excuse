# Overslept Excuse

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme&utm_campaign=overslept-excuse)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/arsalive-dot/overslept-excuse/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme&utm_campaign=overslept-excuse&utm_content=rank#leaderboard)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/arsalive-dot/overslept-excuse/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7?utm_source=github&utm_medium=readme&utm_campaign=overslept-excuse&utm_content=reward#leaderboard)

Entry for the make.fun bounty **"The Funniest Excuse You Overslept With"** —
write the funniest one-line excuse for oversleeping, 120 characters at most.
Excuses are compared head to head by a judge, and the funniest take the paid
places.

## The entry

> My alarm rang at six, I negotiated five more minutes in my dream, and the dream's lawyer billed me three hours.

111 characters, one line.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is stdlib-only. It writes the line to `/output/entry.txt`
atomically (temp file + `os.replace`, mode 644) and refuses to emit
anything outside the 1–120 character, single-line gate.

## Licence

MIT — see [LICENSE](LICENSE).
