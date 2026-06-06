import pandas as pd
a={'UP':{'Schools':300,'Hospitals':200,'Hotels':250},'GOA':{'Schools':400,'Hospitals':350,'Hotels':280},'MP':{'Schools':470,'Hospitals':320,'Hotels':980},'ASSAM':{'Schools':560,'Hospitals':250,'Hotels':290},'BIHAR':{'Schools':800,'Hospitals':390,'Hotels':130},'RAJSTHAN':{'Schools':600,'Hospitals':950,'Hotels':480},'DELHI':{'Schools':900,'Hospitals':750,'Hotels':580}}
b=pd.DataFrame(a).T
print(b)
print(b.head(2))
