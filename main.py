from flask import Flask, render_template, request, redirect, url_for, session
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np
import re
from flask import Flask, flash, request, redirect, url_for, render_template
from werkzeug.utils import secure_filename
import os
from sklearn.model_selection import train_test_split
from flask import Flask,render_template,url_for,request
from flask_material import Material
from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
import re



import random
app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')



@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/Predict')
def Predict():
    return render_template('Prediction.html')


from skimage import feature

@app.route('/login',methods=['GET', 'POST'])
def login():
    msg = ''

    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:

        username = request.form['username']
        password = request.form['password']
        

        if username=="admin" and password=="admin":
            return render_template('home.html')
        else:
            # Account doesnt exist or username/password incorrect
            msg = 'Incorrect username/password!'
    return render_template('Login.html', msg=msg)


from sklearn.tree import DecisionTreeClassifier


@app.route('/predict', methods=["POST"])
def predict():
    if request.method == 'POST':
        gender = request.form['gender']
        age = request.form['age']
        weight = request.form['weight']
        blood_group = request.form['blood_group']
        bp = request.form['bp']
        hemo = request.form['hemo']
        sugar = request.form['sugar']
        platelets = request.form['platelets']
        wbc = request.form['wbc']
        rbc = request.form['rbc']
        hemocratic = request.form['hemocratic']
        cholesterol = request.form['cholesterol']
        LDL = request.form['LDL']
        HDL = request.form['HDL']
        triglycerides = request.form['triglycerides']
        protein = request.form['protein']

        age2 = 0
        weight2 = 0
        bp2 = 0
        sugar2 = 0
        hemo2 = 0
        platelets2 = 0
        red_blood_cell2 = 0

        # Clean the data by converting from unicode to float
        sample_data = [gender, age, weight, blood_group, bp, hemo, sugar, platelets, wbc, rbc]
        clean_data = [float(i) for i in sample_data]
        age1 = int(age)
        weight1 = int(weight)
        bp1 = int(bp)
        sugar1 = int(sugar)
        hemo1 = float(hemo)
        rbc1 = float(rbc)
        platelets1=int(platelets)

        if age1 < 18 or age1 > 50:
            age2 = age1
        if weight1 > 90:
            weight2 = weight1
        if bp1 > 120:
            bp2 = bp1
        if sugar1 > 120:
            sugar2 = sugar1
        if hemo1 < 13.5:
            hemo2 = hemo1
        if platelets1 < 150000:
            platelets2 = platelets1
        if rbc1 < 4.5:
            red_blood_cell2 = rbc1

        # Reshape the data as a sample, not individual features
        ex1 = np.array(clean_data).reshape(1, -1)

        # Load and process the dataset
        data = pd.read_csv('healthfood.csv')
        data = data.drop(columns=['name', 'id'])
        data = data.replace(
            ['female', 'male', 'Healthy', 'Not Healthy', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'],
            ['0', '1', '0', '1', '0', '1', '2', '3', '4', '5', '6', '7']
        )
        X = data.drop(columns=['eligibility'])
        y = data['eligibility'].values

        X_train1, X_test1, y_train1, y_test1 = train_test_split(X, y, test_size=0.2, random_state=1, stratify=y)


        clf = DecisionTreeClassifier(criterion="entropy", random_state=2, max_depth=5)
        clf.fit(X_train1, y_train1)



        result_clf = clf.predict(ex1)[0]


        class4 = "Not Healthy" if result_clf == '1' else "Healthy"


        Y_pred_dt = clf.predict(X_test1)
        score_dt = round(accuracy_score(Y_pred_dt, y_test1) * 100, 2)


        def predictedFood(res):
            if res == 1:
                disease = ["Diabetes", "Anxiety"]
                p_class = ["broccoli, Carrots, apple", "egg", "yogurt", "sunflower", "seeds"]
            elif res == 2:
                disease = ["Lupus", "Shingles"]
                p_class = ["EGGS", "Beans", "Greens", "Broccoli"]
            elif res == 3:
                disease = ["Herpes", "Pneumonia"]
                p_class = ["Beetroot", "Pomegranate", "Dates", "Banana"]
            elif res == 4:
                disease = ["Strep throat", "Bronchitis"]
                p_class = ["Eggs", "Kidney beans", "Brown", "rice Banana"]
            elif res == 5:
                disease = ["Anxiety", "Colds and Flu"]
                p_class = ["Citrus", "fruits", "Tomatoes", "Dark green leafy", "vegetables", "Berries"]
            elif res == 6:
                disease = ["Lyme disease", "Scabies"]
                p_class = ["Seafood", "Fruit", "juice", "Milk", "Brown Rice"]
            elif res == 7:
                disease = ["Retinal", "Colds and Flu"]
                p_class = ["Eggs", "Kidney beans", "Wheat", "Beetroot"]
            elif res == 8:
                disease = ["Conjunctivitis"]
                p_class = ["EGGS", "Beans", "Tomatoes", "Dark green leafy"]
            elif res == 9:
                disease = ["Retinal", "Pneumonia"]
                p_class = ["Tomatoes", "Dark green leafy", "vegetables", "Berries"]
            else:
                disease = ["Diarrhea", "Headaches"]
                p_class = ["Pomegranate", "EGGS", "Beans"]
            return p_class, disease

        df1 = pd.read_excel('bloodupdated.xlsx')
        X = df1.drop(columns=['class'])
        y = df1['class'].values
        X_train1, X_test1, y_train1, y_test1 = train_test_split(X, y, test_size=0.2, random_state=1, stratify=y)

        sample_data1 = [age, gender, weight, blood_group, bp, sugar, rbc, wbc, hemo, 332322, hemocratic, cholesterol, LDL, HDL, triglycerides, protein]
        clean_data1 = [float(i) for i in sample_data1]
        ex2 = np.array(clean_data1).reshape(1, -1)

        clf1 = DecisionTreeClassifier()
        clf1.fit(X_train1, y_train1)

        result_clf1 = clf1.predict(ex2)[0]
        class6, disease = predictedFood(result_clf1)



        return render_template('result.html', gender=gender, age=age, weight=weight, blood_group=blood_group, hemo=hemo, sugar=sugar,
                               wbc=wbc, rbc=rbc, result=result_clf1, age2=age2, weight2=weight2, bp2=bp2, sugar2=sugar2, hemo2=hemo2,
                               platelets2=platelets2, red_blood_cell2=red_blood_cell2,  class4=class4, score_dt=score_dt,  class6=class6,
                               disease=disease)

if __name__ == '__main__':
    app.run(debug=True)
