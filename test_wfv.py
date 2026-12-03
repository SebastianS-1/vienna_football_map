from src.wfv_data import (get_round_matches, get_all_matches, 
prepare_wfv_matches, get_round_url, get_round_data)
import requests

matches = get_all_matches()
df = prepare_wfv_matches(matches)

print("Anzahl Spiele:", len(df))
print(df.tail())