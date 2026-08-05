import pandas as pd
from dataload import DataInLists

#AvgRunsInAGround = pd.read_csv(r"C:\Users\Mohammad Mehdi\Desktop\PF Project\Phase 2\Ground3.csv", encoding="ISO-8859-1")

listbat, listbowl = DataInLists()
functionlist = []
def Name(Filepath):
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    Name = databat.loc[0, "Player Name"]
    return Name.title()

def ID(Filepath):
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    ID = databat.loc[0, "Player ID"]
    return ID

functionlist.append(Name)
functionlist.append(ID)

def GetTotalRuns(Filepath):
    total = 0
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    length = len(databat["Runs"])
    for i in range(length):
        runs = databat.loc[i, "Runs"]
        if str(runs)[-1] == "*":
            runs = runs[:-1]
        try:
            total += int(runs)
        except ValueError:
            continue
    return total

functionlist.append(GetTotalRuns)

def GetAvg(Filepath):#batting averag
    total_innings = 0
    totalruns = GetTotalRuns(Filepath)
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    length = len(databat["Runs"])
    for i in range(length):
        runs = str(databat.loc[i, "Runs"])
        if not runs.isalpha() and runs[-1] != "*":
            total_innings += 1

    avg = totalruns / total_innings
    return avg

functionlist.append(GetAvg)

def Highest(Filepath):
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    databat["Runs"] = databat["Runs"].astype(str)
    databat["Runs"] = pd.to_numeric(databat["Runs"].str.replace("*", "", regex=False), errors="coerce")
    top_row = databat.loc[databat["Runs"].idxmax()]

    return top_row

def HighestRuns(Filepath):
    top = Highest(Filepath)
    score = top["Runs"]
    
    return int(score)

def HighestAgainst(Filepath):
    top = Highest(Filepath)
    Opp = top["Opposition"]
    
    return Opp

functionlist.append(HighestRuns)
functionlist.append(HighestAgainst)

def GetStrikeRate(Filepath):
    total_balls = 0
    totalruns = GetTotalRuns(Filepath)
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    length = len(databat["BF"])
    for i in range(length):
        balls = databat.loc[i, "BF"]
        try:
            total_balls += int(balls)
        except ValueError:
            continue

    SR = (totalruns / total_balls) * 100
    return SR

functionlist.append(GetStrikeRate)

def RunsAtHome(Filepath):
    Runshome = 0
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    length = len(databat["Runs"])
    for i in range(length):
        runs = databat.loc[i, "Runs"]
        if str(runs)[-1] == "*":
            runs = runs[:-1]
        try:
            if databat.loc[i, "Home/Away"] == "home":
                Runshome += int(runs)
        except ValueError:
            continue

    return Runshome

def RunsAway(Filepath):
    AwayRuns = GetTotalRuns(Filepath) - RunsAtHome(Filepath)
    return AwayRuns

functionlist.append(RunsAtHome)
functionlist.append(RunsAway)

def RunsAgainstPakistan(Filepath):
    TotalRuns = 0
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    OppList = databat["Opposition"].unique().tolist()
    if "v Pakistan" not in OppList:
        return "None"
    else:
        length = len(databat["Opposition"])
        for i in range(length):
            opp = databat.loc[i, "Opposition"]
            if opp == "v Pakistan":
                runs = str(databat.loc[i, "Runs"])
                if not runs.isalpha():
                    if runs[-1] == "*":
                        runs = runs[:-1]
                    TotalRuns += int(runs)

        return TotalRuns
    
#functionlist.append(RunsAgainstPakistan)
def Total50s(Filepath):
    fifties = 0
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    for i in range(len(databat["Runs"])):
        runs = databat.loc[i, "Runs"]
        if str(runs)[-1] == "*":
            runs = runs[:-1]
        try:
            if 100 > int(runs) >= 50:
                fifties += 1
        except ValueError:
            continue
    
    return fifties

def Total100s(Filepath):
    hundreds = 0
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    for i in range(len(databat["Runs"])):
        runs = databat.loc[i, "Runs"]
        if str(runs)[-1] == "*":
            runs = runs[:-1]
        try:
            if int(runs) >= 100:
                hundreds += 1
        except ValueError:
            continue
    
    return hundreds

functionlist.append(Total50s)
functionlist.append(Total100s)

def Total_Fours(Filepath):
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    databat["4s"] = pd.to_numeric(databat["4s"], errors="coerce")
    total = databat["4s"].sum()
    return total

def Total_Sixes(Filepath):
    databat = pd.read_csv(Filepath, encoding="ISO-8859-1")
    databat["6s"] = pd.to_numeric(databat["6s"], errors="coerce")
    total = databat["6s"].sum()
    return total

functionlist.append(Total_Fours)
functionlist.append(Total_Sixes)

matrix = []
for file in listbat:
    temparray = [""] * len(functionlist)
    for i in range(len(functionlist)):
        val = functionlist[i](file)
        temparray[i] = val
    matrix.append(temparray)

dataframe = pd.DataFrame(matrix, columns=["Name", "ID", "Career Runs", "Average", "Highest Score", "Team against High Score", "Strike Rate", "Home Runs", "Away Runs", "Fifties", "Hundreds", "Total Fours", "Total Sixes"])
#print(dataframe.head())
#dataframe.to_csv(r"C:\Users\PMLS\OneDrive\Desktop\PF Zip\basic batting stats.csv", index=False, encoding="ISO-8859-1")