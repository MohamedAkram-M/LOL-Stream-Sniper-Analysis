import fetch_data as fetch
import csv
import asyncio

# fetch.add_streamer([{"name": "aly", "game_name": "00Cactus", "tag_line": "WLR", "continent": "europe"}])

with open("data/all_matches/Baus_matches.csv", "r") as file:
    reader = csv.DictReader(file)
    matches = list(reader)



# fetch.get_all_matchs(streamers=streamers)

async def main():
    # streamer = {"name": "aly", "game_name": "00Cactus", "tag_line": "WLR", "continent": "europe", "puuid": "JbIH7IMDtQ0qbS6dncGVKinrxMb3hEGpWQ7BbxQ2w6FXz7gfs-4jJcx48joSpAddCctCHNUEkul1Sg"}
    # matches = [{"match_id": "EUW1_7926528503"}]
    # await fetch.get_soloq_matches(streamer=streamer, matches=matches)

    with open("data/streamers.csv", "r") as file:
        reader = csv.DictReader(file)
        streamers = list(reader)

    for streamer in streamers:
        with open(f"data/all_matches/{streamer['name']}_matches.csv", "r") as file:
            reader = csv.DictReader(file)
            matches = list(reader)
            await fetch.get_soloq_matches(streamer=streamer, matches=matches)

asyncio.run(main())
