# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/yuzhou220913-spec/json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/yuzhou220913-spec/json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the [make.fun](https://make.fun) bounty
[JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

## The entry

A Node.js 22 standard-library program: first record per id wins, survivors sorted by ascending numeric id, every field preserved.

## Run

```sh
python3 -P -s main.py
```

## Why this entry

One Map pass for first-wins dedupe, one numeric sort; correct on duplicates, negatives, and empty input.
