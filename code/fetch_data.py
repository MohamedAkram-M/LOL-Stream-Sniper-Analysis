import requests
import csv
import time
import os
from dotenv import load_dotenv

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


# Yes this needed cause the we get puuid from api calls, we need puuid for matchv5
