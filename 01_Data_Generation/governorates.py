import os
import pandas as pd

governorates_data = [ 

    ( 1 , 'Cairo' , 'Greater Cairo' , 3085 ) ,
    ( 2 , 'Giza' , 'Greater Cairo' , 13184  ) ,
    ( 3 , 'Alexandria' , 'Delta' , 2879 ) ,
    ( 4 , 'Qalyubia', "Delta", 1124),
    ( 5 , 'Beheira', "Delta", 9826),
    ( 6 , 'Kafr El Sheikh', "Delta", 3437),
    ( 7 , 'Gharbia', 'Delta', 1943),
    ( 8 , 'Monufia', 'Delta', 2543),
    ( 9 , 'Dakahlia', 'Delta', 3538),
    ( 10 , 'Damietta', 'Delta', 910),
    ( 11 , 'Sharqia', 'Delta', 4911),
    ( 12 , 'Port Said', 'Canal', 1345),
    ( 13 , 'Ismailia', 'Canal', 5067),
    ( 14 , 'Suez', 'Canal', 9002),
    ( 15 , 'North Sinai', 'Sinai', 27564),
    ( 16 , 'South Sinai', 'Sinai', 31272),
    ( 17 , 'Red Sea', "Red Sea", 203685),
    ( 18 , 'New Valley', 'Upper Egypt', 440098),
    ( 19 , 'Matrouh', 'Western Desert', 212112),
    ( 20 , 'Fayoum', 'Upper Egypt', 6068),
    ( 21 , 'Beni Suef', 'Upper Egypt', 10954),
    ( 22 , 'Minya', 'Upper Egypt', 32279),
    ( 23 , 'Assiut', 'Upper Egypt', 25926),
    ( 24 , 'Sohag', 'Upper Egypt', 11218),
    ( 25 , 'Qena', 'Upper Egypt', 10798),
    ( 26 , 'Luxor', 'Upper Egypt', 2960),
    ( 27 , 'Aswan', 'Upper Egypt', 62726)     
    ]


columns = ['Governorate_id' , 'Governorate_name' , 'Region' , 'Area_km2' ] 

df = pd.DataFrame(governorates_data , columns = columns)

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'governorates.xlsx')
df.to_excel(output_path , index = False)

print("Governorates data has been written to governorates.xlsx")
print(df)

print('\nTotal Rows:' , len(df)) 
