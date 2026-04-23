# Salary-Predictor

A full-stack machine learning web application that predicts developer salaries based on profile inputs like country, education, experience, tech stack, and more.
# Live Demo 
salary-predictor-2xm1.onrender.com
# Features

Salary Prediction - ML model trained on Stack Overflow Developer Survey data predicts annual salary in USD
Explore Trends - Interactive charts showing salary breakdowns by country, experience, education, tech stack, platform and undergraduate major
Feedback Form - Users can submit feedback directly to the developer's inbox

# Tech Stack

Backend — Python, Flask
Machine Learning — Scikit-learn, Decision Tree Regressor, Pickle
Frontend — HTML, Tailwind CSS, Chart.js
Email — EmailJS
Deployment — Render

# Model Details

Trained on Stack Overflow Developer Survey dataset
Features used: Country, Education Level, Years of Experience
Algorithm: Decision Tree Regressor
Encoded using Label Encoders for categorical features

# Run Locally
Step 1: Clone the repository
git clone 'repository link'

Step 2: Navigate to the project folder
cd Salary-Predictor

Step 3: Install dependencies
pip install -r requirements.txt

Step 4: Set up environment variables
Create a '.env' file in the root folder and add: EMAIL_USER=yourgmail@gmail.com EMAIL_PASS=your-app-password

Step 5: Run the app
python app.py
