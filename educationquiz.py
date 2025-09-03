import streamlit as st
import random

st.set_page_config(page_title="🎓 Education App", layout="centered")

# --- Safe rerun function (works for all versions) ---
def safe_rerun():
    try:
        st.rerun()  # new versions
    except AttributeError:
        st.experimental_rerun()  # older versions

# --- Sidebar Navigation ---
st.sidebar.title("📚 Navigation")
mode = st.sidebar.radio("Choose a mode:", ["Quiz Game", "Subject Explanations"])

# ===================== QUIZ GAME =====================
if mode == "Quiz Game":
    st.title("🎓 Education Quiz Game")
    st.write("Test your knowledge across subjects with random questions!")

    # --- Questions Pool ---
    questions = [
        # General
        {
            "question": "What is the capital of France?",
            "options": ["Berlin", "Madrid", "Paris", "Rome"],
            "answer": "Paris"
        },
        {
            "question": "Who is known as the father of modern physics?",
            "options": ["Isaac Newton", "Albert Einstein", "Nikola Tesla", "Galileo"],
            "answer": "Albert Einstein"
        },
        {
            "question": "What is 12 × 8?",
            "options": ["96", "88", "108", "112"],
            "answer": "96"
        },
        {
            "question": "Which gas do plants release during photosynthesis?",
            "options": ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"],
            "answer": "Oxygen"
        },

        # Mathematics
        {
            "question": "What is the square root of 144?",
            "options": ["10", "11", "12", "13"],
            "answer": "12"
        },
        {
            "question": "Solve: 15 × 8",
            "options": ["120", "110", "130", "140"],
            "answer": "120"
        },
        {
            "question": "What is the value of π (pi) up to 2 decimal places?",
            "options": ["3.12", "3.14", "3.15", "3.20"],
            "answer": "3.14"
        },
        {
            "question": "If a triangle has angles 90°, 45°, and x°, what is x?",
            "options": ["35°", "45°", "55°", "65°"],
            "answer": "45°"
        },

        # Science
        {
            "question": "What planet is known as the Red Planet?",
            "options": ["Earth", "Mars", "Venus", "Jupiter"],
            "answer": "Mars"
        },
        {
            "question": "What is the chemical symbol for water?",
            "options": ["H2", "O2", "H2O", "CO2"],
            "answer": "H2O"
        },
        {
            "question": "What part of the cell contains genetic material?",
            "options": ["Cytoplasm", "Nucleus", "Mitochondria", "Ribosome"],
            "answer": "Nucleus"
        },
        {
            "question": "Which gas is most abundant in Earth's atmosphere?",
            "options": ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"],
            "answer": "Nitrogen"
        },

        # English
        {
            "question": "Who wrote 'Pride and Prejudice'?",
            "options": ["Jane Austen", "Charles Dickens", "Mark Twain", "William Shakespeare"],
            "answer": "Jane Austen"
        },
        {
            "question": "What is a synonym for 'happy'?",
            "options": ["Sad", "Joyful", "Angry", "Confused"],
            "answer": "Joyful"
        },
        {
            "question": "Which word is a noun?",
            "options": ["Run", "Quickly", "Happiness", "Blue"],
            "answer": "Happiness"
        },
        {
            "question": "What is the opposite of 'ancient'?",
            "options": ["Old", "Modern", "Historic", "Past"],
            "answer": "Modern"
        },

        # History
        {
            "question": "Who was the first President of the United States?",
            "options": ["Abraham Lincoln", "George Washington", "Thomas Jefferson", "John Adams"],
            "answer": "George Washington"
        },
        {
            "question": "In what year did World War II end?",
            "options": ["1942", "1945", "1948", "1950"],
            "answer": "1945"
        },
        {
            "question": "Which empire built the Colosseum?",
            "options": ["Greek", "Roman", "Persian", "Egyptian"],
            "answer": "Roman"
        }
    ]

    # --- Random Question ---
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "q_index" not in st.session_state:
        st.session_state.q_index = random.randint(0, len(questions)-1)
    if "answered" not in st.session_state:
        st.session_state.answered = False

    q = questions[st.session_state.q_index]
    st.subheader(q["question"])
    choice = st.radio("Choose an answer:", q["options"], index=None)

    if st.button("Submit"):
        if choice:
            if choice == q["answer"]:
                st.success("✅ Correct!")
                st.session_state.score += 1
            else:
                st.error(f"❌ Wrong! The correct answer is: **{q['answer']}**")
            st.session_state.answered = True

    if st.session_state.answered:
        if st.button("Next Question"):
            st.session_state.q_index = random.randint(0, len(questions)-1)
            st.session_state.answered = False
            safe_rerun()

    st.info(f"Your Score: {st.session_state.score}")

# ===================== SUBJECT EXPLANATIONS =====================
elif mode == "Subject Explanations":
    st.title("📘 Subject Explanations")
    st.write("Choose a subject to learn more:")

    subject = st.selectbox(
        "Select a subject:",
        ["Mathematics", "Science", "History", "English"]
    )

    if subject == "Mathematics":
        st.subheader("📐 Mathematics")
        st.write("""
        Mathematics is the study of numbers, shapes, patterns, and logic.
        
        - **Arithmetic**: Deals with basic operations like addition, subtraction, multiplication, and division.  
        - **Algebra**: Uses symbols and letters to represent numbers in equations.  
        - **Geometry**: Focuses on shapes, sizes, and the properties of space.  
        - **Statistics**: Involves data collection, analysis, and interpretation.  

        Mathematics is important because it improves problem-solving and logical thinking skills.
        """)

    elif subject == "Science":
        st.subheader("🔬 Science")
        st.write("""
        Science is the systematic study of the natural world through observation and experiments.  

        - **Physics**: The study of matter, energy, and forces.  
        - **Chemistry**: The study of substances and how they change.  
        - **Biology**: The study of living organisms.  
        - **Earth Science**: The study of the Earth, space, and environment.  

        Science helps us understand how the universe works and improves technology and medicine.
        """)

    elif subject == "History":
        st.subheader("🏛 History")
        st.write("""
        History is the study of past events, people, and societies.  

        - It helps us understand how civilizations developed.  
        - We learn about leaders, wars, revolutions, and cultural achievements.  
        - History gives lessons from the past to build a better future.  

        Example: World War II (1939–1945) changed world politics and led to the formation of the United Nations.
        """)

    elif subject == "English":
        st.subheader("📖 English")
        st.write("""
        English is the study of language, literature, and communication.  

        - **Grammar**: Rules of sentence structure.  
        - **Vocabulary**: Building word knowledge.  
        - **Literature**: Reading novels, poems, and plays (e.g., Shakespeare, Jane Austen).  
        - **Writing & Speaking**: Improves communication skills.  

        English is a global language and is essential for international communication.
        """)
