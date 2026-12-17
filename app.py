import streamlit as st

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Career Recommendation System",
    page_icon="🎓",
    layout="wide"
)

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}

h1 {
    color: #1e3a8a;
}

h2, h3 {
    color: #2563eb;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    font-weight: bold;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.title("🎓 Career Navigator")
st.sidebar.write("Explore your future career.")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    ["Home", "About Project", "Career Information"]
)

st.sidebar.info("AI-Based Career Guidance System")

# HEADER
st.title("🎓 AI-Based Career Recommendation System")
st.write(
    "Discover suitable careers based on your skills, "
    "favorite subjects and interests."
)

# CAREER DATABASE
careers = {
    "Data Scientist": {
        "skills": ["Programming", "Mathematics", "Problem Solving"],
        "interests": ["Technology"],
        "description": "Analyzes data to discover useful information.",
        "scope": "Opportunities in AI, finance and technology."
    },
    "AI Engineer": {
        "skills": ["Programming", "Mathematics", "Problem Solving"],
        "interests": ["Technology"],
        "description": "Develops intelligent AI-based applications.",
        "scope": "Growing opportunities in artificial intelligence."
    },
    "Web Developer": {
        "skills": ["Programming", "Creativity"],
        "interests": ["Technology", "Arts"],
        "description": "Creates and maintains websites.",
        "scope": "Opportunities in software companies and freelancing."
    },
    "Doctor": {
        "skills": ["Problem Solving", "Communication"],
        "interests": ["Healthcare"],
        "description": "Diagnoses and treats patients.",
        "scope": "Opportunities in hospitals and healthcare."
    },
    "Graphic Designer": {
        "skills": ["Creativity", "Designing"],
        "interests": ["Arts"],
        "description": "Creates visual designs and graphics.",
        "scope": "Opportunities in digital media and design."
    },
    "Digital Marketer": {
        "skills": ["Communication", "Creativity"],
        "interests": ["Business"],
        "description": "Promotes products and services online.",
        "scope": "Growing demand in digital businesses."
    },
    "Cybersecurity Analyst": {
        "skills": ["Programming", "Problem Solving"],
        "interests": ["Technology"],
        "description": "Helps protect computer systems and data.",
        "scope": "Growing demand in cybersecurity."
    },
    "Software Engineer": {
        "skills": ["Programming", "Problem Solving", "Mathematics"],
        "interests": ["Technology"],
        "description": "Designs and develops software applications.",
        "scope": "Opportunities in software development."
    },
    "Accountant": {
        "skills": ["Mathematics", "Problem Solving"],
        "interests": ["Business"],
        "description": "Manages financial records and accounts.",
        "scope": "Opportunities in companies and finance."
    },
    "Teacher": {
        "skills": ["Communication", "Creativity"],
        "interests": ["Teaching"],
        "description": "Educates and guides students.",
        "scope": "Opportunities in schools and education."
    }
}

# HOME PAGE
if page == "Home":

    st.header("Personal Information")

    name = st.text_input("Enter your name")

    age = st.number_input(
        "Enter your age",
        min_value=13,
        max_value=100,
        value=18
    )

    qualification = st.selectbox(
        "Select your qualification",
        ["Matric", "Intermediate", "Bachelor's", "Master's", "Other"]
    )

    st.header("Subject Information")

    favorite_subject = st.text_input("Your favorite subject")
    strongest_subject = st.text_input("Your strongest subject")

    st.header("Skills")

    skills = st.multiselect(
        "Select your skills",
        [
            "Programming",
            "Problem Solving",
            "Communication",
            "Creativity",
            "Mathematics",
            "Designing"
        ]
    )

    st.header("Career Interests")

    interests = st.multiselect(
        "Select your interests",
        ["Technology", "Healthcare", "Business", "Arts", "Teaching"]
    )

    work_style = st.selectbox(
        "Preferred working style",
        [
            "Office Work",
            "Remote Work",
            "Team-Based Work",
            "Creative Work",
            "Field Work"
        ]
    )

    # RECOMMENDATION BUTTON
    if st.button("Get Career Recommendations"):

        if (
            name.strip()
            and favorite_subject.strip()
            and strongest_subject.strip()
            and skills
            and interests
        ):

            st.success(f"Welcome {name}!")

            results = []

            total_possible_score = len(skills) + (2 * len(interests))

            for career, details in careers.items():

                score = 0

                for skill in skills:
                    if skill in details["skills"]:
                        score += 1

                for interest in interests:
                    if interest in details["interests"]:
                        score += 2

                if score > 0:

                    percentage = (
                        score / total_possible_score
                    ) * 100

                    results.append(
                        (career, score, percentage, details)
                    )

            results.sort(
                key=lambda item: item[1],
                reverse=True
            )

            st.header("🏆 Your Career Recommendations")

            if results:

                for career, score, percentage, details in results:

                    with st.container(border=True):

                        st.subheader("🎓 " + career)

                        st.write(details["description"])

                        st.write(
                            "**Required Skills:**",
                            ", ".join(details["skills"])
                        )

                        st.write(
                            "**Future Scope:**",
                            details["scope"]
                        )

                        st.write("**Match Score:**", score)

                        st.write(
                            "**Match Percentage:**",
                            f"{percentage:.1f}%"
                        )

                        st.progress(
                            min(int(percentage), 100)
                        )

                # CAREER COMPARISON CHART
                st.header("📊 Career Comparison")

                chart_data = {
                    career: percentage
                    for career, score, percentage, details in results
                }

                st.bar_chart(chart_data)

                # DOWNLOAD REPORT
                report = f"""
AI-BASED CAREER RECOMMENDATION SYSTEM

PERSONAL INFORMATION

Name: {name}
Age: {age}
Qualification: {qualification}

SUBJECT INFORMATION

Favorite Subject: {favorite_subject}
Strongest Subject: {strongest_subject}

SKILLS AND INTERESTS

Skills: {', '.join(skills)}
Interests: {', '.join(interests)}
Working Style: {work_style}

CAREER RECOMMENDATIONS

"""

                for career, score, percentage, details in results:

                    report += f"""
Career: {career}
Description: {details['description']}
Required Skills: {', '.join(details['skills'])}
Future Scope: {details['scope']}
Match Score: {score}
Match Percentage: {percentage:.1f}%

------------------------------
"""

                st.download_button(
                    label="📥 Download Career Report",
                    data=report,
                    file_name="Career_Report.txt",
                    mime="text/plain"
                )

            else:
                st.warning("No matching careers found.")

        else:
            st.warning(
                "Please complete all required fields "
                "and select skills and interests."
            )

# ABOUT PAGE
elif page == "About Project":

    st.header("About Career Recommendation System")

    st.write("""
    The AI-Based Career Recommendation System helps
    students explore suitable career options.

    The system uses selected skills and career interests
    to calculate matching scores.

    Main Features:
    - Personal Information Collection
    - Subject Selection
    - Skills Selection
    - Career Interests
    - Career Recommendations
    - Match Percentage
    - Career Comparison Chart
    - Downloadable Career Report
    """)

# CAREER INFORMATION PAGE
elif page == "Career Information":

    st.header("Available Career Information")

    for career, details in careers.items():

        with st.expander(career):

            st.write(details["description"])

            st.write(
                "**Required Skills:**",
                ", ".join(details["skills"])
            )

            st.write("**Future Scope:**", details["scope"])

# FOOTER
st.divider()

st.caption(
    "AI-Based Career Recommendation System | "
    "Educational Project"
)