import streamlit as st
import pandas as pd 
from supabase import create_client
url="https://lakzorwtvufyisgehqha.supabase.co"
key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imxha3pvcnd0dnVmeWlzZ2VocWhhIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODA1NDM1MzcsImV4cCI6MjA5NjExOTUzN30.ETa20xr7XnHRk_DX7msLg722O6RWjUzTF6rbuczxjR4"
supabase=create_client(url,key)
page=st.sidebar.radio("Select page",["Student","Admin"])
#Student Page
if page=="Student":
    st.title("Exam Room Finder")
    rollno=st.text_input("Enter Your Roll Number")
    if st.button("Search"):
        try:
            result=(
                supabase.table("find_exam_rooms").select("*").eq("rollno",rollno).execute()
            )
            if result.data:
                data=result.data[0]
                st.success("Exam Details Found")
                st.write(f"Room Number:{data['roomno']}")
                st.write(f"Building Number:{data['buildingno']}")
            else:
                st.error("Roll number Not found")
        except Exception as e:
            st.error(f"error:{e}")

#Admin Page
elif page=="Admin":
    st.title("Admin upload")
    upload_file=st.file_uploader("Upload the .xlsx file",type="xlsx")
    if upload_file:
        df=pd.read_excel(upload_file)
        st.subheader("Preview")
        st.dataframe(df)
        if st.button("Upload data"):
            try:
                records=df.fillna("").to_dict(orient="records")
                supabase.table("find_exam_rooms").insert(records).execute()
                st.success(f" {len(records)}Records uploaded successfully")
            except Exception as e:
                st.error(f"error:{e}")