import streamlit as st
import pandas as pd
import numpy as np
import math

# Title of the application
st.title('hello StreamLit')

# Display simple text
st.write("This is simple text")

# Dataframe Creating
df = pd.DataFrame({
        'first_col': [1,2,3,4,5],
        'second_col': [10,20,30,40,50]
        })

#Display df
st.write("The DataFrame")
st.write(df)

# Create data frame data in chart

chart_data = pd.DataFrame(np.random.randn(20,3), columns=['a','b','c'])
st.line_chart(chart_data)

