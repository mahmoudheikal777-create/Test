import random
import streamlit as st

st.title("🎮 لعبة تخمين الرقم - Run Code Academy")
st.write("الكمبيوتر اختار رقم من 1 إلى 10، تقدر تخمنه؟")

# حفظ الرقم السري عشان ما يتغيرش مع كل ضغطة زرار
if 'target' not in st.session_state:
    st.session_state.target = random.randint(1, 10)
    st.session_state.attempts = 0

user_guess = st.number_input("دخل رقمك هنا:", min_value=1, max_value=10, step=1)

if st.button("تأكيد التخمين"):
    st.session_state.attempts += 1
    
    if user_guess < st.session_state.target:
        st.warning("📈 رقم صغير جداً، جرب رقم أكبر!")
    elif user_guess > st.session_state.target:
        st.warning("📉 رقم كبير جداً، جرب رقم أصغر!")
    else:
        st.success(f"🎉 برافو عليك! كسبت في {st.session_state.attempts} محاولات.")
        # إعادة ضبط اللعبة للبداية
        st.session_state.target = random.randint(1, 10)
        st.session_state.attempts = 0
