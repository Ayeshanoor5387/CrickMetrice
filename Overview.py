import pandas as pd
from Calculating_Total_stats import DataInLists

listBat, listBowl = DataInLists()

Matrix = []
for file in listBat+listBowl:
    data = pd.read_csv(file, encoding='ISO-8859-1')
    TempArray = [""] * 8
    TempArray[0] = data.loc[1, "Player ID"]
    TempArray[1] = data.loc[1, "Player Name"]
    if TempArray not in Matrix:
        Matrix.append(TempArray)

dataframe = pd.DataFrame(Matrix, columns=["Player ID", "Player Name", "age", "Team", "Total Test Played", "role", "batting style", "bowling style"])

#dataframe.to_csv(r"C:\Users\Mohammad Mehdi\Desktop\PF Project\Phase 2\Overview.csv", index=False, encoding='ISO-8859-1')
#- Reads each CSV file.
#- Creates a temporary array TempArray with 8 slots (for 8 columns).
#- Fills only the first two slots:
#- Player ID from row 1
# Player Name from row 1
# Checks if this player is already in Matrix to avoid duplicates.
# Appends the array to Matrix.
