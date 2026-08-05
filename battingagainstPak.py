
import pandas as pd
from dataload import DataInLists

listbat, listbowl = DataInLists()

functionlist = [] #a list that will store all the function that will be applied on batters' files


def PlayerID(File): #to extract player's id from csv file
    databat = pd.read_csv(    #reads our csv file in databat dataframe using pandas
        File,
        encoding="ISO-8859-1",#is used to handle/remove special characters( accented letters ) from players id
    )
    return databat.loc[0, "Player ID"]


def PlayerName(File):#to extract player's name from csv file
    databat = pd.read_csv(    #reads our csv file in databat dataframe using pandas
        File,
        encoding="ISO-8859-1",#is used to handle/remove special characters from players name
    )
    return databat.loc[0, "Player Name"]


functionlist.append(PlayerID)
functionlist.append(PlayerName)


def Matches(File):#- Counts unique Test matches against Pakistan 
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]#- Keeps only the rows where the "Opposition" column equals "v Pakistan".
    total_matches = databat["Test ID"].tolist()#creates a list of those match ids that are played against pakistan
    set_matches = set(total_matches)#- Converts the list to a set to eliminate duplicate match IDs.
    return len(set_matches) if len(set_matches) != 0 else "-"


def MatchesInPak(File):#- Counts unique Test matches against Pakistan held in Pakistan
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]#- Keeps only the rows where the "Opposition" column equals "v Pakistan".
    databat = databat[databat["Country_x"] == "Pakistan"]#- Keeps only the rows where the "Country_x" column equals "Pakistan".
    total_matches = databat["Test ID"].tolist()#creates a list of those match ids that are played against pakistan in pakistan
    set_matches = set(total_matches)#- Converts the list to a set to eliminate duplicate match IDs.
    return len(set_matches) if len(set_matches) != 0 else "-"


def MatchesOutsidePak(File):#- Counts unique Test matches against Pakistan held outside Pakistan
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]#- Keeps only the rows where the "Opposition" column equals "v Pakistan".
    databat = databat[databat["Country_x"] != "Pakistan"]#- Keeps only the rows where the "Country_x" column is not equals "Pakistan".
    total_matches = databat["Test ID"].tolist()#creates a list of those match ids that are played against pakistan outside pakistan
    set_matches = set(total_matches)#- Converts the list to a set to eliminate duplicate match IDs.
    return len(set_matches) if len(set_matches) != 0 else "-"


def Runs(File):#This function calculates the total runs scored by a player against Pakistan in Test matches
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    length = len(databat["Runs"])# Number of innings against Pakistan.
    total_runs = 0
    for i in range(length):
        Runs = str(databat.iloc[i]["Runs"])#- Converts each "Runs" value to a string.
        if Runs[-1] == "*": #- Removes the * if the player was not out.
            Runs = Runs[:-1]
        if Runs.isnumeric():#- Checks if the cleaned value is numeric.
            total_runs += int(Runs)

    return total_runs if total_runs != 0 else "-"


functionlist.append(Matches)
functionlist.append(MatchesInPak)
functionlist.append(MatchesOutsidePak)
functionlist.append(Runs)


def Average(File):#This function calculates a player's batting average against Pakistan using their match-by-match data.
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    Innings = 0      #Tracks how many times the player was out.
    total_runs = Runs(File)
    for i in range(len(databat["Runs"])): #Loops through each innings.
        Dismissal = str(databat.iloc[i]["Runs"])
        if not Dismissal.endswith("*"):#- If the "Runs" value does not end with *, the player was out, so Innings is incremented.
            Innings += 1
    if Innings != 0:              #- If the player was out at least once, compute average:
        Avg = total_runs / Innings
        return round(Avg, 2)      #roundoff average till 2dp

    else:                #- If the player was never dismissed, returns "-" to indicate undefined average
        return "-"


functionlist.append(Average)


def StrikeRate(File):
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    length = len(databat["Runs"])# Number of innings against Pakistan.
    total_runs = Runs(File)
    total_balls = 0         #Will accumulate valid ball counts.
    for i in range(length):
        Balls = str(databat.iloc[i]["BF"])#- Converts "BF" (Balls Faced) to string.
        if Balls.isnumeric():             #- Adds to total_balls only if it's numeric (ignores blanks or non-numeric entries).
            total_balls += int(Balls)

    if total_balls != 0:
        SR = (total_runs / total_balls) * 100
        return round(SR, 2)

    else:
        return "-"


functionlist.append(StrikeRate)


def BowlersWhoDismissedThem(File):#This function identifies the unique bowlers who dismissed a player in Test matches against Pakistan.
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    databat["Wicket Taker (Name)"] = databat["Wicket Taker (Name)"].fillna("") #- Replaces any missing values in the "Wicket Taker (Name)" column with an empty string.
    Bowlers = databat["Wicket Taker (Name)"].tolist() #Converts the column to a list.
    Bowlers = list(set(Bowlers))          #remove dulicates
    Bowlers = [bowler for bowler in Bowlers if bowler != ""]#Filters out empty strings (non-dismissals or missing data).
    return Bowlers if len(Bowlers) != 0 else "-"


functionlist.append(BowlersWhoDismissedThem)


def RunsInPakistan(File):
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    databat = databat[databat["Country_x"] == "Pakistan"]
    length = len(databat["Runs"])
    total_runs = 0
    for i in range(length):
        Runs = str(databat.iloc[i]["Runs"])#converts runs in string
        if Runs[-1] == "*":
            Runs = Runs[:-1]
        if Runs.isnumeric():
            total_runs += int(Runs)

    return total_runs


def AverageInPakistan(File):
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    databat = databat[databat["Country_x"] == "Pakistan"]
    Innings = 0
    total_runs = RunsInPakistan(File)
    for i in range(len(databat["Runs"])):
        Dismissal = str(databat.iloc[i]["Runs"])
        if not Dismissal.endswith("*"):
            Innings += 1

    if Innings != 0:
        Avg = total_runs / Innings
        return round(Avg, 2)

    else:
        return "-"


def StrikeRateInPakistan(File):
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    databat = databat[databat["Country_x"] == "Pakistan"]
    length = len(databat["Runs"])
    total_runs = RunsInPakistan(File)
    total_balls = 0
    for i in range(length):
        Balls = str(databat.iloc[i]["BF"])#- Converts "BF" (Balls Faced) to string.
        if Balls.isnumeric():
            total_balls += int(Balls)

    if total_balls != 0:
        SR = (total_runs / total_balls) * 100
        return round(SR, 2)

    else:
        return "-"


functionlist.append(RunsInPakistan)
functionlist.append(AverageInPakistan)
functionlist.append(StrikeRateInPakistan)


def RunsAgainstPakOutsidePak(File):
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    databat = databat[databat["Country_x"] != "Pakistan"]
    length = len(databat["Runs"])
    total_runs = 0
    for i in range(length):
        Runs = str(databat.iloc[i]["Runs"])
        if Runs[-1] == "*":
            Runs = Runs[:-1]
        if Runs.isnumeric():
            total_runs += int(Runs)

    return total_runs


def AverageAgainstPakInTheirCountry(File):
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    databat = databat[databat["Country_x"] != "Pakistan"]
    Innings = 0
    total_runs = RunsAgainstPakOutsidePak(File)
    for i in range(len(databat["Runs"])):
        Dismissal = str(databat.iloc[i]["Runs"])
        if not Dismissal.endswith("*"):
            Innings += 1

    if Innings != 0:
        Avg = total_runs / Innings
        return round(Avg, 2)

    else:
        return "-"


def StrikeRateAgainstPakInTheirCountry(File):
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    databat = databat[databat["Country_x"] != "Pakistan"]
    length = len(databat["Runs"])
    total_runs = RunsAgainstPakOutsidePak(File)
    total_balls = 0
    for i in range(length):
        Balls = str(databat.iloc[i]["BF"])
        if Balls.isnumeric():
            total_balls += int(Balls)

    if total_balls != 0:
        SR = (total_runs / total_balls) * 100
        return round(SR, 2)

    else:
        return "-"


functionlist.append(RunsAgainstPakOutsidePak)
functionlist.append(AverageAgainstPakInTheirCountry)
functionlist.append(StrikeRateAgainstPakInTheirCountry)


def BowlerDismissalTypeHome(File):#This function analyzes how a player was dismissed outside Pakistan in matches against Pakistan,
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    databat = databat[databat["Country_x"] != "Pakistan"]
    bowler_types = databat["Wicket Taker (Type)"].tolist()
    spin = 0
    pace = 0
    for Bowler in bowler_types:
        if pd.isna(Bowler):
            continue
        if "fast" in Bowler.lower():
            pace += 1
        else:
            spin += 1

    return (spin, pace)


def BowlerDismissalTypePakistan(File):#This function analyzes how a player was dismissed in Pakistan in matches against Pakistan, 
    databat = pd.read_csv(
        File,
        encoding="ISO-8859-1",
    )
    databat = databat[databat["Opposition"] == "v Pakistan"]
    databat = databat[databat["Country_x"] == "Pakistan"]
    bowler_types = databat["Wicket Taker (Type)"].tolist()#- Retrieves the "Wicket Taker (Type)" column as a list.
    spin = 0
    pace = 0
    for Bowler in bowler_types:
        if pd.isna(Bowler):#- Skips missing values 
            continue
        if "fast" in Bowler.lower():
            pace += 1
        else:
            spin += 1

    return (spin, pace)


functionlist.append(BowlerDismissalTypeHome)
functionlist.append(BowlerDismissalTypePakistan)
#It applies all your defined functions to each batter's CSV file and compiles the results into a structured pandas DataFrame
matrix = []
for file in listbat:
    temparray = [""] * len(functionlist)#temporary list to hold results for one batter.
    for i in range(len(functionlist)):  #applies each function to the current file
        temparray[i] = functionlist[i](file)
    matrix.append(temparray) #- After all functions are applied, temparray is added to matrix.

BattingAgainstPak = pd.DataFrame(
    matrix,
    columns=[
        "Player ID",
        "Player Name",
        "Matches",
        "MatchesInPakistan",
        "MatchesOutsidePakistan",
        "Runs",
        "Average",
        "Strike Rate",
        "Bowlers Who Dismissed Them",
        "Runs In Pakistan",
        "Average In Pakistan",
        "Strike Rate In Pakistan",
        "Runs Against Pak In Their Country",
        "Average Against Pak In Their Country",
        "Strike Rate Against Pak In Their Country",
        "Bowler Dismissal Type Home (Spin, Pace)",
        "Bowler Dismissal Type Pakistan (Spin, Pace)",
    ],
)

#BattingAgainstPak.to_csv(r"C:\Users\PMLS\OneDrive\Desktop\PF f\bat against pak.csv", index=False, encoding="ISO-8859-1",)
