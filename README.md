# sleep.exe has stopped working

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/tryaomembe-source/error-akun2/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/tryaomembe-source/error-akun2/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

This is my entry for the "Funniest Error Message for Real Life Wins" bounty:
a single sentence, formatted like a crash dialog, about the most reliable
software failure in human life — sleep, at 3:12 in the morning, taken down
by your own brain helpfully reopening every embarrassing memory it has
archived since 2009.

The comedy, such as it is, comes from treating insomnia with the full
bureaucratic seriousness of a kernel log. Real error messages are precise
about times and counts, so this one is too: not "the middle of the night"
but 3:12 a.m., not "lots of memories" but 4,096 of them, a suspiciously
round power of two. And where a genuine dialog would offer a remediation —
retry, ignore, abort — this one just informs you that the close button was
decorative all along, which anyone who has lain awake rehearsing a
conversation from sixteen years ago will recognise as accurate reporting.

Running `python3 main.py` writes the line to `entry.txt` in the directory
named by `MAKEFUN_OUTPUT_DIR` (default `/output`) and prints it with its
character count, so the 180-character gate is easy to verify by eye.

A note on the rejects, since the drafting was half the fun: a 418 teapot
error about adulthood ("there is no admin above you to escalate to") was
funny but leaned on a borrowed HTTP joke; a motivation timeout counting
214 consecutive "tomorrows" since January was painfully relatable but
crowded territory; and a 404 for the name of someone you just waved back
at had a great rollback punchline attached to the most predictable error
code in existence. The sleep crash beat them all because its shape — code,
process, timestamp, cause, useless remedy — is the shape of every real
crash report ever filed, just pointed at the one machine nobody can reboot
on demand.
