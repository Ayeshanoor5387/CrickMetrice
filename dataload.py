import os

def DataInLists():
    listbat = [] #all paths of batters files
    listbowl = []#all paths of bowlwers files

    batters = r"C:\Users\HAMMAD\Desktop\PF f\All Batters"#path of all batters folder in raw string form
    bowlers = r"C:\Users\HAMMAD\Desktop\PF f\All Bowlers"#path of all bowlers folder in raw string form

    for file in os.listdir(batters):#taking all files of batters one by one
        pathbat = os.path.join(batters, file)#creating paths of those files
        listbat.append(pathbat)#adding thoes paths in listbat

    for file in os.listdir(bowlers):#taking all files of bowlers one by one
        pathbowl = os.path.join(bowlers, file)#creating paths of those file
        listbowl.append(pathbowl)#adding thoes paths in listbowl
    
    return listbat, listbowl#returning the newly created lists

listbat, listbowl = DataInLists()#This line calls the function DataInLists() and unpacks its return values into two variables -> tuple unpacking


