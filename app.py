import streamlit as st
import qrcode
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

st.set_page_config(page_title="QR Certificate Generator", page_icon="🎓", layout="centered")

st.title("🎓 Live QR Certificate Generator")
st.write("Enter your details below to generate and download your verified digital certificate.")

# 1. Empty Input Fields in English
name = st.text_input("Student Name:", value="", placeholder="Enter your full name")
student_class = st.text_input("Class / Grade Level:", value="", placeholder="e.g., 10th Standard")
grade = st.text_input("Score / Grade:", value="", placeholder="e.g., A+ Grade")

# Function to create the Certificate Image with QR Code
def create_certificate(student_name, s_class, s_grade):
    # Create a clean white certificate canvas with a border
    width, height = 900, 600
    cert = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(cert)
    
    # Draw double decorative border (Navy Blue & Gold)
    draw.rectangle([20, 20, width-20, height-20], outline="#1E3A8A", width=8)
    draw.rectangle([35, 35, width-35, height-35], outline="#D97706", width=3)
    
    # Load default font scaled up (works on Streamlit Cloud without extra font files)
    title_font = ImageFont.load_default(size=42)
    subtitle_font = ImageFont.load_default(size=24)
    name_font = ImageFont.load_default(size=48)
    body_font = ImageFont.load_default(size=24)
    footer_font = ImageFont.load_default(size=18)
    
    # Add Certificate Text
    draw.text((width/2, 95), "CERTIFICATE OF ACHIEVEMENT", fill="#1E3A8A", font=title_font, anchor="mm")
    draw.text((width/2, 165), "This is proudly presented to", fill="#4B5563", font=subtitle_font, anchor="mm")
    
    # Student Name highlighted
    draw.text((width/2, 240), student_name.upper(), fill="#B45309", font=name_font, anchor="mm")
    draw.line([(200, 275), (700, 275)], fill="#9CA3AF", width=2)
    
    # Class & Grade Details
    draw.text((width/2, 330), f"Class: {s_class}   |   Grade Achieved: {s_grade}", fill="#1F2937", font=body_font, anchor="mm")
    draw.text((width/2, 385), "For outstanding performance and successful completion.", fill="#4B5563", font=footer_font, anchor="mm")
    
    # Generate QR Code with details
    qr_data = f"VERIFIED CERTIFICATE\nName: {student_name}\nClass: {s_class}\nGrade: {s_grade}\nStatus: Authentic"
    qr = qrcode.make(qr_data)
    qr = qr.resize((150, 150))
    
    # Paste QR Code onto bottom-right of the certificate
    cert.paste(qr, (width - 210, height - 210))
    draw.text((width - 135, height - 50), "Scan to Verify", fill="#374151", font=footer_font, anchor="mm")
    
    # Signature line on bottom-left
    draw.line([(80, height - 90), (280, height - 90)], fill="#1F2937", width=2)
    draw.text((180, height - 65), "Authorized Signature", fill="#374151", font=footer_font, anchor="mm")
    
    return cert

# 2. Generate Button & Download Option
if st.button("Generate Certificate", type="primary"):
    if not name.strip() or not student_class.strip() or not grade.strip():
        st.warning("⚠️ Please fill in all three fields (Name, Class, and Grade).")
    else:
        st.success(f"✅ Certificate successfully generated for **{name}**!")
        
        # Create certificate image
        cert_img = create_certificate(name.strip(), student_class.strip(), grade.strip())
        
        # Save image to memory buffer
        buf = BytesIO()
        cert_img.save(buf, format="PNG")
        byte_im = buf.getvalue()
        
        # Display the generated certificate on screen
        st.image(byte_im, caption="Digital Certificate Preview", use_container_width=True)
        
        # Download Button
        st.download_button(
            label="📥 Download Certificate (PNG)",
            data=byte_im,
            file_name=f"{name.strip().replace(' ', '_')}_Certificate.png",
            mime="image/png"
        )




