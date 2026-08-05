import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.express as px
from PIL import Image
import random
from data_directory import Batters, Bowlers #dictionary of player name and file path
from BattingSpecific import DismissalsByBowlerType, DismissalsType #bowler type that and wicked type
from SpecificBowl import RightHand_LeftHand_Wkts #analyzes a bowler’s performance by counting how many right-handed and left-handed batters they’ve dismissed
from battingagainstPak import BowlerDismissalTypeHome, BowlerDismissalTypePakistan ##Thess function analyzes how a player was dismissed outside and in Pakistan in matches against Pakistan

# CSVs
Overview = pd.read_csv( #name , age , team , Total Test Played , Role , Batting Style , Bowling Style
    r"C:\Users\HAMMAD\Desktop\PF f\Overview.csv",
    encoding="ISO-8859-1",
)
BasicBat = pd.read_csv( #Name, ID , Career Runs, Average, Highest Score, Team against High Score, Strike Rate ,Hundreds, Total Fours, Total Sixes

    r"C:\Users\HAMMAD\Desktop\PF f\basic batting stats.csv",
    encoding="ISO-8859-1",
)
BasicBowl = pd.read_csv( #Player ID, Player Name , - Total Wickets, Runs Conceded, Economy, SR (Strike Rate), AVG (Average)
    r"C:\Users\HAMMAD\Desktop\PF f\basic bowling stats.csv",
    encoding="ISO-8859-1",
)

SpecificBat = pd.read_csv( # Outside and in pak -> Career Runs, Average, Highest Score, Team against High Score, Strike Rate ,Hundreds, Total Fours, Total Sixes
    r"C:\Users\HAMMAD\Desktop\PF f\specific batting stats.csv",
    encoding="ISO-8859-1",
)

SpecificBowl = pd.read_csv( # Outside and in pak -> Total Wickets, Runs Conceded, Economy, SR (Strike Rate), AVG (Average)
    r"C:\Users\HAMMAD\Desktop\PF f\bowling specific csv.csv",
    encoding="ISO-8859-1",
)

BattingPak = pd.read_csv( #Deep dive into player performance vs Pakistan
    r"C:\Users\HAMMAD\Desktop\PF f\bat against pak.csv",
    encoding="ISO-8859-1",
)


# Add this near the top
st.markdown( #appearance of your Streamlit app using
    """
<style>
/* Hide Streamlit header */
header {visibility: hidden;}

/* Main area background */
[data-testid="stAppViewContainer"] {
    background-color:  !important;
}

/* Force all text in main content to orange */
[data-testid="stMain"] * {
    color: #e8910e;  /* orange */
}
</style>
""",
    unsafe_allow_html=True,
)

colortext = { #dictionary with text colour for team
    "Sri Lanka": "#0B60AD",
    "Bangladesh": "#006A4E",
    "England": "#f78185",
    "New Zealand": "#FFFFFF",
    "West Indies": "#650000",
}

bordercolor = { #dictionary with boarder colour for team
    "Sri Lanka": "#FFD700",
    "New Zealand": "#385482",
    "Bangladesh": "#A52A2A",
    "England": "#5981BE",
    "West Indies": "#00CED1",
}

colorset = ["#0328f7", "#f7039a", "#ea7108", "#61cb0b", "#e2b500", "#ff0000", "#005924"]# another color set hex color codes 

def Intro(Playername):
    rowOverview = Overview[Overview["Player Name"] == Playername.lower()]
    row_list = rowOverview.values.tolist()[0]
    
    bgcolour = colortext[choice] #Displays a styled player introduction box with basic info and an image.
    if row_list[5] == "Batter":
        if "_" in row_list[6]:
            row_list[6] = row_list[6].replace("_", " ")
        text = f"{row_list[1].title()} plays for {row_list[3]} and has played {int(row_list[4])} test matches. As of 2025, he is {int(row_list[2])} years old. He is a {row_list[6]} batter"
    elif row_list[5] == "All Arounder":
        if "_" in row_list[6]:
            row_list[6] = row_list[6].replace("_", " ")
        if "_" in row_list[7]:
            row_list[7] = row_list[7].replace("_", " ")
        text = f"{row_list[1].title()} plays for {row_list[3]} and has played {int(row_list[4])} test matches. As of 2025, he is {int(row_list[2])} years old. He is an all arounder who bats with his {row_list[6]} and bowls {row_list[7]}"
    else:
        if "_" in row_list[7]:
            row_list[7] = row_list[7].replace("_", " ")
        text = f"{row_list[1].title()} plays for {row_list[3]} and has played {int(row_list[4])} test matches. As of 2025, he is {int(row_list[2])} years old. He is a {row_list[7]} bowler"

    try: #exception handling for images
        img = img = Image.open(Players(Playername))
    except (KeyError, NameError):
        img = None

    #html intro box styling
    box = f""" 
<h1 style="color:{bgcolour}; margin:0 0 10px 0;"><b>{row_list[1].title()}</b></h1>
<div style="width:100%; box-sizing:border-box;
            border:5px solid {bordercolor[choice]};
            background-color:#0b0b0b;
            padding:28px; border-radius:14px; color:#e8910e;">
    <div style="flex:1; color:{bgcolour}; word-wrap:break-word; overflow-wrap:break-word;">
        {text}
    </div>
</div>
"""

    col1, col2 = st.columns([1, 1]) #layout in columns
    with col1: 
        components.html( #- This places the HTML player card (styled with team colors and info) in the left column.
            box, height=260
        )  # optional height parameter helps Streamlit layout
    with col2:
        st.write("") #adds spacing
        st.write("")
        st.write("")
        


def BasicBatter(Playername):
    BasicStatsRow = BasicBat[BasicBat["Name"] == Playername.title()]#- Finds the row for the selected player in basic batting stats.csv. Converts it to a list for easy indexing.
    BasicStatsRowList = BasicStatsRow.values.tolist()[0]
    popcolor = random.choice(colorset)
    Basic_bat_Title = f"""
    <h1 style="color:{colour}; margin:0 0 10px 0;"><b>Basic Stats</b></h1>
"""
    components.html(Basic_bat_Title, height=60)
    try:
        Playerfile = pd.read_csv(Batters(Playername), encoding="ISO-8859-1")

        Playerfile["Runs"] = pd.to_numeric( #value of run column mai sai * hatata hai string form mai then convert it in to numeric form
            Playerfile["Runs"].astype(str).str.rstrip("*"), errors="coerce"
        ).fillna(0)

        Playerfile["Innings #"] = range(1, len(Playerfile) + 1) # a new column "Innings #" of range  1, len(Playerfile)

        fig = px.bar(
            Playerfile,                      # DataFrame containing match-by-match batting data
            x="Innings #",                   # X-axis: innings number (1, 2, 3, ...)
            y="Runs",                        # Y-axis: runs scored in each innings
            color="Opposition",             # Bar color: varies by opposition team
            title=f"{Playername.title()} – Runs per Innings",  # Chart title
            labels={"Runs": "Runs Scored", "Innings #": "Innings Number"},  # Axis labels
            hover_data=["Start Date"],      # Tooltip shows match start date
            width=1000,                     # Chart width in pixels
            height=700,                     # Chart height in pixels
            category_orders={"Innings #": Playerfile["Innings #"].tolist()},  # Ensures innings are in order
        )
    except KeyError:
        st.warning("Graph data missing")

    Runs = BasicStatsRowList[2] #gathering key data from file
    Avg = BasicStatsRowList[3]
    Avg = round(Avg, 2)
    HigestScore = BasicStatsRowList[4]
    TeamAgainst = BasicStatsRowList[5]
    TeamAgainst = TeamAgainst[2:]
    SR = BasicStatsRowList[6]
    SR = round(SR, 2)
    Fifties = int(BasicStatsRowList[9])
    Hundreds = int(BasicStatsRowList[10])
    Fours = int(BasicStatsRowList[11])
    Sixes = int(BasicStatsRowList[12])

    #format styled the above data and place it in baic stats box using html
    inner = f"""
<div style="display:flex; flex-direction:column; gap:24px;">
    <div style="display:flex; gap:120px">
        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Runs Scored</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Runs}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Average</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Avg}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Strike Rate</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{SR}</div>
        </div>
    </div>

    <div style="display:flex; gap:120px">
        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">4s hit</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Fours}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">6s hit</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Sixes}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Best Score</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{HigestScore}</div>
        </div>
    </div>

    <div style="display:flex; gap:120px">
        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Fifties</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Fifties}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Hundreds</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Hundreds}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Against</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{TeamAgainst}</div>
        </div>
    </div>
</div>
"""
    boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px;'>
    {inner}
    </div>"""

    components.html(boxed, height=450)             # display box
    st.plotly_chart(fig, use_container_width=True) # display grahp


def SpecificBatter(Playername):
    SpecificStatsRow = SpecificBat[SpecificBat["Name"] == Playername.title()]  # finds player row Converts it to a list for easy access.
    SpecificStatsRowList = SpecificStatsRow.values.tolist()[0] 
    SpecificStatsRowList = [0 if x == "-" else x for x in SpecificStatsRowList]#- Replaces any "-" entries (used as placeholders in your CSV) with 0
    popcolor = random.choice(colorset)
    Det_Title = f"""
    <h1 style="color:{colour}; margin:0 0 10px 0;"><b>Detailed Stats</b></h1>
"""

    components.html(Det_Title, height=60)
    try:
        runs_data = pd.DataFrame(
            {
                "Category": ["Home", "Away"],
                "Runs": [SpecificStatsRowList[2], SpecificStatsRowList[3]],
            }
        )
        fig1 = px.bar(
            runs_data,
            x="Category",
            y="Runs",
            color="Category",
            color_discrete_map={"Home": "#4CAF50", "Away": "#2196F3"},
            text="Runs",
            height=400,
            width=200,
            text_auto=True,
        )
        fig1.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Runs",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
            ),
        )

        fig1.update_traces(textposition="outside")  # writes runs outside the bargraph
        fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

        # Second chart: Spin vs Pace
        runs_data2 = pd.DataFrame(
            {
                "Category": ["Spin", "Pace"],
                "Runs": [SpecificStatsRowList[9], SpecificStatsRowList[8]],
            }
        )
        
        fig2 = px.bar(
            runs_data2,
            x="Category",
            y="Runs",
            color="Category",
            color_discrete_map={"Spin": "#4CAF50", "Pace": "#2196F3"},
            text="Runs",
            height=400,
            width=200,
            text_auto=True,
        )
        fig2.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Runs",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
                tickmode="auto",
                nticks=8,
            ),
        )
        fig2_html = fig2.to_html(full_html=False, include_plotlyjs=False)  #- fig2.to_html(...): Converts the Plotly figure into an HTML string. full_html=False: Ensures only the chart HTML is returned (not a full HTML page). include_plotlyjs=False: Skips reloading the Plotly JavaScript library — since it was already included with fig1.


        inner = f"""                               
    <h2 style='margin-top:0; color:{secondary_colour};'><b>Runs Distribution</b></h2>
    <div style='display:flex; flex-direction:column; gap:24px;'>
        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Runs in {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{SpecificStatsRowList[2]}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Runs outside {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{SpecificStatsRowList[3]}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig1_html}</div>
        </div>

        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor} = random.choice(colorset); padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Runs on pace friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{SpecificStatsRowList[8]}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Runs on spin friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{SpecificStatsRowList[9]}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig2_html}</div>
        </div>
    </div>
    """

        boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px;'>
    {inner}
    </div>
    """

        # Render as a single embedded HTML block so the green border truly contains all content
        components.html(boxed, height=980, scrolling=False)
        st.write("") #Adds breathing room below the rendered block for visual clarity
        st.write("")
    except Exception as e:
        st.warning(f"Runs charts failed: {e}")

    # Render averages distribution as one boxed HTML block
    try:
        HomeAvg = round(float(SpecificStatsRowList[6]), 2)
        AwayAvg = round(float(SpecificStatsRowList[7]), 2)
        avg_data1 = pd.DataFrame(
            {"Category": ["Home", "Away"], "Average": [HomeAvg, AwayAvg]}
        )
        fig_avg1 = px.bar(
            avg_data1,
            x="Category",
            y="Average",
            color="Category",
            color_discrete_map={"Home": "#4CAF50", "Away": "#2196F3"},
            text="Average",
            height=360,
            width=200,
            text_auto=True,
        )
        fig_avg1.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=28, b=40),
            yaxis_title="Average",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
                tickmode="auto",
                nticks=8,
            ),
        )
        # Update traces to show values on bars with two decimal places
        fig_avg1.update_traces(texttemplate="%{y:.2f}", textposition="outside")
        fig_avg1_html = fig_avg1.to_html(full_html=False, include_plotlyjs="cdn")

        SpinAvg = round(float(SpecificStatsRowList[11]), 2)
        PaceAvg = round(float(SpecificStatsRowList[10]), 2)
        avg_data2 = pd.DataFrame(
            {"Category": ["Spin", "Pace"], "Average": [SpinAvg, PaceAvg]}
        )
        fig_avg2 = px.bar(
            avg_data2,
            x="Category",
            y="Average",
            color="Category",
            color_discrete_map={"Spin": "#4CAF50", "Pace": "#2196F3"},
            text="Average",
            height=360,
            width=200,
            text_auto=True,
        )
        fig_avg2.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=28, b=40),
            yaxis_title="Average",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
                tickmode="auto",
                nticks=8,
            ),
        )
        # position average values outside the bars for clarity
        fig_avg2.update_traces(texttemplate="%{y:.2f}", textposition="outside")
        fig_avg2_html = fig_avg2.to_html(full_html=False, include_plotlyjs=False)

        inner = f"""
    <h2 style='margin-top:0; color:{secondary_colour};'>Averages distribution</h2>
    <div style='display:flex; flex-direction:column; gap:24px;'>
        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Average in {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{HomeAvg}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Average outside {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{AwayAvg}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig_avg1_html}</div>
        </div>

        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Avg on pace friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{PaceAvg}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Avg on spin friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{SpinAvg}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig_avg2_html}</div>
        </div>
    </div>
    """

        boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px; color:{secondary_colour};'>
    {inner}
    </div>
    """

        components.html(boxed, height=980, scrolling=True)
        st.write("")
        st.write("")
    except Exception:
        st.warning("Runs chart failed")

    # Render Strike Rate distribution as boxed HTML
    try:
        SRHome = round(float(SpecificStatsRowList[4]), 2)
        SRAway = round(float(SpecificStatsRowList[5]), 2)
        sr_data1 = pd.DataFrame({"Category": ["Home", "Away"], "SR": [SRHome, SRAway]})
        fig_sr1 = px.bar(
            sr_data1,
            x="Category",
            y="SR",
            color="Category",
            color_discrete_map={"Home": "#4CAF50", "Away": "#2196F3"},
            text="SR",
            height=360,
            width=200,
            text_auto=True,
        )
        fig_sr1.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=28, b=40),
            yaxis_title="Strike Rate",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
                tickmode="auto",
                nticks=8,
            ),
        )
        # ensure SR bar values display and are positioned outside the bars
        fig_sr1.update_traces(texttemplate="%{y:.2f}", textposition="outside")
        fig_sr1_html = fig_sr1.to_html(full_html=False, include_plotlyjs="cdn")

        SRSpin = round(float(SpecificStatsRowList[12]), 2)
        SRPace = round(float(SpecificStatsRowList[13]), 2)
        sr_data2 = pd.DataFrame({"Category": ["Spin", "Pace"], "SR": [SRSpin, SRPace]})
        fig_sr2 = px.bar(
            sr_data2,
            x="Category",
            y="SR",
            color="Category",
            color_discrete_map={"Spin": "#4CAF50", "Pace": "#2196F3"},
            text="SR",
            height=360,
            width=200,
            text_auto=True,
        )
        fig_sr2.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=28, b=40),
            yaxis_title="Strike Rate",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
                tickmode="auto",
                nticks=8,
            ),
        )
        # ensure SR bar values display and are positioned outside the bars
        fig_sr2.update_traces(texttemplate="%{y:.2f}", textposition="outside")
        fig_sr2_html = fig_sr2.to_html(full_html=False, include_plotlyjs=False)

        inner = f"""
<h2 style='margin-top:0; color:{secondary_colour};'>Strike Rates distribution</h2>
<div style='display:flex; flex-direction:column; gap:24px;'>
    <div style='display:flex; gap:24px; align-items:center;'>
        <div style='flex:1; display:flex; gap:14px;'>
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Strike Rate in {choice}</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{SRHome}</div>
            </div>
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Strike Rate outside {choice}</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{SRAway}</div>
            </div>
        </div>
    <div style='width:200px; min-width:160px;'>{fig_sr1_html}</div>
    </div>

    <div style='display:flex; gap:24px; align-items:center;'>
        <div style='flex:1; display:flex; gap:14px;'>
            <div style='flex:1; border:2px solid {popcolor}; padding:20px; background:#0f0f0f; border-radius:12px;'>
                <div style='font-size:15px; color:{colour};'>SR on pace friendly pitches</div>
                <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{SRPace}</div>
            </div>
            <div style='flex:1; border:2px solid {popcolor}; padding:20px; background:#0f0f0f; border-radius:12px;'>
                <div style='font-size:15px; color:{colour};'>SR on spin friendly pitches</div>
                <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{SRSpin}</div>
            </div>
        </div>
    <div style='width:200px; min-width:160px;'>{fig_sr2_html}</div>
    </div>
</div>
"""

        boxed = f"""
<div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px; color:{secondary_colour};'>
    {inner}
</div>
"""

        components.html(boxed, height=980, scrolling=False)
        st.write("")
        st.write("")
    except Exception:
        st.warning("Strike Rate chart failed")

    # Render pies inside boxed HTML
    try:
        PlayerFile = Batters(Playername)
        bowlertype, OutType = (
            DismissalsByBowlerType(PlayerFile),
            DismissalsType(PlayerFile),
        )
        fig1 = px.pie(
            OutType,
            names="Type",
            values="Times Out",
            color_discrete_sequence=px.colors.sequential.Viridis,
        )
        fig1.update_layout(margin=dict(l=0, r=0, t=20, b=0), height=300, width=300)
        fig2 = px.pie(
            bowlertype,
            names="Type",
            values="Times Out",
            color_discrete_sequence=px.colors.sequential.Viridis,
        )
        fig2.update_layout(margin=dict(l=0, r=0, t=20, b=0), height=300, width=300)
        fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")#only once to avoid duplicates and speed up  generating and displaying visual content 
        fig2_html = fig2.to_html(full_html=False, include_plotlyjs=False)

        inner = f"""
<h3 style='margin-top:0; color:{colour};'>Dismissal charts</h3>
<div style='display:flex; gap:14px; flex-wrap:wrap; align-items:flex-start;'>
    <div style='width:320px; min-width:260px;'>{fig1_html}</div>
    <div style='width:320px; min-width:260px;'>{fig2_html}</div>
</div>
<div style='font-size:12px; color:{colour}; margin-top:8px;'>
    Caption: Left — Dismissals by dismissal type; Right — Dismissals by bowler type.
</div>
"""
        boxed = f"""
<div style='border:3px solid {secondary_colour}; background-color:#111; padding:14px; border-radius:10px; color:#e8910e;'>
{inner}
</div>
"""
        components.html(boxed, height=420, scrolling=False)
        st.write("")
        st.write("")
    except Exception:
        st.warning("Pie charts failed")

    try:
        spin = SpecificStatsRowList[-2] # spin type
        pace = SpecificStatsRowList[-1] # pace type
        spin_text = spin.replace("_", " ") if spin and isinstance(spin, str) else "None"
        pace_text = pace.replace("_", " ") if pace and isinstance(pace, str) else "None"
        inner = f"""
    <h3 style='margin-top:0; color:{colour};'>Most Lethal Bowler Type in Spin/Pace conditions</h3>
    <div style='display:flex; gap:12px; flex-wrap:wrap;'>
    <div style='flex:1; min-width:220px; padding:8px; background:#0f0f0f; border-radius:6px;'>
    <div style='font-weight:600; color:{colour};'>Spin conditions</div>
    <div style='color:{colour};'>{spin_text}</div>
    </div>
    <div style='flex:1; min-width:220px; padding:8px; background:#0f0f0f; border-radius:6px;'>
    <div style='font-weight:600; color:{colour};'>Pace conditions</div>
    <div style='color:{colour};'>{pace_text}</div>
    </div>
    </div>
    """
        boxed = f"""
    <div style='border:3px solid {secondary_colour}; background-color:#111; padding:14px; border-radius:10px; color:#e8910e;'>
    {inner}
    </div>
    """
        components.html(boxed, height=220, scrolling=False)
        st.write("")
        st.write("")
    except Exception:
        st.warning("Lethal bowler info failed")


def BattingAgainstPakistan(Playername):
    BatAgaisntPakRow = BattingPak[BattingPak["Player Name"] == Playername.lower()]
    BatAgaisntPakRowList = BatAgaisntPakRow.values.tolist()[0]
    popcolor = random.choice(colorset)
    Pak_Title = f"""
    <h1 style="color:{colour}; margin:0 0 10px 0;"><b>Stats Against Pakistan</b></h1>
"""
    components.html(Pak_Title, height=60)

    if BatAgaisntPakRowList[2] == "-":
        No_Match_Message = f"""
    <h2 style="color:{secondary_colour}; margin:0 0 10px 0;"><b>No matches against Pakistan</b></h1>
"""
        components.html(No_Match_Message)

    else:
        Matches = BatAgaisntPakRowList[2]
        MatchesInPak, MatchesOutPak = BatAgaisntPakRowList[3], BatAgaisntPakRowList[4]
        Runs = BatAgaisntPakRowList[5]
        Avg = BatAgaisntPakRowList[6]
        StrikeRate = BatAgaisntPakRowList[7]
        RunsInPak, RunsOutPak = BatAgaisntPakRowList[9], BatAgaisntPakRowList[12]
        AvgInPak, AvgOutPak = BatAgaisntPakRowList[10], BatAgaisntPakRowList[13]
        SRinPak, SROutPak = BatAgaisntPakRowList[11], BatAgaisntPakRowList[14]

        try:
            # --- Pie chart setup ---
            match_data = pd.DataFrame(
                {
                    "Category": ["In Pakistan", "Away"],
                    "Matches": [MatchesInPak, MatchesOutPak],
                }
            )

            fig1 = px.pie(
                match_data,
                names="Category", #names of slices
                values="Matches", #names of slices
                color="Category",
                color_discrete_map={
                    "In Pakistan": "#e74c3c",  # Red for home
                    "Away": "#3498db",  # Blue for away
                },
                hole=0.4,
            )

            fig1.update_traces(
                textposition="inside",
                textinfo="percent",
                textfont=dict(size=13, color="white"),
            )

            fig1.update_layout(
                showlegend=True,
                margin=dict(l=0, r=0, t=20, b=0),
                height=300,
                width=300,
                font=dict(color="#e8910e"),
            )

            fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

            inner = f"""
<h2 style='margin-top:0; color:{secondary_colour};'><b>Matches</b></h2>
<div style='display:flex; flex-direction:column; gap:24px;'>
    <div style='display:flex; gap:24px; align-items:center;'>
        <div style="flex:1; display:flex; flex-direction:column; gap:24px;">
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Total Matches Against Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{Matches}</div>
            </div>
        <div style='flex:1; display:flex; gap:14px;'>
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Matches in Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{MatchesInPak}</div>
            </div>

            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Matches outside Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{MatchesOutPak}</div>
            </div>
        </div>

        <div style='width:300px; min-width:260px; background:none; color:inherit;'>
            {fig1_html}
        </div>
    </div>
</div>
"""
            boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px; color:{secondary_colour};'>
    {inner}
    </div>
    """

            components.html(boxed, height=800)
        except Exception as e:
            st.warning("Coudln't display graphs" + str(e))

        try:
            runs_data = pd.DataFrame(
                {
                    "Category": ["In Pakistan", "Away"],
                    "Runs": [RunsInPak, RunsOutPak],
                }
            )

            fig1 = px.pie(
                runs_data,
                names="Category",
                values="Runs",
                color="Category",
                color_discrete_map={
                    "In Pakistan": "#e74c3c",  # Red for home
                    "Away": "#3498db",  # Blue for away
                },
                hole=0.4,
            )

            fig1.update_traces(
                textposition="inside",
                textinfo="percent",
                textfont=dict(size=13, color="white"),
            )

            fig1.update_layout(
                showlegend=True,
                margin=dict(l=0, r=0, t=20, b=0),
                height=300,
                width=300,
                font=dict(color="#e8910e"),
            )

            fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

            File = Batters(Playername)
            RunsData = pd.read_csv(File, encoding="ISO-8859-1")
            RunsData = RunsData[RunsData["Opposition"] == "v Pakistan"]
            RunsData["Runs"] = pd.to_numeric(
                RunsData["Runs"].astype(str).str.rstrip("*"), errors="coerce"
            ).fillna(0)
            RunsData["Innings #"] = range(1, len(RunsData) + 1)

            fig = px.bar(
                RunsData,
                x="Innings #",
                y="Runs",
                color="Opposition",
                title=f"{Playername.title()} – Runs per Innings",
                labels={"Runs": "Runs Scored", "Innings #": "Innings Number"},
                hover_data=["Start Date"],
                color_discrete_sequence=[colour]
                if choice != "New Zealand"
                else ["black"],
                width=600,
                height=700,
                category_orders={"Innings #": RunsData["Innings #"].tolist()},
            )

            fig_html = fig.to_html(full_html=False, include_plotlyjs="cdn")

            inner = f"""
<h2 style='margin-top:0; color:{secondary_colour};'><b>Runs Distribution</b></h2>
<div style='display:flex; flex-direction:column; gap:24px;'>
    <div style='display:flex; gap:24px; align-items:center;'>
        <div style="flex:1; display:flex; flex-direction:column; gap:24px;">
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Total Runs Against Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{Runs}</div>
            </div>
        <div style='flex:1; display:flex; gap:14px;'>
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Runs in Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{RunsInPak}</div>
            </div>

            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Runs outside Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{RunsOutPak}</div>
            </div>
        </div>

        <div style='width:300px; min-width:260px; background:none; color:inherit;'>
            {fig1_html}

        </div>
        <div style='width:300px; min-width:260px; background:none; color:inherit;'>
            {fig_html}
        </div>
    </div>
</div>
"""
            boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px; color:{secondary_colour};'>
    {inner}
    </div>
    """

            components.html(boxed, height=1600)
        except Exception as e:
            st.warning("Coudln't display graphs" + str(e))

        try:
            match_data = pd.DataFrame(
                {
                    "Category": ["In Pakistan", "Away"],
                    "Average": [AvgInPak, AvgOutPak],
                }
            )

            fig1 = px.bar(
                match_data,
                x="Category",
                y="Average",
                color="Category",
                color_discrete_map={
                    "In Pakistan": "#e74c3c",
                    "Away": "#3498db",
                },
                text="Average",
            )

            fig1.update_traces(
                textposition="outside",
                textfont=dict(size=13, color="white"),
                cliponaxis=False,  # ensures text doesn't get cut off
            )

            fig1.update_layout(
                showlegend=False,
                margin=dict(l=20, r=20, t=20, b=40),
                height=500,
                width=200,  # keep narrow so bars aren’t too fat
                font=dict(color="#e8910e"),
                yaxis_title="Average",
                xaxis_title=None,
                xaxis=dict(tickfont=dict(size=12), automargin=True),
                yaxis=dict(tickfont=dict(size=12), automargin=True),
            )

            fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

            inner = f"""
<h2 style='margin-top:0; color:{secondary_colour};'><b>Average</b></h2>
<div style='display:flex; flex-direction:column; gap:24px;'>
    <div style='display:flex; gap:24px; align-items:center;'>
        <div style="flex:1; display:flex; flex-direction:column; gap:24px;">
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Average Against Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{Avg}</div>
            </div>
        <div style='flex:1; display:flex; gap:14px;'>
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Average in Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{AvgInPak}</div>
            </div>

            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Average outside Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{AvgOutPak}</div>
            </div>
        </div>

        <div style='width:300px; min-width:260px; background:none; color:inherit;'>
            {fig1_html}
        </div>
    </div>
</div>
"""
            boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px; color:{secondary_colour};'>
    {inner}
    </div>
    """

            components.html(boxed, height=1000)
        except Exception as e:
            st.warning("Coudln't display graphs" + str(e))

        try:
            match_data = pd.DataFrame(
                {
                    "Category": ["In Pakistan", "Away"],
                    "Strike Rate": [SRinPak, SROutPak],
                }
            )

            fig1 = px.bar(
                match_data,
                x="Category",
                y="Strike Rate",
                color="Category",
                color_discrete_map={
                    "In Pakistan": "#e74c3c",
                    "Away": "#3498db",
                },
                text="Strike Rate",
            )

            fig1.update_traces(
                textposition="outside",
                textfont=dict(size=13, color="white"),
                cliponaxis=False,  # ensures text doesn't get cut off
            )

            fig1.update_layout(
                showlegend=False,
                margin=dict(l=20, r=20, t=20, b=40),
                height=500,
                width=200,  # keep narrow so bars aren’t too fat
                font=dict(color="#e8910e"),
                yaxis_title="Strike Rate",
                xaxis_title=None,
                xaxis=dict(tickfont=dict(size=12), automargin=True),
                yaxis=dict(tickfont=dict(size=12), automargin=True),
            )

            fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

            inner = f"""
<h2 style='margin-top:0; color:{secondary_colour};'><b>Strike Rate</b></h2>
<div style='display:flex; flex-direction:column; gap:24px;'>
    <div style='display:flex; gap:24px; align-items:center;'>
        <div style="flex:1; display:flex; flex-direction:column; gap:24px;">
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Strike Rate Against Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{StrikeRate}</div>
            </div>
        <div style='flex:1; display:flex; gap:14px;'>
            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Strike Rate in Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{SRinPak}</div>
            </div>

            <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition:transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <div style='font-size:15px; color:{colour};'>Strike Rate outside Pakistan</div>
                <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{SROutPak}</div>
            </div>
        </div>

        <div style='width:300px; min-width:260px; background:none; color:inherit;'>
            {fig1_html}
        </div>
    </div>
</div>
"""
            boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px; color:{secondary_colour};'>
    {inner}
    </div>
    """

            components.html(boxed, height=1000)
        except Exception as e:
            st.warning("Coudln't display graphs" + str(e))

        Filename = Batters(Playername)
        spinHome, paceHome = BowlerDismissalTypeHome(Filename) #spin___ -> number of times the batter was dismissed by spin bowlers in home matches.
        spinPak, pacePak = BowlerDismissalTypePakistan(Filename) #pace___ -> number of times the batter was dismissed by pace bowlers in home matches.

        try:
            runs_data = pd.DataFrame(
                {
                    "Category": ["Spin", "Pace"],
                    "Dismissal Bowler Type In Pakistan": [spinPak, pacePak],
                }
            )
            fig1 = px.bar(
                runs_data,
                x="Category",
                y="Dismissal Bowler Type In Pakistan",
                color="Category",
                color_discrete_map={"Spin": "#4CAF50", "Pace": "#2196F3"},
                text="Dismissal Bowler Type In Pakistan",
                height=400,
                width=200,
                text_auto=True, #argument in Plotly Express that automatically adds text to bar
            )
            fig1.update_layout(
                showlegend=False,
                margin=dict(l=40, r=8, t=30, b=40), #- Sets the padding around the chart: - l=40: left margin - r=8: right margin - t=30: top margin - b=40: bottom margin
                yaxis_title="Dismissal Bowler Type In Pakistan",
                xaxis_title=None,
                font=dict(color="#e8910e"),
                xaxis=dict(
                    tickfont=dict(size=12, color="#e8910e"),
                    automargin=True, #- automargin=True: ensures labels don’t get clipped if they’re long
                ),
                yaxis=dict(
                    tickfont=dict(size=12, color="#e8910e"),
                    automargin=True,
                    showgrid=True, #enables horizontal grid lines (light orange lines in background)
                    gridcolor="rgba(232, 145, 14, 0.2)",
                ),
            )

            fig1.update_traces(textposition="outside")
            fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

            # Second chart: Spin vs Pace
            runs_data2 = pd.DataFrame(
                {
                    "Category": ["Spin", "Pace"],
                    "Dismissal Bowler Type Outside Pakistan": [spinHome, paceHome],
                }
            )
            fig2 = px.bar(
                runs_data2,
                x="Category",
                y="Dismissal Bowler Type Outside Pakistan",
                color="Category",
                color_discrete_map={"Spin": "#4CAF50", "Pace": "#2196F3"},
                text="Dismissal Bowler Type Outside Pakistan",
                height=400,
                width=200,
                text_auto=True,
            )
            fig2.update_layout(
                showlegend=False,
                margin=dict(l=40, r=8, t=30, b=40),
                yaxis_title="Dismissal Bowler Type Outside Pakistan",
                xaxis_title=None,
                font=dict(color="#e8910e"),
                xaxis=dict(
                    tickfont=dict(size=12, color="#e8910e"),
                    automargin=True,
                ),
                yaxis=dict(
                    tickfont=dict(size=12, color="#e8910e"),
                    automargin=True,
                    showgrid=True, #- Enables grid lines along the axis.
                    gridcolor="rgba(232, 145, 14, 0.2)",
                    tickmode="auto",
                    nticks=8, #Suggests a maximum of 8 ticks on the axis.
                ),
            )
            fig2_html = fig2.to_html(full_html=False, include_plotlyjs=False)

            inner = f"""
        <h2 style='margin-top:0; color:{secondary_colour};'><b>Wicket Taker Type</b></h2>
        <div style='display:flex; flex-direction:column; gap:24px;'>
            <div style='display:flex; gap:24px; align-items:center;'>
                <div style='flex:1; display:flex; gap:14px;'>
                    <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                        <div style='font-size:15px; color:{colour};'>Wickets Lost To Spin In Pakistan</div>
                        <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{spinPak}</div>
                    </div>
                    <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                        <div style='font-size:15px; color:{colour};'>Wickets Lost To Pace In Pak</div>
                        <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{pacePak}</div>
                    </div>
                </div>
            <div style='width:200px; min-width:160px;'>{fig1_html}</div>
            </div>

            <div style='display:flex; gap:24px; align-items:center;'>
                <div style='flex:1; display:flex; gap:14px;'>
                    <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                        <div style='font-size:15px; color:{colour};'>Wickets Lost To Spin Outside Pakistan</div>
                        <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{spinHome}</div>
                    </div>
                    <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                        <div style='font-size:15px; color:{colour};'>Wickets Lost To Pace Outside Pakistan</div>
                        <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{paceHome}</div>
                    </div>
                </div>
            <div style='width:200px; min-width:160px;'>{fig2_html}</div>
            </div>
        </div>
        """

            boxed = f"""
        <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px;'>
        {inner}
        </div>
        """

            # Render as a single embedded HTML block so the green border truly contains all content
            components.html(boxed, height=980, scrolling=False)
            st.write("")
            st.write("")
        except Exception as e:
            st.warning(f"Runs charts failed: {e}")


def BasicBowler(Playername):
    BowlStatsRow = BasicBowl[BasicBowl["Player Name"] == Playername.lower()]
    BowlStatsRowList = BowlStatsRow.values.tolist()[0]
    popcolor = random.choice(colorset)
    Basic_bowl_Title = f"""
    <h1 style="color:{colour}; margin:0 0 10px 0;"><b>Basic Stats</b></h1>
"""
    components.html(Basic_bowl_Title, height=60) #- Displays a styled HTML title
    try:
        Playerfile = pd.read_csv(Bowlers(Playername), encoding="ISO-8859-1")
        Playerfile["Wkts"] = pd.to_numeric(Playerfile["Wkts"], errors="coerce").fillna(
            0
        )

        Playerfile["Innings #"] = range(1, len(Playerfile) + 1)

        fig = px.bar(
            Playerfile,
            x="Innings #",
            y="Wkts",
            color="Opposition",
            title=f"{Playername.title()} – Wickets per Innings",
            labels={"Runs": "Runs Scored", "Innings #": "Innings Number"},
            hover_data=["Start Date"],
            width=1000,
            height=700,
            category_orders={
                "Innings #": Playerfile["Innings #"].tolist()
            },  # Forces innings to appear in chronological order, not sorted alphabetically.
        )

    except KeyError: #for missing data or column
        st.warning("GRAPH DATA MISSING")

    RunsConceded = BowlStatsRowList[3]
    Wickets = BowlStatsRowList[2]
    Econ = round(BowlStatsRowList[4], 2)
    SR = round(BowlStatsRowList[5], 2)
    Avg = round(BowlStatsRowList[6], 2)
    Best = BowlStatsRowList[7]          #best performance by a bowler in one innings.
    if "\\" in Best:
        Best = Best.replace("\\", "/")
    BestAgainst = BowlStatsRowList[8]
    Fifers = BowlStatsRowList[9]        #means a bowler taking five wickets in a single innings
    Maidens = int(BowlStatsRowList[10]) #means an over in which no runs are conceded
    inner = f"""
<div style="display:flex; flex-direction:column; gap:24px;">
    <div style="display:flex; gap:120px">
        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Wickets Taken</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Wickets}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Runs Conceded</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{RunsConceded}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Economy</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Econ}</div>
        </div>
    </div>

    <div style="display:flex; gap:120px">
        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Strike Rate</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{SR}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Average</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Avg}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Best Figures</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Best}</div>
        </div>
    </div>

    <div style="display:flex; gap:120px">
        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Fifers</div><br>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Fifers}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Total Maidens Bowled</div>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{Maidens}</div>
        </div>

        <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease;' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="display:flex; gap:6px; color:{colour};">Against</div><br>
            <div style="display:flex; gap:6px; color:{secondary_colour};">{BestAgainst}</div>
        </div>
    </div>
</div>
"""
    boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px;'>
    {inner}
    </div>"""

    components.html(boxed, height=450)
    st.plotly_chart(fig, use_container_width=True)


def SpecificBowler(Playername):
    SpecificStatsRow = SpecificBowl[SpecificBowl["player_name"] == Playername.lower()]
    SpecificStatsRowList = SpecificStatsRow.values.tolist()[0]
    popcolor = random.choice(colorset)
    Specific_Bowl_Title = f"""
    <h1 style="color:{colour}; margin:0 0 10px 0;"><b>Detailed Stats</b></h1>
"""
    components.html(Specific_Bowl_Title, height=50)

    try:
        # First chart: Home vs Away
        runs_data = pd.DataFrame(
            {
                "Category": ["Home", "Away"],
                "Wickets": [SpecificStatsRowList[2], SpecificStatsRowList[3]],
            }
        )
        fig1 = px.bar(
            runs_data,
            x="Category",
            y="Wickets",
            color="Category",
            color_discrete_map={"Home": "#4CAF50", "Away": "#2196F3"},
            text="Wickets",
            height=400,
            width=200,
            text_auto=True,
        )
        fig1.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Wickets",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
            ),
        )
        # Update traces to show values on bars
        fig1.update_traces(textposition="outside")
        fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

        # Second chart: Spin vs Pace
        wkts_data2 = pd.DataFrame(
            {
                "Category": ["Spin", "Pace"],
                "Wickets": [SpecificStatsRowList[4], SpecificStatsRowList[5]],
            }
        )
        fig2 = px.bar(
            wkts_data2,
            x="Category",
            y="Wickets",
            color="Category",
            color_discrete_map={"Spin": "#4CAF50", "Pace": "#2196F3"},
            text="Wickets",
            height=400,
            width=200,
            text_auto=True,
        )
        fig2.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Runs",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
                tickmode="auto",
                nticks=8,
            ),
        )
        fig2_html = fig2.to_html(full_html=False, include_plotlyjs=False)

        inner = f"""
    <h2 style='margin-top:0; color:{secondary_colour};'><b>Wickets Distribution</b></h2>
    <div style='display:flex; flex-direction:column; gap:24px;'>
        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Wickets taken in {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{SpecificStatsRowList[2]}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Wickets taken outside {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{SpecificStatsRowList[3]}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig1_html}</div>
        </div>

        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Wickets taken on pace friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{SpecificStatsRowList[5]}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Wickets taken on spin friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{SpecificStatsRowList[4]}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig2_html}</div>
        </div>
    </div>
    """

        boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px;'>
    {inner}
    </div>
    """

        components.html(boxed, height=980)
    except Exception as e:
        st.warning("Failed " + str(e))

    try:
        # First chart: Home vs Away
        runs_data = pd.DataFrame(
            {
                "Category": ["Home", "Away"],
                "Economy": [
                    round(float(SpecificStatsRowList[12]), 2),
                    round(float(SpecificStatsRowList[13]), 2),
                ],
            }
        )
        fig1 = px.bar(
            runs_data,
            x="Category",
            y="Economy",
            color="Category",
            color_discrete_map={"Home": "#4CAF50", "Away": "#2196F3"},
            text="Economy",
            height=400,
            width=200,
            text_auto=True,
        )
        fig1.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Economy",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
            ),
        )
        # Update traces to show values on bars
        fig1.update_traces(textposition="outside")
        fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

        # Second chart: Spin vs Pace
        wkts_data2 = pd.DataFrame(
            {
                "Category": ["Spin", "Pace"],
                "Economy": [
                    round(float(SpecificStatsRowList[16]), 2),
                    round(float(SpecificStatsRowList[17]), 2),
                ],
            }
        )
        fig2 = px.bar(
            wkts_data2,
            x="Category",
            y="Economy",
            color="Category",
            color_discrete_map={"Spin": "#4CAF50", "Pace": "#2196F3"},
            text="Economy",
            height=400,
            width=200,
            text_auto=True,
        )
        fig2.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Economy",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
                tickmode="auto",
                nticks=8,
            ),
        )
        fig2_html = fig2.to_html(full_html=False, include_plotlyjs=False)

        inner = f"""
    <h2 style='margin-top:0; color:{secondary_colour};'><b>Economy</b></h2>
    <div style='display:flex; flex-direction:column; gap:24px;'>
        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Economy in {choice}</div><br>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{round(float(SpecificStatsRowList[12]), 2)}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Economy outside {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{round(float(SpecificStatsRowList[13]), 2)}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig1_html}</div>
        </div>

        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Economy on pace friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{round(float(SpecificStatsRowList[16]), 2)}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Economy on spin friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{round(float(SpecificStatsRowList[17]), 2)}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig2_html}</div>
        </div>
    </div>
    """

        boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px;'>
    {inner}
    </div>
    """

        components.html(boxed, height=980)
    except Exception as e:
        st.warning("Failed " + str(e))

    try:
        # First chart: Home vs Away
        runs_data = pd.DataFrame(
            {
                "Category": ["Home", "Away"],
                "Average": [
                    round(float(SpecificStatsRowList[8]), 2),
                    round(float(SpecificStatsRowList[9]), 2),
                ],
            }
        )
        fig1 = px.bar(
            runs_data,
            x="Category",
            y="Average",
            color="Category",
            color_discrete_map={"Home": "#4CAF50", "Away": "#2196F3"},
            text="Average",
            height=400,
            width=200,
            text_auto=True,
        )
        fig1.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Average",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
            ),
        )
        # Update traces to show values on bars
        fig1.update_traces(textposition="outside")
        fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

        # Second chart: Spin vs Pace
        wkts_data2 = pd.DataFrame(
            {
                "Category": ["Spin", "Pace"],
                "Average": [
                    round(float(SpecificStatsRowList[18]), 2),
                    round(float(SpecificStatsRowList[19]), 2),
                ],
            }
        )
        fig2 = px.bar(
            wkts_data2,
            x="Category",
            y="Average",
            color="Category",
            color_discrete_map={"Spin": "#4CAF50", "Pace": "#2196F3"},
            text="Average",
            height=400,
            width=200,
            text_auto=True,
        )
        fig2.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Average",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
                tickmode="auto",
                nticks=8,
            ),
        )
        fig2_html = fig2.to_html(full_html=False, include_plotlyjs=False)

        inner = f"""
    <h2 style='margin-top:0; color:{secondary_colour};'><b>Averages Distribution</b></h2>
    <div style='display:flex; flex-direction:column; gap:24px;'>
        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Average in {choice}</div><br>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{round(float(SpecificStatsRowList[8]), 2)}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Average outside {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{round(float(SpecificStatsRowList[9]), 2)}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig1_html}</div>
        </div>

        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Average on pace friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{round(float(SpecificStatsRowList[18]), 2)}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Average on spin friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{round(float(SpecificStatsRowList[19]), 2)}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig2_html}</div>
        </div>
    </div>
    """

        boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px;'>
    {inner}
    </div>
    """

        components.html(boxed, height=980)
    except Exception as e:
        st.warning("Failed " + str(e))

    try:
        # First chart: Home vs Away
        runs_data = pd.DataFrame(
            {
                "Category": ["Home", "Away"],
                "Average": [
                    round(float(SpecificStatsRowList[10]), 2),
                    round(float(SpecificStatsRowList[11]), 2),
                ],
            }
        )
        fig1 = px.bar(
            runs_data,
            x="Category",
            y="Average",
            color="Category",
            color_discrete_map={"Home": "#4CAF50", "Away": "#2196F3"},
            text="Average",
            height=400,
            width=200,
            text_auto=True,
        )
        fig1.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Average",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
            ),
        )
        # Update traces to show values on bars
        fig1.update_traces(textposition="outside")
        fig1_html = fig1.to_html(full_html=False, include_plotlyjs="cdn")

        # Second chart: Spin vs Pace
        wkts_data2 = pd.DataFrame(
            {
                "Category": ["Spin", "Pace"],
                "Strike Rate": [
                    round(float(SpecificStatsRowList[14]), 2),
                    round(float(SpecificStatsRowList[15]), 2),
                ],
            }
        )
        fig2 = px.bar(
            wkts_data2,
            x="Category",
            y="Strike Rate",
            color="Category",
            color_discrete_map={"Spin": "#4CAF50", "Pace": "#2196F3"},
            text="Strike Rate",
            height=400,
            width=200,
            text_auto=True,
        )
        fig2.update_layout(
            showlegend=False,
            margin=dict(l=40, r=8, t=30, b=40),
            yaxis_title="Strike Rate",
            xaxis_title=None,
            font=dict(color="#e8910e"),
            xaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
            ),
            yaxis=dict(
                tickfont=dict(size=12, color="#e8910e"),
                automargin=True,
                showgrid=True,
                gridcolor="rgba(232, 145, 14, 0.2)",
                tickmode="auto",
                nticks=8,
            ),
        )
        fig2_html = fig2.to_html(full_html=False, include_plotlyjs=False)

        inner = f"""
    <h2 style='margin-top:0; color:{secondary_colour};'><b>Strike Rate Distribution</b></h2>
    <div style='display:flex; flex-direction:column; gap:24px;'>
        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Strike Rate in {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{round(float(SpecificStatsRowList[10]), 2)}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Strike Rate outside {choice}</div>
                    <div style='font-size:38px; color:{secondary_colour}; font-weight:800;'>{round(float(SpecificStatsRowList[11]), 2)}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig1_html}</div>
        </div>

        <div style='display:flex; gap:24px; align-items:center;'>
            <div style='flex:1; display:flex; gap:14px;'>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Strike Rate on pace friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{round(float(SpecificStatsRowList[14]), 2)}</div>
                </div>
                <div style='flex:1; border:2px solid {popcolor}; padding:22px; background:#0f0f0f; border-radius:12px; transition: transform 0.4s ease' onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    <div style='font-size:15px; color:{colour};'>Strike Rate on spin friendly pitches</div>
                    <div style='font-size:30px; color:{secondary_colour}; font-weight:700;'>{round(float(SpecificStatsRowList[15]), 2)}</div>
                </div>
            </div>
        <div style='width:200px; min-width:160px;'>{fig2_html}</div>
        </div>
    </div>
    """

        boxed = f"""
    <div style='border:5px solid {secondary_colour}; background-color:#0b0b0b; padding:28px; border-radius:14px;'>
    {inner}
    </div>
    """

        components.html(boxed, height=980)
    except Exception as e:
        st.warning("Failed " + str(e))

    try:
        PlayerFile = Bowlers(Playername)
        batterType = RightHand_LeftHand_Wkts(PlayerFile)  # returns (right, left)

        df_hand = pd.DataFrame(
            {
                "Type": ["Right-Hand Batters", "Left-Hand Batters"],
                "Times Out": [batterType[0], batterType[1]],
            }
        )

        # Create the pie chart
        LeftRight = px.pie(
            df_hand,
            names="Type",
            values="Times Out",
            color_discrete_sequence=px.colors.sequential.Viridis,
        )

        LeftRight.add_annotation(
            text="Fig 1", x=2.2, y=0, showarrow=False, font=dict(size=18, color="black")
        )
        LeftRight.update_layout(
            margin=dict(l=0, r=0, t=20, b=0),
            height=250,  # increase for a larger graph
            width=300,
            showlegend=True,
        )

        # Convert to HTML
        LeftRight_html = LeftRight.to_html(full_html=False, include_plotlyjs="cdn")

        df_Maidens = pd.DataFrame(
            {
                "Venue": ["Home", "Away"],
                "Maidens": [SpecificStatsRowList[20], SpecificStatsRowList[21]],
            }
        )

        # Create the pie chart
        Maidens = px.pie(
            df_Maidens,
            names="Venue",
            values="Maidens",
            color_discrete_sequence=px.colors.sequential.Viridis,
        )

        Maidens.add_annotation(
            text="Fig 2",
            x=1.38,
            y=0,
            showarrow=False,
            font=dict(size=18, color="black"),
        )
        Maidens.update_layout(
            margin=dict(l=0, r=0, t=20, b=0), height=250, width=300, showlegend=True
        )

        # Convert to HTML
        Maidens_html = Maidens.to_html(full_html=False, include_plotlyjs="cdn")

        inner = f"""
<h3 style='margin-top:0; color:{colour};'>Extra charts</h3>
<div style='display:flex; gap:14px; flex-wrap:wrap; align-items:flex-start;'>
    <div style='width:320px; min-width:260px;'>{LeftRight_html}</div>
    <div style='width:320px; min-width:260px;'>{Maidens_html}</div>
</div>
<div style='font-size:16px; color:{colour}; margin-top:8px;'>
    Caption: Fig1: Righthand/Lefthand wickets; Fig2: Maidens.
</div>
"""
        boxed = f"""
<div style='border:3px solid {secondary_colour}; background-color:#111; padding:14px; border-radius:10px; color:#e8910e;'>
{inner}
</div>
"""
        components.html(boxed, height=360, scrolling=False)
        st.write("")
        st.write("")
    except Exception as e:
        st.warning("Pie charts failed " + str(e))


def Batter(Playername):
    rowOverview = Overview[Overview["Player Name"] == Playername.lower()]
    row_list = rowOverview.values.tolist()[0]

    Playerteam = ["", "Basic Stats", "Dig Deeper", "Stats against Pakistan"]
    chooseteam = st.sidebar.selectbox("Select", Playerteam, key=Playername)
    if chooseteam != "":
        if int(row_list[4]) <= 2:
            st.header(" Not enough data on this player")
        else:
            if chooseteam == "Basic Stats":
                BasicBatter(Playername)
            elif chooseteam == "Dig Deeper":
                SpecificBatter(Playername)
            elif chooseteam == "Stats against Pakistan":
                BattingAgainstPakistan(Playername)


def Bowler(Playername):
    rowOverview = Overview[Overview["Player Name"] == Playername.lower()]
    row_list = rowOverview.values.tolist()[0]

    Playerteam = ["", "Basic Stats", "Dig Deeper", "Stats against Pakistan"]
    chooseteam = st.sidebar.selectbox("Select", Playerteam, key=Playername)
    if chooseteam != "":
        if int(row_list[4]) <= 2:
            st.header("Not enough data on this player")
        else:
            if chooseteam == "Basic Stats":
                BasicBowler(Playername)
            elif chooseteam == "Dig Deeper":
                SpecificBowler(Playername)


def playerdisplay(Playername):
    title_placeholder.empty()
    Intro(Playername)

    rowOverview = Overview[Overview["Player Name"] == Playername.lower()]
    row_list = rowOverview.values.tolist()[0]
    if row_list[5] == "Batter":
        Batter(Playername)
    elif row_list[5] == "All Arounder":
        rollchoose = ["", "Batting", "Bowling"]
        chooseteam = st.sidebar.selectbox("Select", rollchoose, key="roll")
        if chooseteam == "Batting":
            Batter(Playername)
        elif chooseteam == "Bowling":
            Bowler(Playername)
    elif row_list[5] == "Bowler":
        Bowler(Playername)


try:
    st.markdown(
        """
                <style>
                /* Sidebar background */
                [data-testid="stSidebar"] {
                    background-color: #1E1E1E;  /* dark gray */
                    color: white;
                }
                </style>
                """,
        unsafe_allow_html=True,
    )
    menu = ["Home", "Sri Lanka", "West Indies", "England", "New Zealand", "Bangladesh"]
    choice = st.sidebar.selectbox("Teams", menu, key="team")

    title_placeholder = st.empty()

    if choice != "Home":
        colour = colortext[choice]
        secondary_colour = bordercolor[choice]
        Title = f"""
        <h1 style="font-size:32px; color:{colour}">{choice}</h1>
        """

        title_placeholder.markdown(Title, unsafe_allow_html=True)

    if choice == "Sri Lanka":
        st.markdown(
            """
                <style>
                /* Sidebar background */
                [data-testid="stSidebar"] {
                    background-color: #1E1E1E;  /* dark gray */
                    color: blue;
                }

                /* Sidebar text */
                [data-testid="stSidebar"] * {
                    color: blue;
                }

                /* Sidebar header/title */
                [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
                    color: #FFD700;  /* gold */
                }
                </style>
            """,
            unsafe_allow_html=True,
        )
        # Team = st.empty()
        menuSri = [
            "Home",
            "Angelo Matthews",
            "Dhananjaya De Silva",
            "Pathum Nissanka",
            "Dinesh Chandimal",
            "Kamindu Mendis",
            "Kusal Mendis",
            "Prabath Jayasuriya",
            "Jeffrey Vandersay",
            "Lahiru Kumara",
            "Asitha Fernando",
            "Dunith Wellalage",
            "Kasun Rajitha",
        ]
        ChoiceSri = st.sidebar.selectbox("Select a page", menuSri, key="Sri Lanka")
        if ChoiceSri != "Home":
            playerdisplay(ChoiceSri)

    elif choice == "West Indies":
        st.markdown(
            """
                <style>
                /* Sidebar background */
                [data-testid="stSidebar"] {
                    background-color: #1E1E1E;  /* dark gray */
                    color: blue;
                }

                /* Sidebar text */
                [data-testid="stSidebar"] * {
                    color: maroon;
                }

                /* Sidebar header/title */
                [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
                    color: #FFD700;  /* gold */
                }
                </style>
            """,
            unsafe_allow_html=True,
        )
        # Team = st.empty()
        menuWI = [
            "Home",
            "Kraigg Brathwaite",
            "Shai Hope",
            "Brandon King",
            "Roston Chase",
            "Keacy Carty",
            "John Campbell",
            "Kevlon Anderson",
            "Gudakesh Motie",
            "Jomel Warrican",
            "Jayden Seales",
            "Alzarri Joseph",
            "Shamar Joseph",
        ]
        ChoiceWI = st.sidebar.selectbox("Select a page", menuWI, key="Windies")
        if ChoiceWI != "Home":
            playerdisplay(ChoiceWI)

    elif choice == "New Zealand":
        st.markdown(
            """
                <style>
                x    
                
                /* Sidebar background */
                [data-testid="stSidebar"] {
                    background-color: #1E1E1E;  /* dark gray */
                    color: blue;
                }

                /* Sidebar text */
                [data-testid="stSidebar"] * {
                    color: #385482;
                }

                /* Sidebar header/title */
                [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
                    color: #FFD700;  /* gold */
                }
                </style>
            """,
            unsafe_allow_html=True,
        )
        # Team = st.empty()
        menuNZ = [
            "Home",
            "Kane Williamson",
            "Rachin Ravindra",
            "Daryl Mitchell",
            "Henry Nicholls",
            "Mitchell Santner",
            "Tom Latham",
            "Glenn Phillips",
            "Will Young",
            "Michael Bracewell",
            "Ajaz Patel",
            "Kyle Jamieson",
            "Will O'Rourke",
        ]
        ChoiceNZ = st.sidebar.selectbox("Select a page", menuNZ, key="NZ")
        if ChoiceNZ != "Home":
            playerdisplay(ChoiceNZ)

    elif choice == "England":
        st.markdown(
            """
                <style>
                /* Sidebar background */
                [data-testid="stSidebar"] {
                    background-color: #1E1E1E;  /* dark gray */
                    color: blue;
                }

                /* Sidebar text */
                [data-testid="stSidebar"] * {
                    color: red;
                }

                /* Sidebar header/title */
                [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
                    color: #FFD700;  /* gold */
                }
                </style>
            """,
            unsafe_allow_html=True,
        )
        # Team = st.empty()
        menuEng = [
            "Home",
            "Ben Stokes",
            "Ben Duckett",
            "Harry Brook",
            "Joe Root",
            "Zack Crawley",
            "Ollie Pope",
            "Jamie Smith",
            "Brydon Carse",
            "Gus Atkinson",
            "Mark Wood",
            "Jofra Archer",
            "Shoaib Bashir",
        ]
        ChoiceEng = st.sidebar.selectbox("Select a page", menuEng, key="Eng")
        if ChoiceEng != "Home":
            playerdisplay(ChoiceEng)

    elif choice == "Bangladesh":
        st.markdown(
            """
                <style>
                /* Sidebar background */
                [data-testid="stSidebar"] {
                    background-color: #1E1E1E;  /* dark gray */
                }

                /* Sidebar text */
                [data-testid="stSidebar"] * {
                    color: #006A4E;
                }

                /* Sidebar header/title */
                [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
                    color: #FFD700;  /* gold */
                }
                </style>
            """,
            unsafe_allow_html=True,
        )

        # Team = st.empty()
        menuBang = [
            "Home",
            "Jaker Ali",
            "Najmul Hossain Shanto",
            "Litton Das",
            "Mehidy Hasan Miraz",
            "Mominul Haque",
            "Shadman Islam",
            "Taijul Islam",
            "Nahid Rana",
            "Nayeem Hasan",
            "Zakir Hassan",
            "Ebadot Hossain",
            "Taskin Ahmed",
        ]
        ChoiceBang = st.sidebar.selectbox("Select a page", menuBang, key="bang")
        if ChoiceBang != "Home":
            playerdisplay(ChoiceBang)

except Exception as e:
    st.warning(e)
