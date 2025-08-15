import streamlit as st
import math, re

st.title("🔐 Password Strength Meter")
pwd = st.text_input("Enter password", type="password")

def entropy(p):
    if not p: return 0
    size = 0
    if re.search(r"[a-z]", p): size += 26
    if re.search(r"[A-Z]", p): size += 26
    if re.search(r"[0-9]", p): size += 10
    if re.search(r"[^\w]", p): size += 33
    return len(p) * math.log2(size)

def feedback(p):
    tips=[]
    if len(p) < 12: tips.append("Use at least 12 characters")
    if not re.search(r"[A-Z]", p): tips.append("Add uppercase letters")
    if not re.search(r"[0-9]", p): tips.append("Add digits")
    if not re.search(r"[^\w]", p): tips.append("Add symbols")
    return tips

if pwd:
    H=entropy(pwd)
    score=min(100,int(H/1.2))
    st.write(f"Entropy: {H:.1f} bits, Score: {score}/100")
    st.progress(score/100)
    tips=feedback(pwd)
    if tips:
        st.warning("Suggestions:\n- " + "\n- ".join(tips))
    else:
        st.success("Strong password!")
