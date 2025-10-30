import pandas as pd
import random
from datetime import datetime, timedelta
from faker import Faker

class TaxiDataGenerator:
    def __init__(self, rows=300):
        self.rows = rows
        self.fake = Faker()

    def generate_data(self) -> pd.DataFrame:
        data = []
        for _ in range(self.rows):
            pickup_time = self.fake.date_time_this_year()
            drop_time = pickup_time + timedelta(minutes=random.randint(5, 60))
            data.append({
                'TaxiNumber': f"TX-{random.randint(1000,9999)}",
                'DriverName': self.fake.name(),
                'DriverMobile': self.fake.phone_number(),
                'CustomerName': self.fake.name(),
                'CustomerMobile': self.fake.phone_number(),
                'PickupPlace': self.fake.city(),
                'DropPlace': self.fake.city(),
                'Distance_km': round(random.uniform(2, 25), 2),
                'Fare': round(random.uniform(100, 1000), 2),
                'PickupTime': pickup_time,
                'DropTime': drop_time
            })
        df = pd.DataFrame(data)
        return df
g = TaxiDataGenerator()
data =g.generate_data()
new_path = r"C:\Users\DELL\OneDrive\Desktop\Texi_Data"
with pd.ExcelWriter(path = r'data_export.xlsx') as writer:
       data.to_excel(writer , sheet_name= "my_texi_data")

# check the data 

dt = pd.read_excel(r'data_export.xlsx')
print(dt)
"C:\Users\DELL\OneDrive\Desktop\Texi_Data\data_export.xlsx"