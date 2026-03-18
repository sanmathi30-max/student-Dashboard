import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

st.title("🎓 Student Performance Dashboard")

# Load or create file
file_path = "student_data.csv"

if os.path.exists(file_path):
    df = pd.read_csv(file_path)
else:
    df = pd.DataFrame(columns=["name","math","science","english","attendance"])

# 👉 INPUT FORM
st.subheader("➕ Add New Student")

name = st.text_input("Name")
math = st.number_input("Math Marks", 0, 100)
science = st.number_input("Science Marks", 0, 100)
english = st.number_input("English Marks", 0, 100)
attendance = st.number_input("Attendance (%)", 0, 100)

if st.button("Add Student"):
    if name != "":
        new_data = pd.DataFrame({
            "name": [name],
            "math": [math],
            "science": [science],
            "english": [english],
            "attendance": [attendance]
        })

        df = pd.concat([df, new_data], ignore_index=True)
        df.to_csv(file_path, index=False)

        st.success("Student Added Successfully!")
    else:
        st.error("Please enter student name")

# 👉 SHOW DATA
st.subheader("📊 Student Data")
st.dataframe(df)

# 👉 ANALYSIS
if not df.empty:
    df["average"] = df[["math","science","english"]].mean(axis=1)

    st.subheader("🏆 Top Performer")
    st.write(df.loc[df["average"].idxmax()])

    st.subheader("⚠️ Weak Students (<60)")
    st.write(df[df["average"] < 60])

    st.subheader("📈 Average Scores")
    fig, ax = plt.subplots()
    ax.bar(df["name"], df["average"])
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.subheader("📉 Attendance vs Performance")
    fig2, ax2 = plt.subplots()
    sns.scatterplot(data=df, x="attendance", y="average", ax=ax2)
    st.pyplot(fig2)
