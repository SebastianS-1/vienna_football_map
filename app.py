import streamlit as st
from src.data_processing import (load_matches, get_upcoming_matches,
                                 prepare_matches_for_map)
import folium
from streamlit_folium import st_folium

st.title("Vienna Football Map")

st.write("Welcome to the Vienna Football Map!")

st.header("Upcoming Football Matches")

matches = load_matches()
upcoming_matches = get_upcoming_matches(matches)
map_matches = prepare_matches_for_map(upcoming_matches)
st.dataframe(
    upcoming_matches,
    column_config={
        "date": st.column_config.DateColumn(
            "Date",
            format="DD.MM.YYYY"
        )
    }
)

st.subheader("Football Matches in Vienna")

vienna_map = folium.Map(
    location=[48.2082, 16.3738],
    zoom_start=11
)
for index, match in map_matches.iterrows():
    folium.Marker(
        location=[match["latitude"], match["longitude"]],
         tooltip=folium.Tooltip(
        f"""
        <b>{match['home_team']} vs. {match['away_team']}</b><br>
        {match['stadium']}<br>
        {match['date'].strftime("%d.%m.%Y")}
        """
        ), 
        popup=folium.Popup(
    f"""
    <div style="
        width: 300px;
        font-family: Arial, sans-serif;
        line-height: 1.5;
    ">
        <h3 style="
            margin-top: 0;
            margin-bottom: 10px;
            color: #333333;
        ">
            {match['stadium']}
        </h3>

        <div style="
            font-size: 16px;
            font-weight: bold;
            margin-bottom: 10px;
        ">
            {match['home_team']} vs. {match['away_team']}
        </div>

        <div style="color: #555555;">
            <b>Date:</b> {match['date'].strftime("%d.%m.%Y")}<br>
            <b>Kickoff:</b> {match['kickoff'].strftime("%H:%M")}
        </div>
    </div>
    """,
    max_width=450
),
        icon=folium.Icon(color="red", icon="futbol", prefix="fa")
    ).add_to(vienna_map)
st_folium(vienna_map, width=700, height=500)

