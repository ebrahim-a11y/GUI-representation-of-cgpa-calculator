import streamlit as st

# Function to calculate GP
def calculate_gp(marks):
    if marks >= 85: return 4.0
    elif marks >= 80: return 3.7
    elif marks >= 75: return 3.3
    elif marks >= 70: return 3.0
    elif marks >= 65: return 2.7
    elif marks >= 60: return 2.3
    elif marks >= 55: return 2.0
    elif marks >= 50: return 1.7
    else: return 0.0

st.set_page_config(page_title="GPA Calculator", page_icon="🎓", layout="centered")

# Custom CSS for aesthetics
st.markdown("""
    <style>
    .stApp {
        background-color: #0f172a;
        color: white;
    }
    .stTextInput > div > div > input {
        background-color: #1e293b;
        color: white;
    }
    .stNumberInput > div > div > input {
        background-color: #1e293b;
        color: white;
    }
    h1 {
        color: #818cf8;
        text-align: center;
    }
    .metric-card {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #334155;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🎓 GPA Calculator")
st.write("Calculate your Grade Point Average simply and effectively.")

if 'courses' not in st.session_state:
    st.session_state.courses = []

with st.expander("Add a Course", expanded=True):
    c_name = st.text_input("Course Name", placeholder="e.g. Mathematics")
    col1, col2 = st.columns(2)
    with col1:
        c_credit = st.number_input("Credit Hours", min_value=1, max_value=6, value=3)
    with col2:
        c_marks = st.number_input("Marks", min_value=0, max_value=100, value=85)
    
    if st.button("Add Course"):
        if c_name:
            gp = calculate_gp(c_marks)
            st.session_state.courses.append({
                "name": c_name,
                "credit": c_credit,
                "marks": c_marks,
                "gp": gp
            })
            st.success(f"Added {c_name}!")
        else:
            st.error("Please enter a course name.")

# Display Courses
if st.session_state.courses:
    st.markdown("---")
    st.subheader("Your Courses")
    
    total_points = 0
    total_credits = 0
    
    for i, course in enumerate(st.session_state.courses):
        col1, col2, col3, col4 = st.columns([3, 2, 2, 1])
        with col1: st.write(f"**{course['name']}**")
        with col2: st.write(f"{course['credit']} Credits")
        with col3: st.write(f"{course['marks']} Marks ({course['gp']} GP)")
        with col4: 
            if st.button("🗑️", key=f"del_{i}"):
                st.session_state.courses.pop(i)
                st.rerun()

        total_points += course['gp'] * course['credit']
        total_credits += course['credit']

    st.markdown("---")
    
    if total_credits > 0:
        gpa = total_points / total_credits
        st.markdown(f"""
        <div class="metric-card">
            <h2>Your GPA</h2>
            <h1 style="font-size: 3.5rem; color: #4ade80;">{gpa:.2f}</h1>
            <p>Total Credits: {total_credits}</p>
        </div>
        """, unsafe_allow_html=True)
    
    if st.button("Reset All"):
        st.session_state.courses = []
        st.rerun()
