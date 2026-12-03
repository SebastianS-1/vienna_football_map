import requests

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


url = get_round_url(3)

response = requests.get(url)

print(response.status_code)
print(response.json().keys())

data = response.json()

print("\nAnzahl Spiele:", len(data["ergebnisse"]))

print("\nBeispielspiel:")
print(data["ergebnisse"][0])

from datetime import datetime
from zoneinfo import ZoneInfo

data = response.json()
match = data["ergebnisse"][0]

kickoff = datetime.fromtimestamp(
    match["anstoss"] / 1000,
    tz=ZoneInfo("Europe/Vienna")
)

print("Datum:", kickoff.date())
print("Anstoß:", kickoff.strftime("%H:%M"))