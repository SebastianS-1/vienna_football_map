import streamlit as st
from src.data_processing import (load_matches, get_upcoming_matches,
                                 get_league_matches, 
                                 get_team_matches,
                                 prepare_matches_for_map)
from src.wfv_data import prepare_wfv_matches, get_all_matches
import folium
from streamlit_folium import st_folium
from datetime import date 

st.title('Vienna Football Map')

st.write('Welcome to the Vienna Football Map!')

st.header('Upcoming Football Matches')

@st.cache_data(ttl=3600)
def load_wfv_matches():
    df = get_all_matches()
    return prepare_wfv_matches(df)


matches = load_wfv_matches()
#League-Filter
leagues= matches['league'].unique()
selected_league = st.selectbox(
    "Select a league:",
    ["All leagues"] + list(leagues)
)
if selected_league == "All leagues":
    league_matches = matches.copy()
else:
    league_matches = get_league_matches(matches, selected_league)
#Date-Filter
if "date_range" not in st.session_state:
    st.session_state["date_range"] = (
        matches["date"].min().date(),
        matches["date"].max().date()
    )

def select_today():
    today = date.today()
    st.session_state["date_range"] = (today, today)

col1, col2 = st.columns([3, 1], vertical_alignment='bottom')

with col1:
    date_range = st.date_input(
        "Select date range:",
        key="date_range"
    )

with col2:
    st.button("Today", on_click=select_today)
if len(date_range) == 2:
    start_date, end_date = date_range

    league_matches = league_matches[
        (league_matches["date"].dt.date >= start_date) &
        (league_matches["date"].dt.date <= end_date)
    ]
#Team-Filter
teams = sorted(
    set(league_matches["home_team"].unique()) |
    set(league_matches["away_team"].unique())
)
selected_team = st.selectbox(
    "Select a team:",
    ["All teams"] + teams
)
if selected_team != "All teams":
    league_matches = get_team_matches(
        league_matches,
        selected_team
    )
#upcoming_matches = get_upcoming_matches(league_matches,30)
map_matches = prepare_matches_for_map(league_matches)
st.dataframe(
    league_matches,
    column_config={
        'date': st.column_config.DateColumn(
            'Date',
            format='DD.MM.YYYY'
        )
    }
)

st.subheader('Football Matches in Vienna')

vienna_map = folium.Map(
    location=[48.2082, 16.3738],
    zoom_start=11
)
#st.write(map_matches.groupby('stadium').size().reset_index(name='number_of_matches'))
for stadium, matches_at_stadium in map_matches.groupby('stadium'):

    # Koordinaten des Stadions
    latitude = matches_at_stadium.iloc[0]['latitude']
    longitude = matches_at_stadium.iloc[0]['longitude']

    # Informationen zu den Spielen
    match_info = ""

    for index, match in matches_at_stadium.iterrows():
        match_info += f"""
            {match['home_team']} vs. {match['away_team']}<br>
            {match['date'].strftime("%d.%m.%Y")}<br>
            Kickoff: {match['kickoff'].strftime("%H:%M")}<br><br>
        """

    # Marker erstellen
    folium.Marker(
        location=[latitude, longitude],
        tooltip=stadium,
        popup=folium.Popup(
            f"""
            <div style="width: 300px; font-family: Arial, sans-serif;">
                <h3>{stadium}</h3>
                {match_info}
            </div>
            """,
            max_width=450
        ),
        icon=folium.Icon(color="red", icon="futbol", prefix="fa")
    ).add_to(vienna_map)
st_folium(vienna_map, width=700, height=500)

