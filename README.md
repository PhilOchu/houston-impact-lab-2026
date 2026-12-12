# Houston Impact Lab | Montgomery County Food Bank

December 12, 2026 · Team forming · Candidate for [Problem 3, partner ordering](https://github.com/Houston-Claude-Community/impact-labs-december-2026/blob/main/problems/3-partner-ordering.md)

## Before the Truck

Help the Programs Facilitator tell a pantry what changed before a pickup or delivery. A volunteer planning around five cases of flour needs to know when all five are removed.

## Try the sample

Use Python 3.9+ and the [invented order lines](https://github.com/Houston-Claude-Community/impact-labs-december-2026/blob/main/data/p3_order_lines.csv). Download the raw CSV and run this from the project directory.

    python preview.py p3_order_lines.csv SO900286

Omit the order number to review all flagged orders. Look for the missing flour and two lines that need a warehouse check. The rice and yogurt each show one case ordered and one picked despite a reduction flag.

## What works today

The local script groups reductions, removals and shortages by order. It compares ordered cases with picked counts, falling back to released counts when picking is blank. It flags unclear counts for review. The sample covers historical orders. Notification history is unknown.

## Proposed demo

Give Claude only the verified changes for one order to draft a short pantry update. Keep unresolved lines on a separate staff checklist. Staff check the draft and decide what to send. Claude drafting and the review screen are still planned. Nothing sends messages or writes to Primarius.

## Handoff

Confirm with the Programs Facilitator when an export is available before pickup or dispatch and how staff verify changes. Next, test the workflow on a released order before picking. Use invented data only. Keep private notes, recordings, credentials and real records outside this repo.
