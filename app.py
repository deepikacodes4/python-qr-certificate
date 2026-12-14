import streamlit as st
import qrcode
from io import BytesIO

st.set_page_config(page_title="Live QR Certificate", page_icon="🎓")

st.title("🎓 Live Interactive QR Certificate")
st.write("உங்கள் விவரங்களை கீழே உள்ளிடவும்:")

# 1. காலியான பெட்டிகள் (Empty Fields with Placeholder)
name = st.text_input("மாணவர் பெயர் (Student Name):", value="", placeholder="உங்கள் பெயரை டைப் செய்யவும்...")
student_class = st.text_input("வகுப்பு (Class):", value="", placeholder="உதாரணம்: 10th Standard")
grade = st.text_input("மதிப்பெண் / கிரேடு (Grade):", value="", placeholder="உதாரணம்: A+ Grade")

# 2. விவரங்களை டைப் செய்தவுடன் QR Code உருவாக்குதல்
if st.button("Generate Certificate QR") or (name and student_class and grade):
    if name.strip() == "" or student_class.strip() == "" or grade.strip() == "":
        st.warning("⚠️ தயவுசெய்து பெயர், வகுப்பு மற்றும் கிரேடு மூன்றையும் நிரப்பவும்!")
    else:
        st.success(f"✅ **{name}** ({student_class} - {grade}) சான்றிதழ் தயார்!")
        
        # புதிய விவரங்களுடன் QR Code உருவாக்குதல்
        cert_data = f"--- OFFICIAL CERTIFICATE ---\nName: {name}\nClass: {student_class}\nGrade: {grade}\nStatus: Verified"
        qr = qrcode.make(cert_data)
        
        # திரையில் காட்டுதல்
        buf = BytesIO()
        qr.save(buf, format="PNG")
        st.image(buf.getvalue(), caption=f"{name}-க்கான புதிய QR Code", width=250)



