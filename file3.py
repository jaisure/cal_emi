import streamlit as st
loan=st.number_input("enter the amount")
tenure=st.number_input("enter the time preiod")
interest=st.number_input("interst rate")


if st.button("calculate EMI"):

    monthly_interest=interest/(12*100)
    tenure_in_months=tenure*12
    emi=loan*monthly_interest*((1+monthly_interest)**tenure_in_months)/(((1+monthly_interest)**tenure_in_months)-1)

    total_emi=emi*tenure_in_months
    total_interest=total_emi-loan

    st.write(f"Emi amount per month will be {emi:,.2f}")
    st.write(f"Total interest u gonna pay is {total_interest:,.2f}")
    st.write(f"total amount u gonna pay is {total_emi:,.2f}")