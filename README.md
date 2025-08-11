# 🌧️ Rainfall Detection using Machine Learning & Django

An intelligent **Rainfall Prediction System** built with **Random Forest Classifier**, deployed using the **Django Framework**, and designed with an **interactive, animated UI**.

---

## 📌 Features
- 🌦 Predicts rainfall based on real-time weather parameters:
  - Pressure
  - Dewpoint
  - Humidity
  - Cloud cover
  - Sunshine
  - Wind direction
  - Wind speed
- 🔐 User authentication (Login & Register pages)
- 🎨 Modern UI with attractive backgrounds & animations
- 🖥 Django-based backend with scikit-learn ML model
- 📊 Random Forest model trained for high accuracy

---

## 🛠️ Tech Stack

### **Frontend**
- HTML5 — Page structure.

- CSS3 — Styling, including responsive design.

- JavaScript — (Optional) for interactive elements and form validation.

- Bootstrap (optional if used) — For layout, buttons, and responsive design.

- Custom Templates — base.html, header.html, footer.html, result.html, form pages.


### **Backend**
- Python — Core programming language.

- Django — Web framework for handling routes, templates, forms, and backend logic.

- Pickle — For saving and loading the trained ML model and feature names.

- scikit-learn — For model training, evaluation, and optimization (RandomForestClassifier).

- Pandas — For data preprocessing and handling tabular input.

- NumPy — For numerical computation.

### **Machine Learning**
- scikit-learn (Random Forest Classifier)
- pandas, numpy

### **Model**
- Trained using `RandomForestClassifier` from scikit-learn
- Saved as `rainfall.pkl` for deployment

---

## 📂 Project Structure

Rainfall-Detection/ │ ├── rainfall/               # Django app │   ├── templates/           # HTML templates │   ├── static/              # CSS, JS, Images │   ├── views.py              # Django views │   ├── urls.py               # URL configurations │   └── models.py             # (Optional) Django models │ ├── manage.py ├── rainfall.pkl              # Trained ML model ├── requirements.txt └── README.md

---

## 🚀 How to Run Locally

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/rainfall-detection.git
cd rainfall-detection

2. Create and activate a virtual environment



python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

3. Install dependencies



pip install -r requirements.txt

4. Run the server



python manage.py runserver

5. Access the app Open your browser and go to:



http://127.0.0.1:8000


---

🖼 Screenshots

(Add screenshots of your login page, prediction page, and result page here)




💡 Future Improvements

Deploy on Heroku or Render

Add weather API integration for real-time data

Improve model accuracy with additional weather parameters



---

👨‍💻 Author

SATHEES KUMAR K
Email:sathishkumar63800@gmail.com | [6380094770] 
linkedin:[https://www.linkedin.com/in/sathees-kumar-k-23b3aa354]
GitHub: [GitHub:https://github.com/sathishsathish31]  

