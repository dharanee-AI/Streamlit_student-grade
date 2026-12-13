import streamlit as st


def get_grade(mark):
    """Return the letter grade for a mark from 0 to 100.

    Replace this with your Day 2 function if your scale is different.
    """
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"


st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide",
)

st.markdown(
    """
    <style>
        :root {
            --navy: #172554;
            --blue: #2563eb;
            --soft-blue: #eff6ff;
            --ink: #1e293b;
            --muted: #64748b;
            --line: #e2e8f0;
        }
        .stApp {
            background: linear-gradient(135deg, #f8fafc 0%, #eef6ff 100%);
            color: var(--ink);
        }
        [data-testid="stHeader"] {
            background: transparent;
        }
        .block-container {
            max-width: 1180px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        .app-header {
            display: flex;
            align-items: center;
            gap: 16px;
            margin-bottom: 1.25rem;
        }
        .app-icon {
            display: grid;
            place-items: center;
            width: 58px;
            height: 58px;
            border-radius: 18px;
            background: linear-gradient(135deg, #2563eb, #7c3aed);
            box-shadow: 0 12px 28px rgba(37, 99, 235, 0.22);
            font-size: 30px;
        }
        .app-header h1 {
            margin: 0;
            color: var(--navy);
            font-size: 2.25rem;
            letter-spacing: -0.03em;
        }
        .app-header p {
            margin: 3px 0 0;
            color: var(--muted);
            font-size: 1rem;
        }
        [data-testid="stForm"] {
            border: 1px solid var(--line);
            border-radius: 18px;
            padding: 22px;
            background: rgba(255, 255, 255, 0.92);
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
        }
        [data-testid="stForm"] label p,
        [data-testid="stNumberInput"] label p {
            color: var(--ink);
            font-weight: 700;
        }
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input {
            border-radius: 10px;
            border: 1px solid var(--line);
        }
        .stButton > button,
        [data-testid="stFormSubmitButton"] button {
            width: 100%;
            border: 0;
            border-radius: 10px;
            background: linear-gradient(135deg, #2563eb, #4f46e5);
            color: white;
            font-weight: 700;
            padding: 0.55rem 1rem;
            box-shadow: 0 8px 18px rgba(37, 99, 235, 0.18);
        }
        .stButton > button:hover,
        [data-testid="stFormSubmitButton"] button:hover {
            border: 0;
            background: linear-gradient(135deg, #1d4ed8, #4338ca);
            color: white;
        }
        [data-testid="stMetric"] {
            border: 1px solid var(--line);
            border-radius: 16px;
            padding: 16px 18px;
            background: white;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
        }
        [data-testid="stMetricLabel"] {
            color: var(--muted);
            font-weight: 700;
        }
        [data-testid="stMetricValue"] {
            color: var(--navy);
        }
        [data-testid="stDataFrame"] {
            border: 1px solid var(--line);
            border-radius: 16px;
            overflow: hidden;
            background: white;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
        }
        [data-testid="stAlert"] {
            border-radius: 12px;
            border: 1px solid var(--line);
        }
        .section-title {
            color: var(--navy);
            font-size: 1.25rem;
            font-weight: 800;
            margin: 0.6rem 0 0.35rem;
        }
        .student-count {
            display: inline-block;
            margin-bottom: 0.65rem;
            border-radius: 999px;
            background: var(--soft-blue);
            color: #1d4ed8;
            padding: 6px 12px;
            font-size: 0.82rem;
            font-weight: 800;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="app-header">
        <div class="app-icon">🎓</div>
        <div>
            <h1>Student Grade Manager</h1>
            <p>Add marks and view class performance at a glance.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Streamlit reruns this whole script on every interaction.
# session_state keeps the list alive between those reruns.
if "students" not in st.session_state:
    st.session_state.students = []

# Form to add a student
left, right = st.columns([0.72, 1.28], gap="large")

with left:
    st.markdown('<div class="section-title">Add a student</div>', unsafe_allow_html=True)
    with st.form("add", clear_on_submit=True):
        name = st.text_input("Student name", placeholder="e.g. Alex Morgan")
        mark = st.number_input(
            "Mark",
            min_value=0,
            max_value=100,
            value=None,
            step=1,
            placeholder="0–100",
        )
        submitted = st.form_submit_button("Add student")

    if submitted:
        if not name.strip():
            st.error("Please enter a name.")
        elif mark is None:
            st.error("Please enter a mark from 0 to 100.")
        else:
            st.session_state.students.append(
                {"Name": name.strip(), "Mark": mark, "Grade": get_grade(mark)}
            )
            st.success(f"Added {name.strip()}.")

# Results table and class figures
with right:
    st.markdown('<div class="section-title">Class overview</div>', unsafe_allow_html=True)
    if st.session_state.students:
        st.markdown(
            f'<div class="student-count">{len(st.session_state.students)} student{"s" if len(st.session_state.students) != 1 else ""}</div>',
            unsafe_allow_html=True,
        )
        marks = [student["Mark"] for student in st.session_state.students]

        col1, col2, col3 = st.columns(3)
        col1.metric("Average", f"{sum(marks) / len(marks):.1f}")
        col2.metric("Highest", max(marks))
        col3.metric("Lowest", min(marks))

        st.markdown('<div class="section-title">Results</div>', unsafe_allow_html=True)
        st.dataframe(
            st.session_state.students,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Name": st.column_config.TextColumn("Student"),
                "Mark": st.column_config.ProgressColumn(
                    "Mark",
                    min_value=0,
                    max_value=100,
                    format="%d",
                ),
                "Grade": st.column_config.TextColumn("Grade"),
            },
        )
        if st.button("Clear all students", type="secondary"):
            st.session_state.students.clear()
            st.rerun()
    else:
        st.info("No students yet. Add the first student to get started.")