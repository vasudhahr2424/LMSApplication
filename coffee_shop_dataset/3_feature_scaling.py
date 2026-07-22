import pandas as pd
from sklearn.preprocessing import MinMaxScaler,StandardScaler
df=pd.read_csv("coffee_step2." \
"csv")
print("---STEP5:MINMAX NORMALIZATION (Scale to 0-1)---")
min_max_scaler=MinMaxScaler()
Cups_Scaled=min_max_scaler.fit_transform(df[['Cups_Sold_Cleaned']]) 
df['cups_MinMax']=Cups_Scaled
print("---STEP 6:Z-SCORE STANDARDIZATION(Men=0,StdDev=1)---")
standard_scaler=StandardScaler()
temp_scaled=standard_scaler.fit_transformat(df[['temperature_Cleaned']])
df['Temp_standardized']=temp_scaled
print(df[['Day','Cups_Sold_Cleaned','Cups_MinMax','Temperature_Cleaner','Temp_standardized']])
df.to_csv('coffee_step3.csv',index=False)