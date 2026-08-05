# bowiling stats against Pakistan into separate functions, each retarnjng only 1 value
import pandas as pd
from dataload import DataInLists

listbat, listbowl = DataInLists()
functionlist = []


def ReadFile(filename):
    databowl = pd.read_csv(filename, encoding="ISO-8859-1")
    return databowl


def PlayerID(filename):
    databowl = ReadFile(filename)
    return databowl.loc[0, "Player ID"]


def PlayerName(filename):
    databowl = ReadFile(filename)
    return databowl.loc[0, "Player Name"]


functionlist.append(PlayerID)
functionlist.append(PlayerName)


def OversToDecimal(Over):#This function OversToDecimal(Over) converts a cricket over into a decimal which is useful for calculations of strike rate.
    stringovers = str(Over)
    if not stringovers.isalpha():#- Skips inputs like non-numeric values
        if "." in stringovers:
            over, balls = stringovers.split(".")#Splits the string at the decimal point.
            x = float(over) + float(balls) / 6  #converts over and ball into float - Adds balls / 6 to over to get the decimal equivalent.
            return x
        return float(stringovers)
    return 0


def PakistanData(filename):
    databowl = ReadFile(filename)
    databowl.columns = databowl.columns.str.strip()
    pak_df = databowl[
        databowl["Opposition"].str.strip().str.lower() == "v pakistan"
    ].copy()
    pak_df["Wkts"] = pd.to_numeric(pak_df["Wkts"], errors="coerce")
    pak_df["Runs"] = pd.to_numeric(pak_df["Runs"], errors="coerce")
    pak_df["Overs"] = pak_df["Overs"].apply(OversToDecimal)
    return pak_df


def MatchesVsPakistan(filename):
    pak_df = PakistanData(filename)
    col = pak_df["Test ID"].unique().tolist()
    return len(col)


def WicketsVsPakistan(filename):
    pak_df = PakistanData(filename)
    return int(pak_df["Wkts"].sum())


def RunsVsPakistan(filename):
    pak_df = PakistanData(filename)
    return int(pak_df["Runs"].sum())  # Not in list


def StrikeRateVsPakistan(filename):
    pak_df = PakistanData(filename)
    total_wickets = pak_df["Wkts"].sum()
    total_balls = pak_df["Overs"].sum() * 6
    return round(total_balls / total_wickets, 2) if total_wickets > 0 else "-"


def AverageVsPakistan(filename):
    pak_df = PakistanData(filename)
    total_wickets = pak_df["Wkts"].sum()
    total_runs = pak_df["Runs"].sum()
    return round(total_runs / total_wickets, 2) if total_wickets > 0 else "-"


functionlist.append(MatchesVsPakistan)
functionlist.append(WicketsVsPakistan)
functionlist.append(StrikeRateVsPakistan)
functionlist.append(AverageVsPakistan)


def EconomyVsPakistan(filename):
    TotalRuns = RunsVsPakistan(filename)
    pak_df = PakistanData(filename)
    totalovers = 0
    length = len(pak_df["Runs"])
    # print(pak_df)
    for i in range(length):
        totalovers += pak_df.iloc[i]["Overs"]

    if totalovers != 0:
        Econ = TotalRuns / totalovers
        return round(Econ, 2)
    else:
        return "-"


functionlist.append(EconomyVsPakistan)


def Maidens(filename):
    pak_df = PakistanData(filename)
    pak_df["Mdns"] = pd.to_numeric(pak_df["Mdns"], errors="coerce")
    Maidens = pak_df["Mdns"].sum()
    return Maidens


functionlist.append(Maidens)


def MatchesInPak(filename):
    pak_df = PakistanData(filename)
    pak_df = pak_df[pak_df["Country_x"] == "Pakistan"]
    col = pak_df["Test ID"].unique().tolist()
    return len(col)


def MatchesOutsidePakistan(filename):
    pak_df = PakistanData(filename)
    pak_df = pak_df[pak_df["Country_x"] != "Pakistan"]
    col = pak_df["Test ID"].unique().tolist()
    return len(col)


def WicketsInPakistan(filename):
    pak_df = PakistanData(filename)
    pak_df = pak_df[pak_df["Country_x"] == "Pakistan"]
    Wickets = pak_df["Wkts"].sum()
    return Wickets


def WicketsOutsidePakistan(filename):
    pak_df = PakistanData(filename)
    pak_df = pak_df[pak_df["Country_x"] != "Pakistan"]
    Wickets = pak_df["Wkts"].sum()
    return Wickets


def SRInPak(filename):
    pak_df = PakistanData(filename)
    pak_df = pak_df[pak_df["Country_x"] == "Pakistan"]
    total_balls = pak_df["Overs"].sum() * 6
    total_wickets = WicketsInPakistan(filename)
    return round(total_balls / total_wickets, 2) if total_wickets > 0 else "-"


def SROutsidePak(filename):
    pak_df = PakistanData(filename)
    pak_df = pak_df[pak_df["Country_x"] != "Pakistan"]
    total_balls = pak_df["Overs"].sum() * 6
    total_wickets = WicketsOutsidePakistan(filename)
    return round(total_balls / total_wickets, 2) if total_wickets > 0 else "-"


def AvgInPak(filename):
    pak_df = PakistanData(filename)
    pak_df = pak_df[pak_df["Country_x"] == "Pakistan"]
    runs = pak_df["Runs"].sum()
    total_wickets = WicketsInPakistan(filename)
    return round(runs / total_wickets, 2) if total_wickets > 0 else "-"


def AvgOutsidePak(filename):
    pak_df = PakistanData(filename)
    pak_df = pak_df[pak_df["Country_x"] != "Pakistan"]
    runs = pak_df["Runs"].sum()
    total_wickets = WicketsOutsidePakistan(filename)
    return round(runs / total_wickets, 2) if total_wickets > 0 else "-"


functionlist.append(MatchesInPak)
functionlist.append(MatchesOutsidePakistan)
functionlist.append(WicketsInPakistan)
functionlist.append(WicketsOutsidePakistan)
functionlist.append(SRInPak)
functionlist.append(SROutsidePak)
functionlist.append(AvgInPak)
functionlist.append(AvgOutsidePak)

matrix = []
for file in listbowl:
    temp = [""] * len(functionlist)
    for i in range(len(functionlist)):
        temp[i] = functionlist[i](file)
    matrix.append(temp)

dataframe = pd.DataFrame(
    matrix,
    columns=[
        "PlayerID",
        "PlayerName",
        "MatchesVsPakistan",
        "WicketsVsPakistan",
        "SRVsPakistan",
        "AvgVsPakistan",
        "EconomyVsPakistan",
        "Maidens",
        "MatchesInPak",
        "Matches Outside Pak",
        "Wickets in Pakistan",
        "Wickets Outside Pakistan",
        "SR In Pak",
        "SR outside Pak",
        "AvgInPak",
        "AvgOutsidePak",
    ],
)

#dataframe.to_csv(r"C:\Users\PMLS\OneDrive\Desktop\PF f\bowl against pak.csv", index = False, encoding="ISO-8859-1")
