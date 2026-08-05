import pandas as pd
from dataload import DataInLists#- DataInLists() is a custom function (from dataload.py) that returns two lists:
#- listbat: list of file paths for batters' data.
#- listbowl: list of file paths for bowlers' data


listbat, listbowl = DataInLists()

def Batters(Playername):#- Purpose: Given a Playername, it returns the file path of that batter's data
    Players = {}
    for file in listbat:
        databat = pd.read_csv(file, encoding="ISO-8859-1")
        name = databat.loc[0, "Player Name"].title()
        Players[name] = file #key player name value their file path

    return Players[Playername]

def Bowlers(Playername):
    Players = {}
    for file in listbowl:
        databowl = pd.read_csv(file, encoding="ISO-8859-1")
        name = databowl.loc[0, "Player Name"].title()
        Players[name] = file

    return Players[Playername]