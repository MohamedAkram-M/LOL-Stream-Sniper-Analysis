import requests
import csv
import time
import os
from dotenv import load_dotenv
import aiohttp
import asyncio
from pprint import pprint

load_dotenv()
TOKEN = os.getenv("RIOT_TOKEN")

headers = {"X-Riot-Token": TOKEN}


def add_streamer(  # Fetches and adds streamer but whatever the fuh
    streamers: list,
):  # Takes list of dicts this formate -> {"name": "aly", "game_name": "00Cactus", "tag_line": "WLR", "continent": "europe"}
    for streamer in streamers:
        r = requests.get(
            f"https://{streamer["continent"]}.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{streamer["game_name"]}/{streamer["tag_line"]}",
            headers=headers,
        )
        puuid = r.json()["puuid"]  # This adds puuid
        time.sleep(1.3)

        r = requests.get(
            f"https://{streamer["continent"]}.api.riotgames.com/riot/account/v1/region/by-game/lol/by-puuid/{puuid}",
            headers=headers,
        )
        region = r.json()[
            "region"
        ]  # This region. There are two types region and continent yes
        time.sleep(1.3)

        with open("data/streamers.csv", "a", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "name",
                    "game_name",
                    "tag_line",
                    "puuid",
                    "continent",
                    "region",
                ],
            )
            writer.writerow(
                {
                    "name": streamer["name"],
                    "game_name": streamer["game_name"],
                    "tag_line": streamer["tag_line"],
                    "puuid": puuid,
                    "continent": streamer["continent"],
                    "region": region,
                }
            )
            print(f"+ Added {streamer["name"]}")


def get_all_matchs(streamers: list):
    for streamer in streamers:
        with open(
            f"data/all_matches/{streamer['name']}_matches.csv", "w", newline=""
        ) as file:
            writer = csv.DictWriter(file, fieldnames=["match_id"])
            writer.writeheader()

            r = requests.get(
                f"https://{streamer['continent']}.api.riotgames.com/lol/match/v5/matches/by-puuid/{streamer['puuid']}/ids?start=0&count=100",
                headers=headers,
            )
            matches = r.json()

            for match in matches:
                writer.writerow({"match_id": match})


async def get_match_details(session, match_id: str, continent: str, sem: asyncio.Semaphore):
    async with sem:
        url = f"https://{continent}.api.riotgames.com/lol/match/v5/matches/{match_id}"
        async with session.get(url, headers=headers) as r:
            print(f"[{r.status}] {match_id}")

            #Claude did the error handling
            if r.status == 429: 
                retry_after = int(r.headers.get("Retry-After", 5))
                print(f"  -> rate limited, sleeping {retry_after}s")
                await asyncio.sleep(retry_after)
                return await get_match_details(session, match_id, continent, sem)

            if r.status != 200:
                print(f"  -> bad response, skipping {match_id}")
                return None

            data = await r.json()

        await asyncio.sleep(1.2) 
        return data

async def get_match_details(session, match_id: str, continent: str, sem: asyncio.Semaphore):
    async with sem:
        url = f"https://{continent}.api.riotgames.com/lol/match/v5/matches/{match_id}"
        async with session.get(url, headers=headers) as r:
            print(f"[{r.status}] {match_id}")

            #Claude did the error handling
            if r.status == 429: 
                retry_after = int(r.headers.get("Retry-After", 5))
                print(f"  -> rate limited, sleeping {retry_after}s")
                await asyncio.sleep(retry_after)
                return await get_match_details(session, match_id, continent, sem)

            if r.status != 200:
                print(f"  -> bad response, skipping {match_id}")
                return None

            data = await r.json()

        await asyncio.sleep(1.2) 
        return data


async def get_soloq_matches(streamer: dict, matches: list):
    sem = asyncio.Semaphore(1) 
    async with aiohttp.ClientSession() as session:
        coros = [get_match_details(session=session, match_id=match['match_id'], continent=streamer['continent'], sem=sem) for match in matches]
        all_matches_detail = await asyncio.gather(*coros)

        soloq_matches_details = [details for details in all_matches_detail if details.get("info", {}).get("queueId") == 420]

        try:
            with open(f"data/played_with/{streamer['name']}_played_with.csv", "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=["player_name", "player_tag", "player_level", "puuid", "game_id"])
                writer.writeheader()
                for match in soloq_matches_details:
                    for participant in match["info"]["participants"]:
                        if participant["puuid"] == streamer["puuid"]:
                            continue  # skip the streamer themselves

                        writer.writerow({
                            "player_name": participant["riotIdGameName"],
                            "player_tag": participant["riotIdTagline"],
                            "player_level": participant["summonerLevel"],
                            "puuid": participant["puuid"],
                            "game_id": match["metadata"]["matchId"],
                        })
        except UnicodeEncodeError:
            pass


         


    

# Yes this needed cause the we get puuid from api calls, we need puuid for matchv5
