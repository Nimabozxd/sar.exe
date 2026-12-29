import streamlit as st

st.set_page_config(
    page_title="sar.exe",
    page_icon="❤️"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #160b18, #35132e);
}
h1, h2, h3, p, label {
    color: white !important;
    text-align: center;
}
.stButton button {
    background: #e94b91;
    color: white;
    border-radius: 12px;
    border: none;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

if "step" not in st.session_state:
    st.session_state.step = 0

st.markdown("""
<h1 style="text-align:center">sar.exe</h1>
<hr>
""", unsafe_allow_html=True)

# شروع برنامه
if st.session_state.step == 0:

    st.write("سلام بیبی گرل")
    st.write("قبل شروع باید بدونی بابایی جامه میدره")

    name = st.text_input("اسمت چیه؟")

    if st.button("ادامه"):
        st.session_state.step = 1
        st.rerun()

# سؤال اول
elif st.session_state.step == 1:

    st.write("خودم میدونم سارایی")
    st.write("سؤال مهم:")

    a = st.radio(
        ". نیما رو دوست داری؟",
        ["1)عاشقشم", "2)نه اصلا"],
        index=None
    )

    if st.button("جوابت"):
        if a is None:
            st.warning("یه جواب انتخاب کن")
        else:
            st.session_state.a = a
            st.session_state.step = 2
            st.rerun()

# سؤال دوم
elif st.session_state.step == 2:

    if st.session_state.a == "1)عاشقشم":
        st.write("میدونم")
    else:
        st.write("جواب اشتباه")

    st.write("۲. به نظرت نیما چطوره؟")

    b = st.radio(
        "جوابت:",
        [
            "1) خیلی خوبه",
            "2) جذاب ترین پسر دنیاست",
            "3) زیادی رو مخه"
        ],
        index=None
    )

    if st.button("ثبت جواب"):
        if b is None:
            st.warning("جواب بده")
        else:
            st.session_state.b = b
            st.session_state.step = 3
            st.rerun()

# سؤال سوم
elif st.session_state.step == 3:

    if st.session_state.b == "3) زیادی رو مخه":
        st.write("با عرض پوزش جواب شما درست نمیباشد")
    else:
        st.write("آفرین دقیقا")

    st.write("۳. اگه نیما یه روز اذیتت نکنه چی؟")

    c = st.radio(
        "جوابت:",
        [
            "1) خوشحال میشم",
            "2) نگران میشم",
            "3) دلم براش تنگ میشه"
        ],
        index=None
    )

    if st.button("ثبت جواب"):
        if c is None:
            st.warning("جواب بده")
        else:
            st.session_state.step = 4
            st.rerun()

# پایان
elif st.session_state.step == 4:

    st.write("در حال تحلیل شخصیت سارا...")
    st.write("نتیجه تحلیل:")
    st.write("نیما همیشه باید اذیت کنه")

    st.write("یه مرحله دیگه مونده...")

    if st.button("ادامه"):
        st.session_state.step = 5
        st.rerun()

elif st.session_state.step == 5:

    st.write("راستی سارا...")
    st.write("همه اینا بهونه بود که یکم اذیتت کنم.")
    st.write("می‌خواستم فقط یه چیزی بهت بگم.")

    st.markdown("## ❤️❤️❤️❤️❤️❤️❤️❤️")

    st.write("خیلی دوست دارم")
    st.write("حتی وقتی خیلی دعوا میکنیم")
    st.write("حتی وقتی اذیتم می‌کنی.")

    st.markdown("# عاشقتم ❤️")
