import streamlit as st
from coordinator import select_agent
from database import create_table, save_score, get_scores


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Multi-Agent AI Career Assistant",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# DATABASE
# ==================================================

create_table()


# ==================================================
# THEME DEFAULT
# ==================================================

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False


# ==================================================
# DARK MODE CSS
# ==================================================

if st.session_state.dark_mode:

    st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #0B2B3A,
            #164E63,
            #312E81
        ) !important;
    }

    [data-testid="stHeader"] {
        background: transparent !important;
    }

    h1 {
        color: #FFFFFF !important;
    }

    h2 {
        color: #F8FAFC !important;
    }

    h3 {
        color: #CFFAFE !important;
    }

    p, label {
        color: #F1F5F9 !important;
    }

    .stSidebar {
        background: linear-gradient(
            180deg,
            #102A43,
            #164E63,
            #1E3A5F
        ) !important;
    }

    .stSidebar h1,
    .stSidebar h2,
    .stSidebar h3,
    .stSidebar p,
    .stSidebar label,
    .stSidebar span {
        color: #FFFFFF !important;
    }

    .stTextArea textarea {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        border: 2px solid #5EEAD4 !important;
        border-radius: 12px !important;
    }

    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        border: 2px solid #67E8F9 !important;
        border-radius: 10px !important;
    }

    div[data-baseweb="select"] span {
        color: #111827 !important;
    }

    .stButton > button {
        background: linear-gradient(
            90deg,
            #14B8A6,
            #4F46E5
        ) !important;

        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: bold !important;
        padding: 10px 20px !important;
    }

    [data-testid="stMetric"] {
        background: rgba(15, 35, 60, 0.75) !important;
        border: 1px solid #5EEAD4 !important;
        border-radius: 15px !important;
        padding: 15px !important;
    }

    [data-testid="stMetricLabel"] {
        color: #E0F2FE !important;
    }

    [data-testid="stMetricValue"] {
        color: #FFFFFF !important;
    }

    .home-description {
        background: linear-gradient(
            90deg,
            rgba(20, 184, 166, 0.25),
            rgba(79, 70, 229, 0.25)
        );
        border: 1px solid #5EEAD4;
        border-radius: 15px;
        padding: 22px;
        margin-top: 15px;
        margin-bottom: 25px;
        color: #F8FAFC !important;
        font-size: 19px;
        line-height: 1.8;
    }

    .service-card {
        background: rgba(15, 35, 60, 0.70);
        border: 1px solid #38BDF8;
        border-radius: 16px;
        padding: 20px;
        min-height: 180px;
    }

    .service-card h3 {
        color: #FFFFFF !important;
    }

    .service-card p {
        color: #E2E8F0 !important;
        font-size: 16px;
        line-height: 1.6;
    }

    </style>
    """, unsafe_allow_html=True)


# ==================================================
# LIGHT MODE CSS
# ==================================================

else:

    st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #E6FFFA,
            #EAF4FF,
            #F3E8FF
        ) !important;
    }

    [data-testid="stHeader"] {
        background: transparent !important;
    }

    h1 {
        color: #12355B !important;
    }

    h2 {
        color: #173F5F !important;
    }

    h3 {
        color: #164E63 !important;
    }

    p, label {
        color: #1E293B !important;
    }

    .stSidebar {
        background: linear-gradient(
            180deg,
            #CFFAFE,
            #DBEAFE,
            #EDE9FE
        ) !important;
    }

    .stSidebar h1,
    .stSidebar h2,
    .stSidebar h3,
    .stSidebar p,
    .stSidebar label,
    .stSidebar span {
        color: #12355B !important;
        font-weight: 500 !important;
    }

    .stTextArea textarea {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        border: 2px solid #38BDF8 !important;
        border-radius: 12px !important;
    }

    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #111827 !important;
        border: 2px solid #7DD3FC !important;
        border-radius: 10px !important;
    }

    div[data-baseweb="select"] span {
        color: #111827 !important;
    }

    .stButton > button {
        background: linear-gradient(
            90deg,
            #0EA5A4,
            #4F46E5
        ) !important;

        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: bold !important;
        padding: 10px 20px !important;
    }

    [data-testid="stMetric"] {
        background: #FFFFFF !important;
        border: 1px solid #A5F3FC !important;
        border-radius: 15px !important;
        padding: 15px !important;
    }

    [data-testid="stMetricLabel"] {
        color: #334155 !important;
    }

    [data-testid="stMetricValue"] {
        color: #12355B !important;
    }

    .home-description {
        background: linear-gradient(
            90deg,
            #FFFFFF,
            #F0FDFA,
            #EEF2FF
        );
        border: 1px solid #7DD3FC;
        border-radius: 15px;
        padding: 22px;
        margin-top: 15px;
        margin-bottom: 25px;
        color: #173F5F !important;
        font-size: 19px;
        line-height: 1.8;
        box-shadow: 0px 5px 15px rgba(30, 64, 175, 0.10);
    }

    .service-card {
        background: rgba(255, 255, 255, 0.85);
        border: 1px solid #7DD3FC;
        border-radius: 16px;
        padding: 20px;
        min-height: 180px;
        box-shadow: 0px 5px 15px rgba(30, 64, 175, 0.08);
    }

    .service-card h3 {
        color: #12355B !important;
    }

    .service-card p {
        color: #334155 !important;
        font-size: 16px;
        line-height: 1.6;
    }

    </style>
    """, unsafe_allow_html=True)


# ==================================================
# HEADER + DARK MODE TOGGLE
# ==================================================

title_col, theme_col = st.columns([8, 2])

with title_col:

    st.title("Multi-Agent AI Career Assistant")


with theme_col:

    dark_mode = st.toggle(
        "Dark Mode",
        value=st.session_state.dark_mode
    )

    if dark_mode != st.session_state.dark_mode:

        st.session_state.dark_mode = dark_mode

        st.rerun()


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("AI SERVICES")

option = st.sidebar.radio(
    "Select Service",
    [
        "Home",
        "Technical Interview",
        "Coding Assessment",
        "Career Guidance",
        "Score History",
        "Dashboard"
    ]
)


# ==================================================
# COORDINATOR
# ==================================================

selected_agent = select_agent(option)


# ==================================================
# HOME
# ==================================================

if option == "Home":

    st.header("Welcome to the Multi-Agent AI Career Assistant")

    st.markdown("""
    <div class="home-description">
        This intelligent platform helps students improve their
        technical interview skills, practice coding assessments,
        discover suitable career paths and track their overall
        performance in one centralized system.
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Explore AI Services")

    col1, col2, col3 = st.columns(3)


    with col1:

        st.markdown("""
        <div class="service-card">
            <h3>Technical Interview</h3>
            <p>
            Practice technical interview questions and receive
            automatic score-based feedback to improve your
            interview preparation.
            </p>
        </div>
        """, unsafe_allow_html=True)


    with col2:

        st.markdown("""
        <div class="service-card">
            <h3>Coding Assessment</h3>
            <p>
            Solve Python programming questions and evaluate
            your programming logic and coding skills.
            </p>
        </div>
        """, unsafe_allow_html=True)


    with col3:

        st.markdown("""
        <div class="service-card">
            <h3>Career Guidance</h3>
            <p>
            Enter your technical skills and receive suitable
            career recommendations based on your abilities.
            </p>
        </div>
        """, unsafe_allow_html=True)


    st.divider()

    st.subheader("Platform Features")

    col1, col2 = st.columns(2)

    with col1:

        st.write("Technical Interview Preparation")

        st.write("Coding Skill Assessment")

        st.write("Career Recommendations")


    with col2:

        st.write("Performance Score Tracking")

        st.write("Dashboard Analytics")

        st.write("Centralized Multi-Agent System")


# ==================================================
# TECHNICAL INTERVIEW
# ==================================================

elif option == "Technical Interview":

    st.header(selected_agent)

    questions = {
        "What is Python?": ["programming", "language"],
        "What is Machine Learning?": ["data", "learn"],
        "What is SQL?": ["database", "query"],
        "What is Artificial Intelligence?": ["machine", "intelligence"]
    }


    question = st.selectbox(
        "Select an Interview Question",
        list(questions.keys())
    )


    answer = st.text_area(
        "Enter Your Answer",
        height=180
    )


    if st.button("Submit Answer"):

        if answer.strip() == "":

            st.warning("Please enter your answer!")

        else:

            answer_lower = answer.lower()

            keywords = questions[question]

            score = 0


            for word in keywords:

                if word in answer_lower:

                    score += 5


            save_score(
                selected_agent,
                question,
                score
            )


            st.success(
                "Answer Submitted Successfully!"
            )


            st.write(
                "Your Answer:",
                answer
            )


            st.metric(
                "Interview Score",
                f"{score}/10"
            )


            if score >= 8:

                st.success(
                    "Feedback: Excellent Answer!"
                )


            elif score >= 5:

                st.info(
                    "Feedback: Good Answer! Add more details."
                )


            else:

                st.warning(
                    "Feedback: Please improve your explanation."
                )


# ==================================================
# CODING ASSESSMENT
# ==================================================

elif option == "Coding Assessment":

    st.header(selected_agent)


    questions = {

        "Even or Odd":
        "Write a Python program to check whether a number is Even or Odd.",

        "Largest Number":
        "Write a Python program to find the largest of two numbers.",

        "Sum of Numbers":
        "Write a Python program to find the sum of two numbers."

    }


    selected_question = st.selectbox(
        "Select Coding Question",
        list(questions.keys())
    )


    st.subheader(
        questions[selected_question]
    )


    code = st.text_area(
        "Write Your Python Code Here",
        height=250
    )


    if st.button("Evaluate Code"):

        if code.strip() == "":

            st.warning(
                "Please enter your code!"
            )

        else:

            score = 0


            if selected_question == "Even or Odd":

                if "%" in code and "if" in code:

                    score = 10

                else:

                    score = 5


            elif selected_question == "Largest Number":

                if "if" in code:

                    score = 10

                else:

                    score = 5


            elif selected_question == "Sum of Numbers":

                if "+" in code:

                    score = 10

                else:

                    score = 5


            save_score(
                selected_agent,
                selected_question,
                score
            )


            st.success(
                "Code Submitted Successfully!"
            )


            st.metric(
                "Coding Score",
                f"{score}/10"
            )


            if score == 10:

                st.success(
                    "Feedback: Excellent! Correct programming logic detected."
                )

            else:

                st.warning(
                    "Feedback: Please check your programming logic."
                )


# ==================================================
# CAREER GUIDANCE
# ==================================================

elif option == "Career Guidance":

    st.header(selected_agent)

    st.write(
        "Enter your skills to get career recommendations."
    )


    skills = st.text_area(
        "Enter Your Skills",
        placeholder="Example: Python, SQL, Machine Learning",
        height=150
    )


    if st.button("Get Career Recommendation"):

        if skills.strip() == "":

            st.warning(
                "Please enter your skills!"
            )

        else:

            skills_lower = skills.lower()

            recommendations = []


            if "python" in skills_lower:

                recommendations.append(
                    "Python Developer"
                )


            if "sql" in skills_lower:

                recommendations.append(
                    "Data Analyst"
                )


            if "machine learning" in skills_lower:

                recommendations.append(
                    "Machine Learning Engineer"
                )


            if "java" in skills_lower:

                recommendations.append(
                    "Java Developer"
                )


            if "html" in skills_lower or "css" in skills_lower:

                recommendations.append(
                    "Web Developer"
                )


            if len(recommendations) > 0:

                st.success(
                    "Career Recommendations Generated!"
                )


                st.subheader(
                    "Recommended Careers"
                )


                for career in recommendations:

                    st.write(career)


                st.subheader(
                    "Skills to Improve"
                )

                st.write(
                    "Data Structures and Algorithms"
                )

                st.write(
                    "Communication Skills"
                )

                st.write(
                    "Problem Solving"
                )


            else:

                st.warning(
                    "No matching career found. "
                    "Try Python, SQL, Java, HTML, CSS "
                    "or Machine Learning."
                )


# ==================================================
# SCORE HISTORY
# ==================================================

elif option == "Score History":

    st.header("Score History")

    data = get_scores()


    if len(data) == 0:

        st.warning(
            "No scores available!"
        )

    else:

        st.subheader(
            "Saved Scores"
        )


        for row in data:

            st.write(
                f"ID: {row[0]} | "
                f"Agent: {row[1]} | "
                f"Question: {row[2]} | "
                f"Score: {row[3]}/10"
            )


# ==================================================
# DASHBOARD
# ==================================================

elif option == "Dashboard":

    st.header(
        "AI Career Assistant Dashboard"
    )

    data = get_scores()


    if len(data) == 0:

        st.warning(
            "No scores available yet!"
        )

    else:

        interview_scores = []

        coding_scores = []


        for row in data:

            if row[1] == "Interview Agent":

                interview_scores.append(
                    row[3]
                )


            elif row[1] == "Coding Agent":

                coding_scores.append(
                    row[3]
                )


        total_interview = len(
            interview_scores
        )

        total_coding = len(
            coding_scores
        )

        total_attempts = (
            total_interview +
            total_coding
        )

        all_scores = (
            interview_scores +
            coding_scores
        )

        average_score = (
            sum(all_scores) /
            len(all_scores)
        )


        st.subheader(
            "Performance Summary"
        )


        col1, col2 = st.columns(2)


        with col1:

            st.metric(
                "Interview Attempts",
                total_interview
            )

            st.metric(
                "Total Attempts",
                total_attempts
            )


        with col2:

            st.metric(
                "Coding Attempts",
                total_coding
            )

            st.metric(
                "Average Score",
                f"{round(average_score, 2)}/10"
            )


        if average_score >= 8:

            st.success(
                "Excellent Performance! Keep it up!"
            )


        elif average_score >= 5:

            st.info(
                "Good Performance! Practice more to improve."
            )


        else:

            st.warning(
                "Keep practicing! Your performance will improve."
            )