# Defend Your Weirdest Food Combo in One Line

[![Competition](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![Rank](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/samidyt/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870-makefun/rank.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![Reward](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/samidyt/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870-makefun/reward.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)

Entry for the [make.fun bounty "Defend Your Weirdest Food Combo in One Line"](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870) — a single line, under 200 characters, defending a strange food pairing.

## The entry

> A few drops of soy sauce turn vanilla ice cream into salted caramel's older, wiser cousin — the salt sharpens the sweet, the umami gives plain vanilla a past.

158 characters, one line. The defense argues flavor logic, not just the pairing: salt sharpens sweet the way it does in salted caramel, and umami gives plain vanilla depth — the combo is salted caramel's older, wiser cousin.

## How it works

`main.py` holds the line as a constant, validates it against the bounty gate (UTF-8 text, 1–199 characters, not only whitespace, exactly one line), writes it to `/output/entry.txt`, re-reads the file to confirm the write is byte-exact, and prints the entry.

```sh
python3 main.py
```

No network, no secrets, no wallet — everything the entry needs is in this repo.

## License

MIT — see [LICENSE](LICENSE).
