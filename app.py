import streamlit as st
from assistant import draft, DRILLS
st.title("Tennis Coaching Assistant")
st.caption("Fictional ratings only. No personal information.")
scores={k:st.slider(k.title(),0,100,60) for k in DRILLS}
ai=st.checkbox("Use optional OpenAI API (sends fictional ratings)")
if st.button("Draft practice note"):
    try: st.write(draft(scores,ai))
    except Exception: st.warning("AI unavailable. "+draft(scores))
