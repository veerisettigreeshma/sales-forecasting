import streamlit as st 
import pandas as pd 
import requests
import plotly.express as pl 

st.set_page_config(page_title="sales forecast",layout="wide")
st.title("Sales forecasting")
tab1,tab2,tab3=st.tabs(["Forecasting","Inventory","Sentimental_Analysis"])

with tab1:
    st.header("Future Forecastings")

    prdid=st.text_input("Enter the product ID: ")


submit=st.button("Get the forecasting")

if submit:
    res=requests.get(f"http://127.0.0.1:8000/forecast/{prdid}")
    if res.status_code==200:
        df=pd.DataFrame(res.json())
        st.success(" Data Loaded successfully and waiting for forecasting")

        grp=pl.line(df,x="ds",y="yhat",title="Next_30 Days Forecasting")
        st.plotly_chart(grp)
        st.dataframe(df)
    else:
        st.error("Id not found")  

with tab2:
    st.header("Inventory Details ")
    prdid=st.text_input("Enter the product id")
    if (st.button("Give inventory Details")):
        res=requests.get(f"http://127.0.0.1:8000/forecast/{prdid}")
        response=res.json()
        st.write(f"Product_Id : {prdid}")
        st.write(f"Current Quantity : ",response[0]["Current Quantity"])
        st.write(f"Daily Average : ",response[0]["Daily Avg"])
        st.write(f"Reorder Quantity : ",response[0]["Reorder Quantity"])
