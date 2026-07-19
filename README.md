# LoL Stream Sniper Analysis

Do Twitch streamers face the same League of Legends opponents more often than random matchmaking would predict?

## Structure

```
data/
  streamers.csv       # manually curated streamer list (name, riot id, puuid, region)
  matches.csv          # generated: match participants per streamer's recent games
  ranks.csv             # generated: current rank tier per streamer
code/
  fetch_data.py         # aiohttp pipeline: pulls match history + rank via Riot API
  analysis.py            # (added once the recurrence methodology is finalized in the notebook)
notebooks/
  exploration.ipynb      # exploring match history, building the recurrence metric
visualizations/
  # Power BI dashboard / exported charts go here
```

## Setup

```
pip install -r requirements.txt
export RIOT_API_KEY="RGAPI-xxxx"
python code/fetch_data.py
```

## Status

- [x] Streamer list (21/50 collected)
- [x] Fetch pipeline (matches + ranks)
- [ ] Opponent recurrence metric
- [ ] Expected-vs-observed baseline
- [ ] Power BI dashboard
