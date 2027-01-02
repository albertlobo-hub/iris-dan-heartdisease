#library yang akan digunakan
import streamlit as st
import pandas as pd
import pickle
import numpy as np
import time
from PIL import Image

#import model iris
with open('model/generate_iris.pkl', 'rb') as file:
    loaded_model_iris = pickle.load(file)

#import model heart_disease
with open('model/model.pkl', 'rb') as file:
    loaded_model_heart = pickle.load(file)

#set page config 
st.set_page_config(page_title="Machine Learning", page_icon=":guardsman:", layout="wide")

add_selectitem = st.sidebar.selectbox("Want to open about?", ("About me", "Heart Disease", "Irish species"))

#judul halaman
st.write("""# Welcome to my machine learning dashboard this dashboard created by : [Albert Lobo](https://www.linkedin.com/in/albert-lobo-5aa3b117b/)""")
st.html("""<font face='Times New Roman'><b>Project Machine Learning</b></font>""")

def about_me():
  st.write("""
  This App created by : [Albert Lobo](https://www.linkedin.com/in/albert-lobo-5aa3b117b/)
  """)
  st.video("https://www.youtube.com/watch?v=LVoHrTmdatA&list=RDLVoHrTmdatA&start_radio=1")

def iris():
      #intro
    st.sidebar.write("Enter the features of the iris flower below:")    
    st.header("🌸Selamat datang di Iris Classification App")
    st.write("App ini menggunakan sebuah model Machine Learning untuk klasifikasi Bunga Iris kedalam 3 species")
    st.write("""
    This app predict **Iris Species**
    Data Obtained from the [iris dataset](https://www.kaggle.com/datasets/arshid/iris-flower-dataset)
    """)
    st.image('image/iris.JPG', width=500)

    #Input features
    sepal_length = st.sidebar.number_input('Sepal Length (cm)', min_value=0.0, max_value=10.0, value=5.0)
    sepal_width = st.sidebar.number_input('Sepal Width (cm)', min_value=0.0, max_value=10.0, value=3.5)
    petal_length = st.sidebar.number_input('Petal Length (cm)', min_value=0.0, max_value=10.0, value=1.5)
    petal_width = st.sidebar.number_input('Petal Width (cm)', min_value=0.0, max_value=10.0, value=5.0)
    data = {
        'sepal_length': sepal_length,
        'sepal_width': sepal_width,
        'petal_length': petal_length,
        'petal_width': petal_width}

    #create dataframe for prediction
    features = pd.DataFrame(data, index=[0])
    if st.sidebar.button("Predict"):
        #make prediction
        prediction = loaded_model_iris.predict(features)
        result = ['Irish-setosa' if prediction == 0 else 'Irish-versicolor' if prediction == 1 else 'Irish-virginica']
        output = str(result[0])
        with st.spinner("Predicting..."):
            time.sleep(2)            
            st.success(f"The Predicted species is: {prediction[0]}")

def heart():
    #intro
    st.header("🫀Selamat datang di Heart Disease Prediction App")
    st.write("""
    This app predict **Heart Disease**
    Data Obtained from the [Heart Disease](facebook.com)
    """)
    st.image('image/heart-disease.jpg', width=500)
    cp = st.sidebar.selectbox('Chest Pain Type', ['Typical Angina', 'Atypical Angina', 'Non-anginal Pain', 'Asymptomatic'])
    if cp == 'Typical Angina' :
      cp = 1
    elif cp == 'Atypical Angina' :
      cp = 2
    elif cp == 'Non-anginal Pain' :
      cp = 3
    else: 
      cp = 4
    thalach = st.sidebar.number_input('Maximum Heart Rate Achieved', min_value=60, max_value=220, value=150)
    slope = st.sidebar.selectbox('Slope of the Peak Exercise ST Segment', ['Upsloping', 'Flat', 'Downsloping'])
    if slope == 'Upsloping':
      slope = 1
    elif slope == 'Flat':
      slope = 2
    else:
      slope = 3
    oldpeak = st.sidebar.number_input('ST Depression Induced by Exercise Relative to Rest', min_value=0.0, max_value=10.0, value=1.0)
    exang = st.sidebar.selectbox('Exercise Induced Angina', ['Yes', 'No'])
    if exang == 'Yes':
      exang = 1
    else:
      exang = 0
    ca = st.sidebar.number_input('Number of Major Vessels Colored by Fluoroscopy (0-3)', min_value=0, max_value=3, value=0)
    thal = st.sidebar.selectbox('Thalassemia', ['Normal', 'Fixed Defect', 'Reversible Defect'])
    if thal == 'Normal':
      thal = 3
    elif thal == 'Fixed Defect':
      thal = 6
    else:
      thal = 7
    sex = st.sidebar.selectbox('Sex', ['Male', 'Female'])
    sex = 1 if sex == 'Male' else 0
    age = st.sidebar.number_input('Age', min_value=0, max_value=120, value=30)
    data = {
      'cp': cp,
      'thalach': thalach,
      'slope': slope,
      'oldpeak': oldpeak,
      'exang': exang,
      'ca': ca,
      'thal': thal,
      'sex': sex,
      'age': age
      }
    features = pd.DataFrame(data, index=[0])
    if st.sidebar.button("Predict"):
      #make prediction
      prediction = loaded_model_heart.predict(features)
      output = prediction[0]
      with st.spinner("Predicting..."):
        time.sleep(2)
        st.success(f"The Predicted Heart Disease is: {output}")

if add_selectitem == "Irish species":
  iris()

if add_selectitem == "Heart Disease":
  heart()

if add_selectitem == "About me":
  about_me()
