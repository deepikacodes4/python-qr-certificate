from io import BytesIO
from PIL import Image, ImageDraw
import qrcode
import streamlit as st

st.set_page_config(page_title="Live Certificate Generator", page_icon="🎓")

st.title("🎓 Live Student Certificate & QR Generator")
st.write("Enter your details below to generate your verified certificate:")

# Panel members avanga phone-la type panna pora boxes
name = st.text_input("Enter Name:", placeholder="e.g. Dr. R. Karthikeyan")
grade = st.selectbox("Select Grade:", ["A+", "A", "B+", "B", "O (Outstanding)"])

if st.button("Generate My Certificate"):
  if name:
    # 1. Pudhu QR Code create pandrom
    qr_data = (
        f"VERIFIED CERTIFICATE\nName: {name}\nGrade: {grade}\nIssued via Python"
        " Demo"
    )
    qr = qrcode.make(qr_data)

    # 2. Certificate Design
    cert = Image.new("RGB", (800, 550), color="#FFFFFF")
    draw = ImageDraw.Draw(cert)
    draw.rectangle([20, 20, 780, 530], outline="#1E3A8A", width=10)
    draw.rectangle([35, 35, 765, 515], outline="#D97706", width=4)

    draw.text((160, 60), "CERTIFICATE OF EXCELLENCE", fill="#1E3A8A", font_size=36)
    draw.text((80, 170), f"Name  : {name}", fill="#047857", font_size=32)
    draw.text((80, 240), f"Grade : {grade}", fill="#0F172A", font_size=30)
    draw.text(
        (80, 310), "Status: Live Verified ✅", fill="#2563EB", font_size=26
    )

    qr = qr.resize((180, 180))
    cert.paste(qr, (550, 300))

    # 3. Avanga phone screen-la certificate-ah kaamikku
    st.image(
        cert,
        caption="Your Live Generated Certificate",
        use_container_width=True,
    )

    # Download button kooda irukkum
    buf = BytesIO()
    cert.save(buf, format="PNG")
    st.download_button(
        "Download Certificate",
        data=buf.getvalue(),
        file_name=f"{name}_Certificate.png",
        mime="image/png",
    )
  else:
    st.warning("Please enter a name first!")

