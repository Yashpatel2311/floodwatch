# FloodWatch

A serverless AWS pipeline that collects river and lake water levels
for Nova Scotia and keeps the history.

## Problem

The government feed only keeps the last 30 days, and readings can be
corrected later. FloodWatch saves every reading and keeps the latest
correction.

## Planned flow

1. Collector (Lambda) fetches the feed every 15 minutes
2. Original files are stored in S3 and never changed
3. Compactor (Lambda) removes duplicates every hour
4. Clean data is saved as Parquet and queried with Athena
5. Email alerts for fast rises and missing data

## Status

In progress. Planned: live station map.

## Disclaimer

This is a learning project, not a flood warning system.
