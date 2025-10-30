import pandas as pd 
data = pd.read_excel(r'data_export.xlsx')
df = pd.DataFrame(data)
# average distance per customer 
avg_distance = df.groupby('CustomerName')['Distance_km'].mean().sort_values()
customer_with_cc1 = df[df['CustomerMobile'].str.startswith("+1")][['CustomerName']]
df['driving_hours'] =    (pd.to_datetime(df['DropTime']) - pd.to_datetime(df['PickupTime']))
driving_exp =  df.groupby('DriverName')['driving_hours'].sum()/60
print(driving_exp)