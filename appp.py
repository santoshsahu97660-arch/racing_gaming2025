import streamlit as st
import pandas as pd
import os
import random
from datetime import datetime
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Data Science Practice", page_icon="📘", layout="wide")
st.title("📘 Data Science Practice Quiz")
st.info("Answer carefully — You have **15 minutes**! No copy-paste or cheating 😉")

# ---------------- NO COPY / RIGHT CLICK ----------------
st.markdown("""
<style>
* {user-select:none;-webkit-user-select:none;-moz-user-select:none;}
body {-webkit-touch-callout:none;}
</style>
<script>document.addEventListener('contextmenu',e=>e.preventDefault());</script>
""", unsafe_allow_html=True)

# ---------------- QUIZ DATA (50 QUESTIONS) ----------------
quiz_data = [
    # --- Original 10 ---
    {"question": "Which library is mainly used for data manipulation and analysis in Python?",
     "options": ["NumPy", "Matplotlib", "Pandas", "Seaborn"], "answer": "Pandas"},
    {"question": "Which of these is a supervised learning algorithm?",
     "options": ["K-Means", "Linear Regression", "DBSCAN", "PCA"], "answer": "Linear Regression"},
    {"question": "Which function is used to read CSV files in pandas?",
     "options": ["pd.read()", "pd.read_csv()", "pd.open_csv()", "pd.load_csv()"], "answer": "pd.read_csv()"},
    {"question": "Which of the following is used for data visualization?",
     "options": ["TensorFlow", "Scikit-learn", "Matplotlib", "Flask"], "answer": "Matplotlib"},
    {"question": "Which library is used for machine learning in Python?",
     "options": ["scikit-learn", "pygame", "flask", "pillow"], "answer": "scikit-learn"},
    {"question": "Which Python library is best for numerical computation?",
     "options": ["Seaborn", "NumPy", "Matplotlib", "Flask"], "answer": "NumPy"},
    {"question": "Which of the following is used to handle missing data in pandas?",
     "options": ["fillna()", "drop()", "replace()", "append()"], "answer": "fillna()"},
    {"question": "Which function returns the first 5 rows of a DataFrame?",
     "options": ["df.tail()", "df.start()", "df.head()", "df.top()"], "answer": "df.head()"},
    {"question": "Which library is used for creating plots and charts?",
     "options": ["Matplotlib", "Scikit-learn", "TensorFlow", "Flask"], "answer": "Matplotlib"},
    {"question": "Which command is used to install a Python package?",
     "options": ["python install", "pip install", "import install", "setup install"], "answer": "pip install"},

    # --- Added 40 ---
    {"question": "Which pandas method removes duplicate rows?", "options": ["drop()", "dropna()", "drop_duplicates()", "remove()"], "answer": "drop_duplicates()"},
    {"question": "Which method gives summary statistics of a DataFrame?", "options": ["describe()", "info()", "summary()", "mean()"], "answer": "describe()"},
    {"question": "Which function combines two DataFrames in pandas?", "options": ["merge()", "concat()", "combine()", "append()"], "answer": "merge()"},
    {"question": "Which library is used for numerical linear algebra?", "options": ["NumPy", "Matplotlib", "Flask", "OpenCV"], "answer": "NumPy"},
    {"question": "Which function creates an array in NumPy?", "options": ["array()", "create()", "asarray()", "init()"], "answer": "array()"},
    {"question": "Which method gives the shape of a NumPy array?", "options": ["len()", "shape()", "size()", "form()"], "answer": "shape()"},
    {"question": "Which Python library is mainly used for deep learning?", "options": ["TensorFlow", "Matplotlib", "Pandas", "Requests"], "answer": "TensorFlow"},
    {"question": "Which method is used to find correlation in a DataFrame?", "options": ["corr()", "cov()", "relation()", "associate()"], "answer": "corr()"},
    {"question": "Which library is used for plotting complex graphs easily?", "options": ["Seaborn", "Flask", "Numpy", "Requests"], "answer": "Seaborn"},
    {"question": "Which pandas function is used to group data?", "options": ["groupby()", "aggregate()", "combine()", "join()"], "answer": "groupby()"},
    {"question": "Which keyword is used to define a class in Python?", "options": ["define", "class", "object", "cls"], "answer": "class"},
    {"question": "Which keyword is used to create a function?", "options": ["function", "def", "define", "lambda"], "answer": "def"},
    {"question": "Which operator is used for floor division?", "options": ["/", "//", "%", "**"], "answer": "//"},
    {"question": "Which of these is a mutable data type?", "options": ["List", "Tuple", "String", "Integer"], "answer": "List"},
    {"question": "Which of the following is not a Python keyword?", "options": ["lambda", "eval", "pass", "yield"], "answer": "eval"},
    {"question": "Which method adds an element at the end of a list?", "options": ["add()", "append()", "insert()", "push()"], "answer": "append()"},
    {"question": "Which keyword is used to handle exceptions?", "options": ["error", "try", "except", "catch"], "answer": "except"},
    {"question": "Which of these creates a tuple?", "options": ["{}", "[]", "()", "<>"], "answer": "()"},
    {"question": "Which function returns length of an object?", "options": ["count()", "size()", "len()", "sum()"], "answer": "len()"},
    {"question": "Which of the following is not a numeric data type?", "options": ["int", "float", "complex", "str"], "answer": "str"},
    {"question": "Which Python library is used for image processing?", "options": ["Pillow", "Flask", "Numpy", "Pandas"], "answer": "Pillow"},
    {"question": "Which library is used for data scraping from web?", "options": ["BeautifulSoup", "NumPy", "Matplotlib", "Flask"], "answer": "BeautifulSoup"},
    {"question": "Which method changes DataFrame index?", "options": ["set_index()", "reset_index()", "change_index()", "rename_index()"], "answer": "set_index()"},
    {"question": "Which pandas function removes missing values?", "options": ["fillna()", "dropna()", "replace()", "remove()"], "answer": "dropna()"},
    {"question": "Which function gives datatype of DataFrame columns?", "options": ["types()", "dtypes", "datatypes()", "info()"], "answer": "dtypes"},
    {"question": "Which keyword creates an object from a class?", "options": ["create", "init", "new", "object"], "answer": "init"},
    {"question": "Which method converts string to lowercase?", "options": ["upper()", "capitalize()", "lower()", "tolower()"], "answer": "lower()"},
    {"question": "Which function creates an array of zeros in NumPy?", "options": ["zeros()", "empty()", "ones()", "nulls()"], "answer": "zeros()"},
    {"question": "Which function reads an Excel file in pandas?", "options": ["read_excel()", "read_xlsx()", "open_excel()", "pd.readxls()"], "answer": "read_excel()"},
    {"question": "Which Python library is used for statistics?", "options": ["statistics", "math", "random", "pandas"], "answer": "statistics"},
    {"question": "Which function merges two DataFrames vertically?", "options": ["concat()", "merge()", "append()", "join()"], "answer": "concat()"},
    {"question": "Which function generates random numbers?", "options": ["random()", "rand()", "randint()", "choice()"], "answer": "random()"},
    {"question": "Which is the file extension for a Python file?", "options": [".py", ".python", ".txt", ".exe"], "answer": ".py"},
    {"question": "Which command runs a Python file?", "options": ["python file.py", "run file.py", "start file.py", "execute file.py"], "answer": "python file.py"},
    {"question": "Which Python package is used for data science and ML?", "options": ["scikit-learn", "pygame", "tkinter", "requests"], "answer": "scikit-learn"},
    {"question": "Which keyword is used to import modules in Python?", "options": ["include", "import", "use", "require"], "answer": "import"},
    {"question": "Which method removes spaces from start and end of string?", "options": ["trim()", "strip()", "clean()", "remove()"], "answer": "strip()"},
    {"question": "Which data structure stores unique elements?", "options": ["List", "Set", "Dictionary", "Tuple"], "answer": "Set"},
    {"question": "Which library is used for creating dashboards in Python?", "options": ["Streamlit", "Tkinter", "Flask", "Seaborn"], "answer": "Streamlit"},
    {"question": "Which function displays info about DataFrame columns?", "options": ["df.info()", "df.describe()", "df.data()", "df.show()"], "answer": "df.info()"},
    {"question": "Which of the following visualizes pairwise relationships?", "options": ["sns.pairplot()", "sns.barplot()", "sns.scatterplot()", "sns.histplot()"], "answer": "sns.pairplot()"},
    {"question": "Which Python keyword is used to define anonymous functions?", "options": ["lambda", "def", "fun", "function"], "answer": "lambda"}
]
TOTAL_Q = len(quiz_data)

# ---------------- LOGIN ----------------
st.subheader("Login to Start Quiz")
name = st.text_input("Enter your Name")
mobile = st.text_input("Enter your Mobile Number")
if not name or not mobile:
    st.stop()

# ---------------- TIMER ----------------
if "start_time" not in st.session_state:
    st.session_state["start_time"] = datetime.now()
remaining = 900 - (datetime.now() - st.session_state["start_time"]).seconds
mins, secs = divmod(max(0, remaining), 60)
st.markdown(f"### ⏳ Time Left: {mins:02d}:{secs:02d}")
if remaining <= 0:
    st.session_state["done"] = True

# ---------------- SESSION ----------------
for key in ["answers", "submitted", "score", "wrong"]:
    if key not in st.session_state:
        st.session_state[key] = [None]*TOTAL_Q if key in ["answers","submitted"] else 0 if key=="score" else []

# ---------------- QUIZ ----------------
for i,q in enumerate(quiz_data):
    st.markdown(f"#### Q{i+1}. {q['question']}")
    choice = st.radio("", q["options"], key=f"q{i}")
    st.session_state["answers"][i] = choice
    if not st.session_state["submitted"][i]:
        if st.button(f"Submit Answer {i+1}", key=f"b{i}"):
            st.session_state["submitted"][i]=True
            if choice==q["answer"]:
                st.success("🎉 Congratulations! Correct Answer.")
                st.session_state["score"]+=1
            else:
                st.error("❌ Better Luck Next Time!")
                st.session_state["wrong"].append({"question":q["question"],"your":choice,"correct":q["answer"]})
    else:
        if choice==q["answer"]: st.success("✅ Correct")
        else: st.error(f"❌ Wrong (Correct: {q['answer']})")

st.markdown("---")

# ---------------- RESULT ----------------
if st.button("🚀 Final Submit & View Result") or remaining<=0:
    st.session_state["done"]=True

if st.session_state.get("done",False):
    score=st.session_state["score"]
    st.success(f"🏁 Final Score: {score}/{TOTAL_Q}")

    if score==TOTAL_Q:
        st.balloons()
        st.markdown("## 🏆 You’re a Data Science Legend! 🎉")
        st.markdown("🎁 **Certificate of Excellence Awarded!**")

        cert=Image.new("RGB",(1200,800),(255,250,230))
        d=ImageDraw.Draw(cert)
        fnt_big=ImageFont.truetype("arial.ttf",50)
        fnt_small=ImageFont.truetype("arial.ttf",30)
        d.text((330,120),"Certificate of Excellence",font=fnt_big,fill=(120,60,0))
        d.text((100,250),"Presented to:",font=fnt_small,fill=(0,0,0))
        d.text((100,310),name,font=fnt_big,fill=(0,128,0))
        d.text((100,380),f"For perfect 50/50 in Data Science Practice Quiz.",font=fnt_small,fill=(0,0,0))
        d.text((100,440),"Presented by: Santosh IT",font=fnt_small,fill=(0,0,128))
        d.text((100,500),f"Date: {datetime.now().strftime('%d %B %Y')}",font=fnt_small,fill=(0,0,0))
        buf=BytesIO();cert.save(buf,format="PNG")
        st.image(cert,width=600)
        st.download_button("📥 Download Certificate",buf.getvalue(),file_name=f"Certificate_{name}.png",mime="image/png")
    else:
        st.error("❌ Better Luck Next Time! Keep Practicing 💪")
        if st.session_state["wrong"]:
            st.markdown("### ❌ Incorrect Answers with Correct Solutions")
            st.dataframe(pd.DataFrame(st.session_state["wrong"]))
