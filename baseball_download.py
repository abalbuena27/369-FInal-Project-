import pandas as pd
from pybaseball import statcast, cache
import os
from datetime import datetime, timedelta

cache.enable()
filename = "statcast_data.csv"
years = [2015, 2016, 2017, 2018, 2019, 2021, 2022, 2023, 2024, 2025]
teams = ['AZ', 'ATL', 'BAL', 'BOS', 'CHC', 'CWS', 'CIN', 'CLE', 'COL', 'DET',
        'HOU', 'KC', 'LAA', 'LAD', 'MIA', 'MIL', 'MIN', 'NYM', 'NYY', 'OAK',
        'PHI', 'PIT', 'SD', 'SF', 'SEA', 'STL', 'TB', 'TEX', 'TOR', 'WSH']

def download_maximum_data():
    for year in years:
        current_date = datetime(year, 4, 1)
        end_date = datetime(year, 10, 5)
        
        while current_date <= end_date:
            date_str = current_date.strftime('%Y-%m-%d')
            
            for team in teams:
                try:
                    data = statcast(start_dt = date_str, end_dt = date_str, team = team)
                    
                    if not data.empty:
                        file_exists = os.path.isfile(filename)
                        data.to_csv(filename, mode='a', index=False, header=not file_exists)
                except Exception as e:
                    continue 
            
            if os.path.exists(filename):
                current_size = os.path.getsize(filename) / (1024**3)
                print(f"Finished {date_str} | Total File Size: {current_size:.2f} GB")
            
            current_date += timedelta(days=1)

download_maximum_data()