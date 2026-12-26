# FloodWatch design

## Goal

Keep a long-term history of Nova Scotia water levels, and send an email
when a level rises unusually fast or when data stops arriving.

## Data source

Real-time hydrometric CSV files from Environment and Climate Change Canada.

- Hourly file: last 2 full days plus today
- Daily file: last 30 full days plus today

## Clean table

| Column | Meaning |
|---|---|
| station_id | Station identifier |
| reading_time | When the water was measured, in UTC |
| level_m | Water level in metres, can be empty |
| flow_cms | Flow in cubic metres per second, can be empty |
| fetched_at | When we downloaded the file, in UTC |

One row per station_id + reading_time.

## Late and corrected readings

The same reading arrives many times because files overlap. If there are
several versions, keep the one with the newest fetched_at.

| fetched_at | reading_time | level_m | Result |
|---|---|---|---|
| 10:15 | 10:00 | 1.20 | replaced |
| 12:15 | 10:00 | 1.35 | kept |

## What can fail

| Problem | Plan |
|---|---|
| Feed is down | Alarm after 3 hours without new data |
| Compactor has a bug | Rebuild clean data from the raw files |
| Same job runs twice | Same result, no duplicate rows |
| Cost grows | Budget alerts and an Athena scan limit |

## Permissions

- Collector: can only write to the raw bucket
- Compactor: can read raw, and read and write clean

## Not in scope

Official flood warnings.
