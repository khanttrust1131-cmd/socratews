import streamlit as st
import random
import time

st.set_page_config(
    page_title="Socrates Interactive Bibliography",
    page_icon="📚",
    layout="centered"
)

# -------- CSS: Animated Background --------
st.markdown("""
<style>
body {
    background: linear-gradient(270deg, #fde68a, #f59e0b, #fbbf24, #fcd34d);
    background-size: 800% 800%;
    animation: gradientBG 20s ease infinite;
    font-family: Arial, sans-serif;
}
@keyframes gradientBG {
    0%{background-position:0% 50%;}
    50%{background-position:100% 50%;}
    100%{background-position:0% 50%;}
}
.card {
    background: rgba(255,255,255,0.9); 
    padding: 25px; 
    border-radius: 20px; 
    box-shadow: 0 10px 30px rgba(0,0,0,0.1); 
    margin-bottom: 20px;
}
h1, h2, h3 { text-align:center; }
.section-title { font-size:24px; font-weight:700; color:#92400e; margin-bottom:5px; }
.sub-block { background:#fff7ed; padding:16px; border-radius:12px; border:1px solid #ffedd5; margin-bottom:12px; }
.sub-heading { font-weight:700; margin-bottom:4px; color:#92400e; }
</style>
""", unsafe_allow_html=True)

# -------- HEADER --------
st.markdown("<h1>🏛️ Socrates Interactive Bibliography</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center'>Learn about Socrates and test your knowledge!</p>", unsafe_allow_html=True)

# -------- DATA --------
bio_eng = [
    "Socrates of Athens, son of Sophroniscus and Phaenarete; philosopher and teacher.",
    "He wrote no books; everything we know about him comes from his students.",
    "He lived during the 5th century BCE, in Athens during the Peloponnesian War.",
    "He was tried for impiety and corrupting the youth; he drank hemlock as his sentence."
]

bio_greek = [
    "Σωκράτης Ἀθηναῖος, υἱὸς Σωφρονίσκου καὶ Φαιναρέτης· φιλόσοφος καὶ διδάσκαλος.",
    "Οὐκ ἔγραψε βιβλία· ὅσα δὲ γιγνώσκομεν περὶ αὐτοῦ, ἐκ τῶν μαθητῶν ἐστίν.",
    "Ἔζη κατὰ τὸν 5ον αἰῶνα π.Χ., ἐν Ἀθήναις κατὰ τὸν Πελοποννησιακὸν Πόλεμον.",
    "Ἐδικάζετο ὑπὲρ ἀσεβείας καὶ διαφθορᾶς τῶν νέων· ἔπιεν κώνειον."
]

sources = [
    "Plato — Dialogues (Apology, Phaedo, Crito, etc.)",
    "Xenophon — Memorabilia, Apology, Symposium",
    "Aristophanes — Clouds (satirical portrayal)",
    "Aristotle — Secondary references from students of Plato"
]

influence = [
    "Father of Western moral philosophy.",
    "Introduced the Socratic Method (elenchus).",
    "Influenced Plato → Aristotle → all of Western thought.",
    "Symbol of intellectual integrity and ethical inquiry."
]

# -------- LANGUAGE & SECTION --------
st.sidebar.title("Settings")
lang = st.sidebar.radio("Language", ["english", "ancient greek"])
section = st.sidebar.radio("Section", ["Biography", "Primary Sources", "Influence & Legacy", "Quiz"])

# -------- MAIN CARD --------
st.markdown('<div class="card">', unsafe_allow_html=True)

# ---- BIOGRAPHY ----
if section == "Biography":
    st.markdown('<div class="section-title">Biography</div>', unsafe_allow_html=True)
    chosen = bio_eng if lang=="english" else bio_greek
    for line in chosen:
        st.markdown(f"<p>{line}</p>", unsafe_allow_html=True)

# ---- SOURCES ----
elif section == "Primary Sources":
    st.markdown('<div class="section-title">Primary Sources</div>', unsafe_allow_html=True)
    for src in sources:
        st.markdown(f"""
        <div class="sub-block">
            <div class="sub-heading">📘 Source</div>
            <p>{src}</p>
        </div>
        """, unsafe_allow_html=True)

# ---- INFLUENCE ----
elif section == "Influence & Legacy":
    st.markdown('<div class="section-title">Influence & Legacy</div>', unsafe_allow_html=True)
    for point in influence:
        st.markdown(f"""
        <div class="sub-block">
            <div class="sub-heading">⭐ Contribution</div>
            <p>{point}</p>
        </div>
        """, unsafe_allow_html=True)

# ---- QUIZ ----
elif section == "Quiz":
    st.markdown('<div class="section-title">🧠 Socratic Quiz</div>', unsafe_allow_html=True)
    st.write("Answer the questions about Socrates!")

    # Question 1
    q1 = st.radio("1️⃣ Who was Socrates' mother?", 
                  ["Sophroniscus", "Phaenarete", "Plato", "Xenophon"], key="q1")
    # Question 2
    q2 = st.radio("2️⃣ What method is Socrates famous for?", 
                  ["Elenchus", "Deduction", "Dialectic", "Syllogism"], key="q2")
    # Question 3
    q3 = st.radio("3️⃣ How did Socrates die?", 
                  ["He was executed by poison (hemlock)", 
                   "Battle", "Old age", "Exile"], key="q3")

    if st.button("Submit Answers"):
        score = 0
        if q1=="Phaenarete": score+=1
        if q2=="Elenchus": score+=1
        if q3=="He was executed by poison (hemlock)": score+=1
        st.success(f"You scored {score}/3!")

        if score==3:
            st.balloons()
            st.write("Perfect! You're a true Socratic scholar! 🎉")
        elif score==2:
            st.write("Not bad! Almost there 🏛️")
        else:
            st.write("Keep learning! Socrates would approve 😉")

st.markdown("</div>", unsafe_allow_html=True)

# -------- RANDOM FUN FACT (GAMEY FEEL) --------
with st.expander("💡 Fun Fact"):
    facts = [
        "Socrates never wrote a book — all info comes from students.",
        "Plato wrote down Socratic dialogues.",
        "He drank hemlock at age 70.",
        "Socrates' trial was for impiety and corrupting youth.",
        "Socrates influenced every major Western philosopher after him."
    ]
    if st.button("Get Fun Fact"):
        st.success(random.choice(facts))

# -------- POWER SLIDER (Easter egg) --------
st.subheader("⚡ Knowledge Power Meter")
power = st.slider("Your philosophical power level", 0, 9000, 5000)
if power > 8000:
    st.error("IT'S OVER 9000! You are a Socratic titan 🔥")
elif power > 6000:
    st.success("High-level philosopher energy 💡")
elif power > 3000:
    st.info("Beginner philosopher mode…")
else:
    st.write("💤 Meditate, young Socrates…")
