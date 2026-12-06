# Your Job in 2027: The Sharpest Line

[![make.fun · u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/khaliefk/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/khaliefk/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)

[View the bounty on make.fun](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)

One line about what AI does to a job by 2027. The bounty gate takes a single line of 1 to 140 characters, and a judge compares the lines two at a time for a specific job, a detail from inside that work, and a hit that lands on first read.

## The entry

> By 2027 on-call engineers will get paged at 3am for outages caused by AI fixes that already marked the ticket resolved.

The line is 119 characters. Auto-remediation already closes tickets on its own in plenty of shops, and the pager still finds a human when the fix turns into the outage.

## How it works

`main.py` holds nine candidate lines and checks each one before writing anything: the text has to be non-empty, one line, one sentence, and between 1 and 140 characters. The chosen line goes to `/output/entry.txt`, with `./entry.txt` as the fallback when `/output` cannot be used. The program uses only the Python standard library and reads no clock, no randomness, and no network, so repeated runs write the same bytes.

## Run

```sh
python3 main.py
```
