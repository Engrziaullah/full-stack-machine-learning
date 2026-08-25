
import pandas as pd
import re
import sqlite3
import seaborn as sns
import os
import streamlit as st
from PIL import Image, ImageOps
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt


# Sidebar Menu
with st.sidebar:
    st.markdown("""
        <style>
            /* Sidebar Menu Container */
            .sidebar-menu {
                background-color: #1e1e2f; /* Dark Purple */
                padding: 15px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(255, 255, 255, 0.1);
            }

            /* Sidebar Title */
            .sidebar-title {
                text-align: center;
                font-size: 22px;
                font-weight: bold;
                color: white;
                padding-bottom: 10px;
            }
        </style>

        <div class="sidebar-menu">
            <h2 class='sidebar-title'>Menu</h2>
    """, unsafe_allow_html=True)

    menu = st.radio(
        "",
        ["🏠 Home", "ℹ️ About", "⭐ Reviews", "📞 Contact"]
    )


    st.markdown("</div>", unsafe_allow_html=True)  # Close menu div
    
    # Footer Section
    st.markdown("""
        <style>
            .footer {
                background-color: #f0f0f0; /* Light Gray */
                color: #333; /* Dark Text */
                text-align: center;
                padding: 10px;
                font-size: 16px;
                border-radius: 8px;
                box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
                margin-top: 20px;
            }
        </style>

        <div class="footer">
            Made with ❤️ by Zia Ullah
        </div>
    """, unsafe_allow_html=True)


# Detect Light/Dark Mode
theme = st.get_option("theme.base")  
is_dark = theme == "dark"  

# Define Adaptive Colors
primary_color = "#15f4ee" if is_dark else "#007acc"  # Neon Cyan (Dark) | Blue (Light)
secondary_color = "#00f7ff" if is_dark else "#00509e"  # Brighter Cyan (Dark) | Deep Blue (Light)
text_color = "white" if is_dark else "black"  
bg_color = "#001f3f" if is_dark else "#f9f9f9" 

def Home():
    
    # === Load your trained model ===
    model = tf.keras.models.load_model("model.h5")  # Change if saved differently
    
    # === Streamlit UI ===
    st.title("🖼️ Handwritten Digit Recognition")
    st.write("Upload an image of a handwritten digit (28x28, grayscale).")
    
    # === Upload Button ===
    uploaded_file = st.file_uploader("Click the button to upload an image", type=["png", "jpg", "jpeg"])
    
    if uploaded_file is not None:
        # === Load and show image ===
        image = Image.open(uploaded_file).convert('L')   # Convert to grayscale
        st.image(image, caption="Uploaded Image", use_column_width=False)
    
        # === Preprocess image ===
        image = ImageOps.invert(image)
        image = image.resize((28, 28))
        img_array = np.array(image) / 255.0
        img_array = img_array.reshape(1, 28, 28)
    
        # === Predict ===
        prediction = model.predict(img_array)
        predicted_digit = prediction.argmax(axis=1)[0]
    
        # === Show prediction ===
        st.success(f"✅ Predicted Digit: **{predicted_digit}**")



# 📝 User-Defined Function for About Section
def About():
    st.header("📝 About This Application")

    # App Description
    st.write(
        """
        Welcome to **Handwritten Digit Recognition**, an AI-powered application designed to recognize handwritten digits (0–9) with high accuracy.  
        This project uses **Deep Learning** to mimic how the human brain interprets handwritten numbers — instantly and intelligently.
        """
    )

    # Features Section
    st.subheader("🚀 Key Features")
    features = [
        "✅ **Real-Time Digit Prediction** using a trained neural network",
        "✅ **High Accuracy** powered by Convolutional Neural Networks (CNN)",
        "✅ **Easy Drawing Interface** for handwritten input",
        "✅ **Instant Results** with visual feedback",
        "✅ **Clean and Simple UI** built with Streamlit"
    ]
    for feature in features:
        st.write(feature)

    # How It Works
    st.subheader("🛠 How It Works?")
    st.write(
        """
        1️⃣ **Draw a Digit**: Use the drawing pad to write any number between 0 to 9.  
        2️⃣ **Click 'Predict'**: The model analyzes your input using deep learning techniques.  
        3️⃣ **Get Instant Result**: The app shows the predicted digit along with a confidence score.
        """
    )

    # Tech Stack
    st.subheader("💡 Technologies Used")
    st.write(
        """
        - 🐍 **Python** – The backbone of the application  
        - 🧠 **TensorFlow / Keras** – For building and training the deep learning model  
        - 🖼 **CNN (Convolutional Neural Network)** – For accurate image recognition  
        - 🖥 **Streamlit** – For creating an interactive and beautiful web UI  
        - 🖌 **Canvas Component** – For digit drawing input  
        """
    )

    # About the Developer
    st.subheader("👨‍💻 About the Developer")
    st.write(
        """
        **Zia Ullah** is a passionate Software Engineer with a strong focus on **Machine Learning**, **Deep Learning**, and **AI-powered applications**.  
        This project was built to showcase how neural networks can interpret visual data with human-like intelligence.  
        📌 **Connect with Zia on [LinkedIn](https://www.linkedin.com/in/engr-ziaullah-7672ab260)**.
        """
    )

    # Closing Note
    st.info("🧠 Want to explore more? Try drawing different styles of digits and see how smart the model really is!")




#this is also a user define Function for reviews
def Reviews():
    st.header("📝 User Reviews")

    # Connect to Database
    conn = sqlite3.connect("reviews.db", check_same_thread=False)
    cursor = conn.cursor()

    # Create Reviews Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            review TEXT
        )
    """)
    conn.commit()

    # Function to Validate Email
    def is_valid_email(email):
        pattern = r'^[\w\.-]+@gmail\.com$'
        return re.match(pattern, email) is not None

    # Review Submission Form
    with st.form("review_form"):
        name = st.text_input("Enter your Name")
        email = st.text_input("Enter your Email")
        review = st.text_area("Write your Review")
        submitted = st.form_submit_button("Submit Review")

        if submitted:
            if not name or not email or not review:
                st.error("❌ Please fill out all fields.")
            elif not is_valid_email(email):
                st.error("❌ Please enter a valid email address ending with @gmail.com.")
            else:
                cursor.execute("INSERT INTO reviews (name, email, review) VALUES (?, ?, ?)", (name, email, review))
                conn.commit()
                st.success("✅ Your review has been submitted successfully!")

    # Buttons for Reviews & Admin Panel
    col1, col2 = st.columns(2)

    with col1:
        if st.button("📢 Show All Reviews"):
            st.session_state.show_reviews = True

    # Show All Reviews
    if "show_reviews" in st.session_state and st.session_state.show_reviews:
        st.subheader("📋 All User Reviews")
        cursor.execute("SELECT name, review FROM reviews")
        reviews = cursor.fetchall()

        if not reviews:
            st.info("ℹ️ No reviews found.")
        else:
            for review in reviews:
                st.write(f"**🧑 {review[0]}:** {review[1]}")

        # Show Admin Panel button only after displaying reviews
        if st.button("🔐 Admin Panel"):
            st.session_state.show_admin_login = True

    # Admin Login Page (Appears Only After Clicking "Admin Panel")
    if "show_admin_login" in st.session_state and st.session_state.show_admin_login:
        st.subheader("🔑 Admin Login")
        admin_email = st.text_input("📧 Admin Email")
        admin_password = st.text_input("🔒 Admin Password", type="password")
        admin_login = st.button("Login as Admin")

        if admin_login:
            if admin_email == "admin@gmail.com" and admin_password == "admin@##123":
                st.session_state.admin_logged_in = True
                st.success("✅ Admin Logged In Successfully!")

        # Admin Panel (Appears Only If Logged In)
        if "admin_logged_in" in st.session_state and st.session_state.admin_logged_in:
            st.subheader("🛠 Manage Reviews")

            # Fetch and Display All Reviews for Admin
            cursor.execute("SELECT * FROM reviews")
            reviews = cursor.fetchall()

            if not reviews:
                st.info("ℹ️ No reviews found.")
            else:
                review_ids_to_delete = []
                for review in reviews:
                    st.write(f"**🆔 ID:** {review[0]}")
                    st.write(f"**🧑 Name:** {review[1]}")
                    st.write(f"**📧 Email:** {review[2]}")
                    st.write(f"**💬 Review:** {review[3]}")

                    # Use a form for delete buttons to handle state properly
                    with st.form(f"delete_form_{review[0]}"):
                        delete_button = st.form_submit_button(f"🗑 Delete Review {review[0]}")

                        if delete_button:
                            review_ids_to_delete.append(review[0])

                # Process Deletion
                if review_ids_to_delete:
                    for review_id in review_ids_to_delete:
                        cursor.execute("DELETE FROM reviews WHERE id = ?", (review_id,))
                    conn.commit()
                    st.success("✅ Selected review(s) deleted! Refreshing...")
                    st.experimental_rerun()




#This a user define function for Contact from
def Contact ():
    st.subheader("Contact")
    st.header(":mailbox: Get In Touch With Us!")
    contact_form = """
    <form action="https://formsubmit.co/ziaullahbj9@gmail.com" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="name" placeholder="Your name" required>
        <input type="email" name="email" placeholder="Your email" required>
        <textarea name="message" placeholder="Your message here"></textarea>
        <button type="submit">Send</button>
    </form>
    """
    st.markdown(contact_form, unsafe_allow_html=True)

    def local_css(file_name):
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    local_css("contact_form.css")


#TThe main function.
if menu == "🏠 Home":
    Home()
    
elif menu == "ℹ️ About":
    About()
    
elif menu == "⭐ Reviews":
    Reviews()

elif menu == "📞 Contact":
    Contact()



