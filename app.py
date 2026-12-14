import streamlit as st
import qrcode
from io import BytesIO

st.set_page_config(page_title="Live QR Certificate Demo", page_icon="🎓")

st.title("🎓 Live Interactive QR Certificate")
st.write("கீழே உள்ள விவரங்களை மாற்றி (Edit செய்து) உங்கள் நேரடி QR Code-ஐ உருவாக்கவும்:")

# 1. யார் வேண்டுமானாலும் எடிட் செய்யும் பகுதி
name = st.text_input("மாணவர் பெயர் (Edit Name):", "Arun Kumar")
student_class = st.text_input("வகுப்பு (Class):", "10th Standard")
event = st.text_input("நிகழ்வு (Event):", "Science Exhibition 2026")

# 2. Live Preview & QR Generation
if name:
    st.success(f"✅ சான்றிதழ் தயார்: **{name}** ({student_class})")
    
    # புதிய விவரங்களுடன் QR Code உருவாக்குதல்
    cert_data = f"Verified Certificate\nName: {name}\nClass: {student_class}\nEvent: {event}"
    qr = qrcode.make(cert_data)
    
    # படத்தை Streamlit-ல் காட்டுதல்
    buf = BytesIO()
    qr.save(buf, format="PNG")
    st.image(buf.getvalue(), caption=f"{name}-க்கான புதிய QR Code", width=250)


