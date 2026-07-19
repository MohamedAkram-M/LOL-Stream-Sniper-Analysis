# 🎮 LoL Stream Sniper Analysis

A data-driven investigation into whether some League of Legends streamers are repeatedly matched against the same players more often than random matchmaking would suggest.

## 🔎 What this project asks

Do “stream snipers” exist in League of Legends? In other words, are certain streamers more likely to encounter the same opponents repeatedly across their recent games?

This project collects match history and rank data for selected streamers, then analyzes whether their opponents appear with unusual frequency compared to a baseline expectation.

## ✨ Why it matters

League matchmaking is complex, but recurring patterns can reveal:

- whether certain players are consistently appearing against specific streamers
- whether the phenomenon is real or just a byproduct of rank and region clustering
- how often these repeat encounters happen in practice

## 🧠 What the project does

- gathers streamer metadata from a curated list
- pulls recent match history and current rank information through the Riot API
- builds a recurrence-style analysis to measure repeated opponents
- prepares the groundwork for dashboards and deeper statistical exploration

## 🗂️ Project structure

```text
data/
  streamers.csv       # curated list of streamers and their Riot identifiers
  matches.csv          # generated match participant data
  ranks.csv            # generated current rank information
code/
  fetch_data.py        # data collection pipeline for matches and ranks
notebooks/
  exploration.ipynb    # analysis notebook for experimentation and metrics
visualizations/
  # dashboard exports and charts will live here
```

## 🚀 Quick start

1. Install the Python dependencies

```bash
pip install -r requirements.txt
```

2. Set your Riot API key

```bash
export RIOT_API_KEY="RGAPI-xxxx"
```

3. Run the data collection script

```bash
python code/fetch_data.py
```

## 📈 Analysis focus

The main question is simple:

> Are streamers facing the same opponents more often than expected, or is the pattern mostly explained by normal matchmaking behavior?

Potential outputs include:

- repeat-opponent frequency by streamer
- opponent recurrence metrics over time
- rank-based comparisons and visual summaries
- an interactive dashboard for exploration

## ✅ Current status

- [x] Streamer list and project structure
- [x] Data fetch pipeline foundation
- [ ] Recurrence metric implementation
- [ ] Baseline comparison analysis
- [ ] Visualization dashboard

## 🌟 Vision

This repository is a starting point for turning League of Legends match data into an engaging, evidence-based story about repeat encounters, streamer behavior, and matchmaking patterns.
