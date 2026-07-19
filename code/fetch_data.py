"""
fetch_data.py

Pulls match history + rank tier for each streamer in data/streamers.csv
using the Riot API (aiohttp), and writes results to data/matches.csv
and data/ranks.csv.

Endpoints you'll need:
  - match-v5 (by-puuid/ids)  -> https://{continent}.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids
  - match-v5 (match detail)  -> https://{continent}.api.riotgames.com/lol/match/v5/matches/{match_id}
  - league-v4 (by-puuid)     -> https://{region}.api.riotgames.com/lol/league/v4/entries/by-puuid/{puuid}

Remember: continent (americas/europe/asia) routes match-v5,
region (na1/euw1/kr) routes league-v4.

Usage:
    export RIOT_API_KEY="RGAPI-xxxx"
    python fetch_data.py
"""

import asyncio
import csv
import os
from pathlib import Path

import aiohttp

API_KEY = os.environ.get("RIOT_API_KEY")
if not API_KEY:
    raise RuntimeError("Set the RIOT_API_KEY environment variable before running.")

DATA_DIR = Path(__file__).parent.parent / "data"
STREAMERS_CSV = DATA_DIR / "streamers.csv"
MATCHES_CSV = DATA_DIR / "matches.csv"
RANKS_CSV = DATA_DIR / "ranks.csv"

MATCHES_PER_STREAMER = 100

# Personal API key limits: 20 req/sec, 100 req/2min.
# Use an asyncio.Semaphore to cap concurrent requests, and handle
# 429 responses by reading the Retry-After header and backing off.
CONCURRENT_REQUESTS = 15
semaphore = asyncio.Semaphore(CONCURRENT_REQUESTS)


async def safe_get(session: aiohttp.ClientSession, url: str) -> dict | None:
    """GET a Riot API URL with semaphore throttling + 429 backoff."""
    # TODO
    raise NotImplementedError


async def get_match_ids(session, continent: str, puuid: str, count: int) -> list[str]:
    # TODO
    raise NotImplementedError


async def get_match_detail(session, continent: str, match_id: str) -> dict | None:
    # TODO
    raise NotImplementedError


async def get_rank(session, region: str, puuid: str) -> list[dict]:
    # TODO
    raise NotImplementedError


async def process_streamer(session, streamer: dict, matches_writer, ranks_writer):
    """
    For one streamer row from streamers.csv:
      1. fetch rank entries -> write to ranks_writer
      2. fetch match ids -> fetch match details concurrently
      3. for each match, write one row per participant to matches_writer
    """
    # TODO
    raise NotImplementedError


async def main():
    with open(STREAMERS_CSV, newline="", encoding="utf-8") as f:
        streamers = list(csv.DictReader(f))

    print(f"Loaded {len(streamers)} streamers from {STREAMERS_CSV}")

    with open(MATCHES_CSV, "w", newline="", encoding="utf-8") as mf, \
         open(RANKS_CSV, "w", newline="", encoding="utf-8") as rf:

        matches_writer = csv.DictWriter(mf, fieldnames=[
            "streamer_name", "streamer_puuid", "match_id", "game_creation",
            "participant_puuid", "participant_riot_id", "team_id", "win", "champion",
        ])
        matches_writer.writeheader()

        ranks_writer = csv.DictWriter(rf, fieldnames=[
            "streamer_name", "puuid", "queue_type", "tier", "rank",
            "league_points", "wins", "losses",
        ])
        ranks_writer.writeheader()

        async with aiohttp.ClientSession() as session:
            for streamer in streamers:
                await process_streamer(session, streamer, matches_writer, ranks_writer)

    print(f"\nDone. Wrote {MATCHES_CSV} and {RANKS_CSV}")


if __name__ == "__main__":
    asyncio.run(main())
