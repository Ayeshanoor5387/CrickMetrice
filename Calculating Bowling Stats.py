import pandas as pd
from Calculating_Total_stats import DataInLists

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

def OversToDecimal(Over):
    stringovers = str(Over)
    if "." in stringovers:
        over, balls = stringovers.split('.')
        return int(over) + int(balls)/6
    return float(stringovers)

def TotalWickets(filename):
    WicketTotal = 0
    databowl = ReadFile(filename)
    length = len(databowl["Wkts"])
    for i in range(length):
        try:
            WicketTotal += int(databowl.loc[i, "Wkts"])
        except ValueError:
            continue
        
    return WicketTotal

functionlist.append(TotalWickets)

def RunsConceded(filename):
    totalruns = 0
    databowl = ReadFile(filename)
    for i in range(len(databowl["Runs"])):
        try:
            totalruns += int(databowl.loc[i, "Runs"])
        except ValueError:
            continue

    return totalruns

functionlist.append(RunsConceded)

def Economy(filename):
    databowl = ReadFile(filename)
    totalovers = 0
    totalruns = RunsConceded(filename)
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            totalovers += (OversToDecimal(databowl.loc[i, "Overs"]))
        except ValueError:
            continue

    economy = totalruns/totalovers
    return economy

functionlist.append(Economy)

def StrikeRate(filename):
    databowl = ReadFile(filename)
    totalovers = 0
    wickets = TotalWickets(filename)
    length = len(databowl["Overs"])
    for i in range(length):
        try:
            totalovers += OversToDecimal(databowl.loc[i, "Overs"])
        except ValueError:
            continue

    balls = totalovers * 6
    if wickets != 0:
        SR = balls/wickets
        return SR
    return ""

functionlist.append(StrikeRate)

def Avg(filename):
    Runs = RunsConceded(filename)
    Wickets = TotalWickets(filename)
    if Wickets != 0:
        average = Runs/Wickets
        return average
    return ""

functionlist.append(Avg)

def BestFigures(filename):
    databowl = ReadFile(filename)
    databowl.columns = databowl.columns.str.strip()
    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    maxwickets = databowl["Wkts"].max()
    best = databowl[databowl["Wkts"] == maxwickets]
    runs = best["Runs"].min()
    return maxwickets, runs
    
def BestFigValue(filename):
    wickets, runs = BestFigures(filename)
    BestFigure = str(int(wickets)) + " \ " + str(runs)
    return BestFigure

def BestAgainst(filename):
    databowl = ReadFile(filename)
    databowl["Wkts"] = pd.to_numeric(databowl["Wkts"], errors="coerce")
    databowl["Runs"] = pd.to_numeric(databowl["Runs"], errors="coerce")
    databowl.columns = databowl.columns.str.strip()
    wickets, runs = BestFigures(filename)
    best = databowl[(databowl["Wkts"] == float(wickets)) & (databowl["Runs"] == float(runs))]
    Team = best["Opposition"].iloc[0].strip()
    return Team

functionlist.append(BestFigValue)
functionlist.append(BestAgainst)

def Fifers(filename):
    fives = 0
    databowl = ReadFile(filename)
    length = len(databowl["Wkts"])
    for i in range(length):
        try:
            wickets = databowl.loc[i, "Wkts"]
            if int(wickets) >= 5:
                fives += 1
        except ValueError:
            continue
        
    return fives

functionlist.append(Fifers)

def Maidens(filename):
    databowl = ReadFile(filename)
    databowl["Mdns"] = pd.to_numeric(databowl["Mdns"], errors="coerce")
    total = databowl["Mdns"].sum()
    return total

functionlist.append(Maidens)

matrix = []
for file in listbowl:
    bowllist = [""] * len(functionlist)
    for i in range(len(functionlist)):
        temp = functionlist[i](file)
        bowllist[i] = temp

    matrix.append(bowllist)

"""for row in matrix:
    print(row)"""

dataframe = pd.DataFrame(matrix, columns=["Player ID", "Player Name", "Total Wickets", "Runs Conceded", "Economy", "SR", "AVG", "BestFigs", "TeamAgainst", "Fifers", "Maidens"])
#dataframe.to_csv(r"C:\Users\PMLS\OneDrive\Desktop\PF Zip\basic bowling stats.csv", index=False, encoding="ISO-8859-1")   