# 🎓 Personalized Learning System with Adaptive Testing  
### AI-Powered Adaptive Quiz Engine using Django, Reinforcement Learning, Clustering & Recommendations

---

## 📌 Overview  
Traditional standardized tests evaluate all students in the same manner, ignoring their individual learning pace and strengths.  
This project solves that problem by providing **personalized**, **adaptive**, and **AI-enhanced** learning for every student.

This system dynamically adjusts **question difficulty**, **learning path**, and **topic recommendations** based on the learner’s actual performance.

---

## 🚀 Features

### 🧠 **1. Reinforcement Learning (RL) Based Adaptive Difficulty**
- Uses **Q-learning** to adjust difficulty in real-time  
- Correct answer → increases difficulty  
- Wrong answer → decreases difficulty  
- Ensures every learner stays in the optimal challenge zone  

---

### 🤖 **2. AI Clustering Module (K-Means)**
- Groups questions based on topic + difficulty  
- Identifies the learner’s **weakest cluster**  
- Recommends a personalized learning path  

Includes **cluster visualization**:
- Scatter plot generated using Matplotlib  
- Shows cluster distribution clearly  
- Useful for analysis and academic presentation  

---

### 🎯 **3. Recommendation Engine**
- Recommends topics where the learner performs poorly  
- Uses performance data + cluster analysis  
- Helps target the learner’s weak areas  

---

### 📊 **4. Performance Dashboard**
- Accuracy graph over time  
- View performance for each topic  
- Track overall learning progress  

---

### 🧩 **5. Question Bank (50+ Questions Included)**
- Arithmetic  
- Algebra  
- Calculus  
- Geometry  
- Physics  
- Python Programming  
- Aptitude & Logic

All question entries include:
- text  
- options A/B/C/D  
- correct option  
- difficulty (0.1–0.9)  
- topic  

---

## 🛠️ Tech Stack

### **Backend**
- Python 3.x  
- Django 5.x  
- SQLite (default)

### **AI / ML**
- Reinforcement Learning (Q-Learning)
- K-Means Clustering  
- Recommendation Algorithms  

### **Visualization**
- Matplotlib  
- NumPy  
- Scikit-Learn  

---

## 📁 Project Structure

```bash
adaptive_learning/
├── backend/
│ ├── settings.py
│ ├── urls.py
│ └── ...
│
├── app/
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── ai/
│ │ ├── rl_agent.py
│ │ ├── recommender.py
│ │ └── clustering.py
│ │
│ ├── templates/
│ │ ├── home.html
│ │ ├── quiz.html
│ │ ├── recommendations.html
│ │ ├── cluster_visual.html
│ │ └── dashboard.html
│ │
│ ├── static/
│ │ └── cluster_plot.png (auto generated)
│ │
│ └── ...
│
├── db.sqlite3
└── requirements.txt
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/adaptive_learning.git
cd adaptive_learning
```

### 2️⃣ Create virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows
```
### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt

```
### 4️⃣ Apply database migrations
```bash

python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Add sample questions (optional)
```bash
python manage.py shell
# paste the auto-insertion script
```
### 6️⃣ Run the server
```bash
python manage.py runserver
```

Now visit:

👉 http://127.0.0.1:8000/

🧪 Key Endpoints
URL	Description
/	Home page
/start/	Start new quiz
/quiz/	Attempt adaptive question
/submit/	Submit answer
/recommendations/	Topic recommendations
/clusters/visual/	K-Means cluster visualization
/dashboard/	Performance analytics
🧠 How AI Works
🔹 Reinforcement Learning

Q-value for difficulty is adjusted based on correctness

Helps maintain an optimal difficulty range

🔹 Clustering

K-Means groups questions

Learner's weakest cluster = recommended topics

🔹 Recommendation Engine

Uses accuracy matrix

Suggests personalized learning path

🎯 Future Enhancements

Deep Knowledge Tracing (LSTM model)

TensorFlow-based difficulty prediction

Student login & profiles

Leaderboards

Exportable performance reports

👨‍💻 Author

Developed by Santhosh M.

This project is part of the Major Project for Robotics & Automation Engineering.

📝 License

This project is open-source under the MIT License.
