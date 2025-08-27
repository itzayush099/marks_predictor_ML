import pickle
import streamlit as st

st.title("marks predictor")
sh=st.number_input("enter study hour")
btn=st.button("predict")

if btn:
    if sh<=10:
        model=pickle.load(open("smp.pkl","rb"))
        res=model.predict([[sh]])[0][0].round(2)
        st.success(f"predicted marks:{res}")
    else:
        st.warning("ïnvalid input")