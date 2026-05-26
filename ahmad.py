import streamlit as st

# إعدادات عنوان المتصفح والأيقونة
st.set_page_config(page_title="إلى حلوووششش عيوني 🎀", page_icon="🎀", layout="centered")

# تصميم الألوان والخلفيات بطابع الحب (CSS)
st.markdown("""
    <style>
    /* تغيير خلفية الموقع كاملة */
    .stApp {
        background-color: #FFF0F5;
    }
    /* تنسيق العناوين والنصوص */
    h1, h2, h3 {
        color: #D11A5B !important;
        text-align: center;
        font-family: 'Arial', sans-serif;
    }
    /* تنسيق الأزرار لجعلها وردية وجذابة */
    div.stButton > button:first-child {
        background-color: #FF69B4;
        color: white;
        font-size: 22px;
        font-weight: bold;
        border-radius: 30px;
        border: none;
        padding: 12px 35px;
        display: block;
        margin: 0 auto;
        transition: 0.3s ease-in-out;
        box-shadow: 0px 4px 15px rgba(255, 105, 180, 0.3);
    }
    /* حركة خفيفة عند تمرير الماوس فوق الزر */
    div.stButton > button:first-child:hover {
        background-color: #FF1493;
        color: white;
        transform: scale(1.05);
    }
    /* صندوق الرسالة الطويلة */
    .letter-box {
        background-color: #FFF5F7;
        border: 2px solid #FFC0CB;
        padding: 25px;
        border-radius: 20px;
        color: #4A4A4A;
        font-size: 19px;
        font-weight: bold;
        line-height: 1.8;
        text-align: right;
        direction: rtl;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.05);
    }
    </style>
""", unsafe_allow_html=True)

# إدارة الصفحات والتنقل (Session State)
if 'page' not in st.session_state:
    st.session_state.page = 1

# --- الصفحة الأولى ---
if st.session_state.page == 1:
    st.markdown("<h3 style='margin-top: 50px;'>🌸✨🌸</h3>", unsafe_allow_html=True)
    st.markdown("<h1>كيفك حلووششش 🎀</h1>", unsafe_allow_html=True)
    st.write("<br>", unsafe_allow_html=True)
    if st.button("( بخير يعيوني )"):
        st.session_state.page = 2
        st.rerun()

# --- الصفحة الثانية ---
elif st.session_state.page == 2:
    st.markdown("<h3 style='margin-top: 50px;'>💖🤔💖</h3>", unsafe_allow_html=True)
    st.markdown("<h1>تعرفي لي العيد حلو ؟</h1>", unsafe_allow_html=True)
    st.write("<br>", unsafe_allow_html=True)
    if st.button("( ليييييي )"):
        st.session_state.page = 3
        st.rerun()

# --- الصفحة الثالثة ---
elif st.session_state.page == 3:
    st.markdown("<h3 style='margin-top: 50px;'>✨🎈✨</h3>", unsafe_allow_html=True)
    st.markdown("<h3>لانك موجوده بحياتي ينور عيوني بحبك وكتبتلك رساله اكبسي على القلب عشان تشوفيها</h3>", unsafe_allow_html=True)
    st.write("<br>", unsafe_allow_html=True)
    if st.button("❤"):
        st.session_state.page = 4
        st.rerun()

# --- الصفحة الرابعة (الرسالة الكاملة) ---
elif st.session_state.page == 4:
    st.markdown("<h2 style='margin-top: 20px;'>👑❤️ حلووشش عيوني ❤️👑</h2>", unsafe_allow_html=True)
    
    long_letter = (
        "حبيت اعايدكِ قبل الكل وحبيت ابدا في كلامي الكِ  "
        "ومشاعري تجاهك كل عام وانتِ بخير كل عام وحنا سبب كل الاعياد  "
        "كل عام وانتِ بعيده وفرحة ايامي انتِ الي تسعد قلبي انتِ فرحه الي ممل منها "
        "نت العمر اليي اتمنى لي قلبي انتِ الحب الاول ول الاخير في قلبي انت عيدي و خيري وحبي وروحي وعمري وكل اشي "
        "عيدي قبل العيد انت العمر قبل الروح انتِ قلب قبل الحياه كل عام وقلبي يتبارك كل عام وانتِ بخير"
        "❣️❣️🍃❤️‍🔥 "
    )
    
    # عرض الرسالة داخل الصندوق المنسق للويب
    st.markdown(f"<div class='letter-box'>{long_letter}</div>", unsafe_allow_html=True)
    
    st.write("<br>", unsafe_allow_html=True)
    if st.button("أعيدي من البداية ✨"):
        st.session_state.page = 1
        st.rerun()
        