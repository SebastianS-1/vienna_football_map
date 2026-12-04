import requests
from datetime import datetime
from zoneinfo import ZoneInfo
import pandas as pd

def get_round_url(round_number):
    base_url = (
        "https://wfv.at/proxy/wfv3/"
        "1654134551237612083_spielbetrieb_spielplan_231940_"
    )

    proxy_url = (
        "http://portale-datenservice:8080/datenservice/rest/oefb/"
        "spielbetrieb/spielplanBewerbByPublicUid/231940"
    )

    return (
        f"{base_url}{round_number}.json"
        f"?proxyUrl={requests.utils.quote(proxy_url + ';runde=' + str(round_number), safe='')}"
    )

def get_round_data(round_number):
    url = get_round_url(round_number)

    response = requests.get(url)
    response.raise_for_status()

    return response.json()


def get_round_matches(round_number):
    data = get_round_data(round_number)

    matches = data["ergebnisse"] + data["spiele"]

    return matches

def get_rounds():
    data = get_round_data(1)
    return data["runden"]

def get_all_matches():
    all_matches = []

    for round_info in get_rounds():
        round_number = round_info["runde"]
        matches = get_round_matches(round_number)
        all_matches.extend(matches)

    return all_matches

def prepare_wfv_matches(matches):
    prepared_matches = []

    for match in matches:
        kickoff = datetime.fromtimestamp(
            match["anstoss"] / 1000,
            tz=ZoneInfo("Europe/Vienna")
        )

        prepared_matches.append({
            "date": kickoff.date(),
            "kickoff": kickoff.time(),
            "home_team": match["heimMannschaft"],
            "away_team": match["gastMannschaft"],
            "league": match["bewerb"],
            "stadium": match["spielortBezeichnung"],
            "city": match["spielortStadt"],
            "latitude": None,
            "longitude": None,
            "status": match["status"]
        })

    prep_matches = pd.DataFrame(prepared_matches)
    prep_matches["date"] = pd.to_datetime(prep_matches["date"])
    coord_frame = pd.read_csv('data/wiener_stadtliga_stadiums.csv')
    prep_matches = prep_matches.drop(columns=["latitude", "longitude"]).merge(
    coord_frame[["stadium", "latitude", "longitude"]],
    on="stadium",
    how="left"
)

    return prep_matches

