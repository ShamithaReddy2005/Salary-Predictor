import pickle
from flask_mail import Mail, Message
from flask import Flask, render_template, request, redirect, url_for
import numpy as np
import os

app = Flask(__name__)

# # Load saved model + encoders
@app.route('/debug')
def debug():
    data = pickle.load(open('saved_steps.pkl', 'rb'))
    # return str(list(data.keys()))
    classes = list(data['le_education'].classes_)
    return str([c.encode('utf-8') for c in classes])
data = pickle.load(open('saved_steps.pkl', "rb"))
print(data.keys())
model = data['model']
le_country   = data['le_country']
le_education = data['le_education']

# ─── Email Config (Gmail SMTP) ──────────────────────────────
# Create a .env file or set these as environment variables
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')       # your Gmail
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASS')       # Gmail App Password (NOT your regular password)
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get('EMAIL_USER')

mail = Mail(app)

# ─── Load your model ────────────────────────────────────────
# model = pickle.load(open('model.pkl', 'rb'))

# ─── Home / Predict Page ────────────────────────────────────
# @app.route('/', methods=['GET', 'POST'])
# def index():
#     if request.method == 'POST':
#         # Pull form inputs
#         country         = request.form.get('country')
#         education_level = request.form.get('education_level')
#         years_experience= request.form.get('years_experience')
#         major           = request.form.get('major')
#         platform        = request.form.get('platform')
#         tech_stack      = request.form.get('tech_stack')
#         years_coding    = request.form.get('years_coding')

#         # Run prediction (replace with your actual model input format)
#         features = [country, education_level, years_experience, major, platform, tech_stack, float(years_coding)]
#         predicted_salary = model.predict([features])[0]

#         # predicted_salary = 95000  # placeholder — replace with your model output

#         # Redirect to result page with all values as query params
#         return redirect(url_for('result',
#             country=country,
#             education_level=education_level,
#             years_experience=years_experience,
#             major=major,
#             platform=platform,
#             tech_stack=tech_stack,
#             years_coding=years_coding,
#             predicted_salary=round(float(predicted_salary),2)
#         ))

#     return render_template('index.html')

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        country            = request.form.get('country')
        education          = request.form.get('education')
        yearscode          = request.form.get('yearscode')
        undergradmajor     = request.form.get('undergradmajor')
        platformworkedwith = request.form.get('platformworkedwith')
        techworkedwith     = request.form.get('techworkedwith')
        experience         = float(request.form.get('experience'))

        education_map = {
            "Bachelor's degree": "Bachelor\u2019s degree",
            "Less than a Bachelors": "Less than a Bachelor\u2019s",
            "Master's degree": "Master\u2019s degree",
            "Post grad": "Post grad"
        }
        education = education_map.get(education, education)

        country_encoded   = le_country.transform([country])[0]
        education_encoded = le_education.transform([education])[0]

        features = [[country_encoded, education_encoded, experience]]
        predicted_salary = model.predict(features)[0]

        return redirect(url_for('result',
            country            = country,
            education          = education,
            yearscode          = yearscode,
            undergradmajor     = undergradmajor,
            platformworkedwith = platformworkedwith,
            techworkedwith     = techworkedwith,
            experience         = experience,
            predicted_salary   = round(float(predicted_salary), 2)
        ))

    return render_template('index.html')

# ─── Result Page ────────────────────────────────────────────
# This page accepts both POST redirect and GET (for share links)
# @app.route('/result', methods=['GET'])
# def result():
#     # Read from query params (works for both redirect and share links)
#     country          = request.args.get('country', '')
#     education_level  = request.args.get('education_level', '')
#     years_experience = request.args.get('years_experience', '')
#     major            = request.args.get('major', '')
#     platform         = request.args.get('platform', '')
#     tech_stack       = request.args.get('tech_stack', '')
#     years_coding     = request.args.get('years_coding', '')
#     predicted_salary = float(request.args.get('predicted_salary', 0))

#     return render_template('result.html',
#         country=country,
#         education_level=education_level,
#         years_experience=years_experience,
#         major=major,
#         platform=platform,
#         tech_stack=tech_stack,
#         years_coding=years_coding,
#         predicted_salary=predicted_salary
#     )
@app.route('/result', methods=['GET'])
def result():
    predicted_salary = float(request.args.get('predicted_salary', 0))

    return render_template('result.html',
        country          = request.args.get('country', ''),
        education_level  = request.args.get('education', ''),
        years_experience = request.args.get('experience', ''),
        major            = request.args.get('undergradmajor', ''),
        platform         = request.args.get('platformworkedwith', ''),
        tech_stack       = request.args.get('techworkedwith', ''),
        years_coding     = request.args.get('yearscode', ''),
        predicted_salary = predicted_salary
    )


# ─── Explore Page ───────────────────────────────────────────
@app.route('/explore')
def explore():
    return render_template('explore.html')


# ─── Feedback Page ──────────────────────────────────────────
@app.route('/feedback')
def feedback():
    return render_template('feedback.html', submitted=False, success=False)


# ─── Submit Feedback (sends email) ──────────────────────────
@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    name          = request.form.get('name', 'Anonymous')
    email         = request.form.get('email', 'No email')
    feedback_type = request.form.get('feedback_type', 'General')
    rating        = request.form.get('rating', 'Not rated')
    message       = request.form.get('message', '')

    # Compose email to yourself
    try:
        msg = Message(
            subject=f"[SalaryIQ Feedback] {feedback_type} from {name}",
            recipients=[os.environ.get('EMAIL_USER')],  # sends to yourself
            reply_to=email,
            body       = (
                f"New feedback on SalaryIQ!\n\n"
                f"From:    {name}\n"
                f"Email:   {email}\n"
                f"Type:    {feedback_type}\n"
                f"Rating:  {rating} / 5\n\n"
                f"Message:\n{message}\n"
            )
        )

        mail.send(msg)
        success = True
    except Exception as e:
        print(f"Email error: {e}")
        success = False

    # Show feedback page again with a success/error flag
    return render_template('feedback.html', submitted=True, success=success)


if __name__ == '__main__':
    app.run(debug=True)
