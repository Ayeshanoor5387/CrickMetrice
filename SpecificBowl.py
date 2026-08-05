import pandas as pd
from dataload import DataInLists
import re

listbat, listbowl = DataInLists()

functionlist = []


def safe_to_datetime(date_series):
    # Try automatic parsing first
    dt_series = pd.to_datetime(date_series, errors="coerce")
    # If there are still NaT values, try another format
    mask = dt_series.isna()
    if mask.any():
        dt_series[mask] = pd.to_datetime(
            date_series[mask], format="%d-%b-%y", errors="coerce"
        )
    return dt_series


def OversToDecimal(Over):
    stringovers = str(Over)
    if "." in stringovers:
        over, balls = stringovers.split(".")
        return int(over) + int(balls) / 6
    return float(stringovers)


def playerID(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    playerid = databowl.loc[0, "Player ID"]
    return playerid


def playerName(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    playername = databowl.loc[0, "Player Name"]
    return playername


functionlist.append(playerID)
functionlist.append(playerName)


def WktsAtHome(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "home"]
    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    HomeWickets = databowl["Wkts"].sum()
    return int(HomeWickets)


def WktsAway(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "away"]
    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    AwayWickets = databowl["Wkts"].sum()
    return int(AwayWickets)


functionlist.append(WktsAtHome)
functionlist.append(WktsAway)

def WktsSpin(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["pace/spin"] == "spin"]
    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    HomeWickets = databowl["Wkts"].sum()
    return int(HomeWickets)

def WktsPace(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["pace/spin"] == "pace"]
    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    HomeWickets = databowl["Wkts"].sum()
    return int(HomeWickets)

functionlist.append(WktsSpin)
functionlist.append(WktsPace)

def RunsConcededHome(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "home"]
    databowl["Runs"] = pd.to_numeric(databowl["Runs"], errors="coerce")
    Total = databowl["Runs"].sum()

    return Total


def RunsConcededAway(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "away"]
    databowl["Runs"] = pd.to_numeric(databowl["Runs"], errors="coerce")
    Total = databowl["Runs"].sum()

    return Total

functionlist.append(RunsConcededHome)
functionlist.append(RunsConcededAway)

def AvgHome(Filename):
    HomeRuns = RunsConcededHome(Filename)
    HomeWickets = WktsAtHome(Filename)
    if HomeWickets != 0:
        Avg = HomeRuns / HomeWickets
        return Avg
    else:
        return "-"


def AvgAway(Filename):
    HomeRuns = RunsConcededAway(Filename)
    HomeWickets = WktsAway(Filename)
    if HomeWickets != 0:
        Avg = HomeRuns / HomeWickets
        return Avg
    else:
        return "-"


functionlist.append(AvgHome)
functionlist.append(AvgAway)


def SRHome(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "home"]
    totalballs = 0
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            overs_decimal = OversToDecimal(databowl.iloc[i]["Overs"])
            totalballs += int(overs_decimal * 6)
        except ValueError:
            continue

    HomeWickets = WktsAtHome(Filename)
    if HomeWickets != 0:
        SR = totalballs / HomeWickets
        return SR
    else:
        return "-"


def SRAway(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "away"]
    totalballs = 0
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            overs_decimal = OversToDecimal(databowl.iloc[i]["Overs"])
            totalballs += int(overs_decimal * 6)
        except ValueError:
            continue

    AwayWickets = WktsAway(Filename)
    if AwayWickets != 0:
        SR = totalballs / AwayWickets
        return SR
    else:
        return "-"


functionlist.append(SRHome)
functionlist.append(SRAway)


def EconomyHome(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "home"]
    totalovers = 0
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            totalovers += OversToDecimal(databowl.iloc[i]["Overs"])
        except ValueError:
            continue

    totalruns = RunsConcededHome(Filename)
    if totalovers != 0:
        EconomyRate = totalruns / totalovers
        return EconomyRate
    else:
        return "-"


def EconomyAway(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "away"]
    totalovers = 0
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            totalovers += OversToDecimal(databowl.iloc[i]["Overs"])
        except ValueError:
            continue

    totalruns = RunsConcededAway(Filename)
    if totalovers != 0:
        EconomyRate = totalruns / totalovers
        return EconomyRate
    else:
        return "-"


functionlist.append(EconomyHome)
functionlist.append(EconomyAway)


def SRSpin2020(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[
        (safe_to_datetime(databowl["Start Date"]) >= pd.Timestamp("2020-01-01"))
        & (databowl["pace/spin"] == "spin")
    ]
    totalballs = 0
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            overs_decimal = OversToDecimal(databowl.iloc[i]["Overs"])
            totalballs += int(overs_decimal * 6)
        except ValueError:
            continue

    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    spin_wickets = databowl["Wkts"].sum()
    if spin_wickets != 0:
        SR = totalballs / spin_wickets
        return SR
    else:
        return "-"


def SRPace2020(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[
        (safe_to_datetime(databowl["Start Date"]) >= pd.Timestamp("2020-01-01"))
        & (databowl["pace/spin"] == "pace")
    ]
    totalballs = 0
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            overs_decimal = OversToDecimal(databowl.iloc[i]["Overs"])
            totalballs += int(overs_decimal * 6)
        except ValueError:
            continue

    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    pace_wickets = databowl["Wkts"].sum()
    if pace_wickets != 0:
        SR = totalballs / pace_wickets
        return SR
    else:
        return "-"


functionlist.append(SRSpin2020)
functionlist.append(SRPace2020)


def EconomySpin2020(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[
        (safe_to_datetime(databowl["Start Date"]) >= pd.Timestamp("2020-01-01"))
        & (databowl["pace/spin"] == "spin")
    ]
    totalovers = 0
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            totalovers += OversToDecimal(databowl.iloc[i]["Overs"])
        except ValueError:
            continue

    databowl["Runs"] = pd.to_numeric(databowl["Runs"], errors="coerce")

    totalruns = databowl["Runs"].sum()
    if totalovers != 0:
        EconomyRate = totalruns / totalovers
        return EconomyRate
    else:
        return "-"


def EconomyPace2020(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[
        (safe_to_datetime(databowl["Start Date"]) >= pd.Timestamp("2020-01-01"))
        & (databowl["pace/spin"] == "pace")
    ]
    totalovers = 0
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            totalovers += OversToDecimal(databowl.iloc[i]["Overs"])
        except ValueError:
            continue
    
    databowl["Runs"] = pd.to_numeric(databowl["Runs"], errors="coerce")

    totalruns = databowl["Runs"].sum()
    if totalovers != 0:
        EconomyRate = totalruns / totalovers
        return EconomyRate
    else:
        return "-"


functionlist.append(EconomySpin2020)
functionlist.append(EconomyPace2020)


def AvgSpin2020(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[
        (safe_to_datetime(databowl["Start Date"]) >= pd.Timestamp("2020-01-01"))
        & (databowl["pace/spin"] == "spin")
    ]
    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    databowl["Runs"] = pd.to_numeric(databowl["Runs"], errors="coerce")
    spin_wickets = databowl["Wkts"].sum()
    totalruns = databowl["Runs"].sum()
    if spin_wickets != 0:
        Avg = totalruns / spin_wickets
        return Avg
    else:
        return "-"


def AvgPace2020(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[
        (safe_to_datetime(databowl["Start Date"]) >= pd.Timestamp("2020-01-01"))
        & (databowl["pace/spin"] == "pace")
    ]
    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    databowl["Runs"] = pd.to_numeric(databowl["Runs"], errors="coerce")

    pace_wickets = databowl["Wkts"].sum()
    totalruns = databowl["Runs"].sum()
    if pace_wickets != 0:
        Avg = totalruns / pace_wickets
        return Avg
    else:
        return "-"


functionlist.append(AvgSpin2020)
functionlist.append(AvgPace2020)


def RightHand_LeftHand_Wkts(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[pd.notna(databowl["Victim Type(s)"])]
    right_hand_wkts = 0
    left_hand_wkts = 0

    for i, row in databowl.iterrows():
        # Get the victim types string
        vtypes_raw = str(row["Victim Type(s)"]).lower()

        # Remove spaces and fix formatting errors
        vtypes_clean = re.sub(r"[\s_]*hand[\s_]*", "_hand", vtypes_raw)
        vtypes_clean = re.sub(r"[\s,]+", ",", vtypes_clean).strip(",")

        # Split into list
        types = [v.strip() for v in vtypes_clean.split(",") if v.strip()]

        # Count wickets
        for type in types:
            if (
                type == "right_hand"
                or type == "right_hand_bat"
                or type == "righthand"
                or type == "right_handbat"
            ):
                right_hand_wkts += 1
            elif (
                type == "left_hand"
                or type == "left_hand_bat"
                or type == "lefthand"
                or type == "left_handbat"
            ):
                left_hand_wkts += 1

    return right_hand_wkts, left_hand_wkts

def MaidensAtHome(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "home"]
    databowl["Mdns"] = pd.to_numeric(databowl["Mdns"], errors="coerce")
    HomeMaidens = databowl["Mdns"].sum()
    return int(HomeMaidens)


def MaidensAway(Filename):
    databowl = pd.read_csv(Filename, encoding="ISO-8859-1")
    databowl = databowl[databowl["Home/Away"] == "away"]
    databowl["Mdns"] = pd.to_numeric(databowl["Mdns"], errors="coerce")
    AwayMaidens = databowl["Mdns"].sum()
    return int(AwayMaidens)


functionlist.append(MaidensAtHome)
functionlist.append(MaidensAway)


def MaidensSpin2020(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[
        (safe_to_datetime(databowl["Start Date"]) >= pd.Timestamp("2020-01-01"))
        & (databowl["pace/spin"] == "spin")
    ]
    databowl["Mdns"] = pd.to_numeric(databowl["Mdns"], errors="coerce")
    spin_maidens = databowl["Mdns"].sum()
    return int(spin_maidens)


def MaidensPace2020(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    databowl = databowl[
        (safe_to_datetime(databowl["Start Date"]) >= pd.Timestamp("2020-01-01"))
        & (databowl["pace/spin"] == "pace")
    ]
    databowl["Mdns"] = pd.to_numeric(databowl["Mdns"], errors="coerce")
    pace_maidens = databowl["Mdns"].sum()
    return int(pace_maidens)


functionlist.append(MaidensSpin2020)
functionlist.append(MaidensPace2020)

matrix = []
for file in listbowl:
    bowllist = [""] * len(functionlist)
    for i in range(len(functionlist)):
        temp = functionlist[i](file)
        bowllist[i] = temp

    matrix.append(bowllist)

dataframe = pd.DataFrame(
    matrix,
    columns=[
        "Player ID",
        "player_name",
        "Wkts at Home",
        "Wkts Away",
        "WktsSpin",
        "WktsPace",
        "Runs Conceded Home",
        "Runs Conceded Away",
        "Avg at Home",
        "Avg Away",
        "SR at Home",
        "SR Away",
        "Econ at Home",
        "Econ Away",
        "SR Spin 2020",
        "SR Pace 2020",
        "Econ Spin 2020",
        "Econ Pace 2020",
        "Avg Spin 2020",
        "Avg Pace 2020",
        "Maidens at Home",
        "Maidens Away",
        "Maidens Spin 2020",
        "Maidens Pace 2020",
    ],
)

#dataframe.to_csv(r"C:\Users\PMLS\OneDrive\Desktop\PF f\bowling specific csv.csv", index=False, encoding="ISO-8859-1")