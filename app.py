import streamlit as st
import pandas as pd
import os
import warnings

warnings.filterwarnings("ignore")

# Load Excel Data (Standalone Function)

def load_excel_data(file_path):
    if not os.path.exists(file_path):
        st.warning("File not found")
    df = pd.read_excel(file_path)
    df['PickupTime'] = pd.to_datetime(df['PickupTime'], errors='coerce')
    df['DropTime'] = pd.to_datetime(df['DropTime'], errors='coerce')
    return df

#  Creating texi data manager class for (Filtering and Views)

class TaxiDataManager:
    def filter_data(self, df, year, month, driver, car):
        if df.empty:
            return df
        result = df.copy()
        if year != "All":
            result = result[result['PickupTime'].dt.year == int(year)]
        if month != "All":
            month_num = pd.to_datetime(month, format='%B').month
            result = result[result['PickupTime'].dt.month == month_num]
        if driver != "All":
            result = result[result['DriverName'] == driver]
        if car != "All":
            result = result[result['TaxiNumber'] == car]
        return result

    def select_view(self, df, view):
        view = view.lower()
        if view == "driver":
            cols = ['DriverName','DriverMobile','TaxiNumber','PickupPlace','DropPlace','PickupTime','DropTime','Distance_km','Fare']
        elif view == "customer":
            cols = ['CustomerName','CustomerMobile','PickupPlace','DropPlace','PickupTime','DropTime','Distance_km','Fare']
        elif view == "car":
            cols = ['TaxiNumber','DriverName','PickupPlace','DropPlace','PickupTime','DropTime','Distance_km','Fare']
        else:
            return df
        return df[[i for i in cols if i in df.columns]]

# Streamlit App
st.set_page_config(page_title="Taxi Data Dashboard", layout="wide")
st.title("🚖 Taxi Data Dashboard")

# Give excel file 
file_path = st.text_input("Enter Excel File Path (use r'path'):", r"C:\Users\DELL\OneDrive\Desktop\Texi_Data\data_export.xlsx")

if file_path:
    df = load_excel_data(file_path)
    manager = TaxiDataManager()

    if not df.empty:
        st.sidebar.header("Filters")

        # Year & Month dropdowns
        years = ["All"] + sorted(df['PickupTime'].dt.year.dropna().unique().astype(str).tolist())
        months = ["All"] + [pd.to_datetime(str(i), format='%m').strftime('%B') for i in sorted(df['PickupTime'].dt.month.unique())]

        selected_year = st.sidebar.selectbox("Year", years)
        selected_month = st.sidebar.selectbox("Month", months)

        # Filter data for dependent dropdowns
        temp_df = manager.filter_data(df, selected_year, selected_month, "All", "All")

        # Driver dropdown
        drivers = ["All"] + sorted(temp_df['DriverName'].dropna().unique().tolist())
        selected_driver = st.sidebar.selectbox("Driver", drivers)

        # Car dropdown
        cars = ["All"] + sorted(temp_df['TaxiNumber'].dropna().unique().tolist())
        selected_car = st.sidebar.selectbox("Car", cars)

        # View dropdown
        view = st.selectbox("View", ["All", "Driver", "Customer", "Car"])

        # Final filtered data
        filtered_df = manager.filter_data(temp_df, selected_year, selected_month, selected_driver, selected_car)
        view_df = manager.select_view(filtered_df, view)

        # Display data
        st.subheader(f"{view} Data - Year: {selected_year}, Month: {selected_month}")
        st.dataframe(view_df, use_container_width=True)

        # Summary
        with st.expander("Summary"):
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Trips", len(view_df))
            col2.metric("Total Revenue", f"₹{view_df['Fare'].sum():,.2f}" if 'Fare' in view_df.columns else "N/A")
            col3.metric("Average Fare", f"₹{view_df['Fare'].mean():,.2f}" if 'Fare' in view_df.columns else "N/A")

        
    else:
        st.warning("No data loaded. Check the file path.")
