import streamlit as st

st.title("StreamLIT TEXT Input")

name = st.text_input("Enter your name: ")
if name:
    st.write(f"Hello {name}.")

# Slider ->> Age
age = st.slider("Enter you age: ",min_value=0,max_value=100)
st.write(f"your age {age}")

#Select Box or dropdown box
options = ['python','c','c#','js']
choice = st.selectbox("choose your favorite language: ",options)
st.write(f"your selected language: {choice}")

# Dataframe
import pandas as pd
data = {
    "name": ['rohan','mohan','sohan','pohan'],
    "age":[24,25,26,26],
    "city":['rpg','doon','rishikesh','no where']
}
df = pd.DataFrame(data)
df.to_csv("Sampledata.csv")

st.write(df)

# #upload file button
uploaded_files = st.file_uploader('Choose your file: ',type='csv')
if uploaded_files is not None:
    df = pd.read_csv(uploaded_files)
    st.write(df)
    

