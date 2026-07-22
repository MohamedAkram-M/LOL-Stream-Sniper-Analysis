import fetch_data as fetch
import csv

# fetch.add_streamer([{"name": "aly", "game_name": "00Cactus", "tag_line": "WLR", "continent": "europe"}])

with open("data/streamers.csv", "r") as file:
    reader = csv.DictReader(file)
    streamers = list(reader)

fetch.get_all_matchs(streamers=streamers)
