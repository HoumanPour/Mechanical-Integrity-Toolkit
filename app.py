import streamlit as st
st.title("Mechanical Integrity Calculator")
st.header("API 510 - Pressure Vessel Inspection")
st.write("Corrosion Rate and Remaining Life")
t_previous=st.number_input("Previous Thickness (mm)",value=12.0)
t_actual=st.number_input("Current Thickness (mm)", value=10.0)
years=st.number_input("Elapsed Time(years)", min_value=0.1,value=5.0)
CR=(t_previous-t_actual)/years
st.write("Corrosion Rate(mm/year):",CR)
t_required=st.number_input("Required Thickness (mm)", min_value=0.1,value=4.0)
if t_actual <=t_required:st.warning("Thickness requires engineering review.")
elif CR<=0:
    st.warning("Corrosion rate requires review.")
else: 
    RL=(t_actual-t_required)/CR
    st.write("Remaining Life(years):",RL)
    

