import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("🎓 Student Performance Intelligence Dashboard")

# Refresh Button
if st.button("🔄 Refresh Data"):
    st.cache_data.clear()

# Load Data
@st.cache_data
def load_data():
    return pd.read_csv("student_data.csv")

df = load_data()

st.subheader("📊 Raw Data")
st.write(df)

df["average"] = df[["math", "science", "english"]].mean(axis=1)

st.subheader("🏆 Top Performer")
top_student = df.loc[df["average"].idxmax()]
st.write(top_student)

st.subheader("⚠️ At-Risk Students (Average < 60)")
weak_students = df[df["average"] < 60]
st.write(weak_students)

st.subheader("📈 Average Scores")
fig, ax = plt.subplots()
ax.bar(df["name"], df["average"])
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("📚 Subject-wise Scores")
fig2, ax2 = plt.subplots()
df.set_index("name")[["math", "science", "english"]].plot(kind="bar", ax=ax2)
plt.xticks(rotation=45)
st.pyplot(fig2)

st.subheader("📉 Attendance vs Performance")
fig3, ax3 = plt.subplots()
sns.scatterplot(data=df, x="attendance", y="average", ax=ax3)
st.pyplot(fig3)

st.subheader("🔍 Search Student")
student_name = st.selectbox("Select Student", df["name"])
st.write(df[df["name"] == student_name])

st.subheader("🤖 Performance Prediction")
attendance_input = st.slider("Attendance", 50, 100, 75)
predicted_score = attendance_input * 0.8
st.write(f"Predicted Average Score: {predicted_score:.2f}")