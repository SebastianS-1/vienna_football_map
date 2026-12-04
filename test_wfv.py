from src.wfv_data import (get_round_matches, get_all_matches, 
prepare_wfv_matches, get_round_url, get_round_data)
import requests
import pandas as pd

matches = get_all_matches()
df = prepare_wfv_matches(matches)
print(df.head())

""" stadiums = (
    df[["stadium", "city"]]
    .drop_duplicates()
    .sort_values("stadium")
)

print("Anzahl unterschiedlicher Spielorte:", len(stadiums))
print(stadiums.to_string(index=False)) """

""" from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

geolocator = Nominatim(user_agent="vienna_football_map") """
""""
geocode = RateLimiter(
    geolocator.geocode,
    min_delay_seconds=1
)

stadiums = (
    df[["stadium", "city"]]
    .drop_duplicates()
    .sort_values("stadium")
)

results = []

for _, row in stadiums.iterrows():
    query = f"{row['stadium']}, {row['city']}, Österreich"

    location = geocode(query)

    if location:
        results.append({
            "stadium": row["stadium"],
            "city": row["city"],
            "latitude": location.latitude,
            "longitude": location.longitude,
            "address": location.address
        })
    else:
        results.append({
            "stadium": row["stadium"],
            "city": row["city"],
            "latitude": None,
            "longitude": None,
            "address": None
        })

stadium_coordinates = pd.DataFrame(results)

print(stadium_coordinates.to_string(index=False)) """
