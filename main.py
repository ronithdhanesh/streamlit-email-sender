import streamlit as st
import time

# --- Import your actual functions from other files ---
# This is where your core logic for retrieving and sending emails is.
from app import retrieve_items
from send_email import send_email

# --- Streamlit UI ---

# Configure the page layout
st.set_page_config(
    page_title="Impressive Email Automation",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Main title and description for the app
st.title("📧 Impressive Email Automation")
st.markdown("Enter a request below and let the app generate an email for you. Then, just hit 'Send'!")

# State management for the generated email details
# This helps the app remember the email content after the button is clicked.
if 'email_details' not in st.session_state:
    st.session_state.email_details = None

# Input area for the user's prompt
prompt = st.text_input(
    "Your Request",
    placeholder="e.g., send a mail to ronithdhanesh@gmail.com asking whats the price of the latest model"
)

# Button to trigger the email generation
if st.button("✨ Generate Email", type="primary"):
    if prompt:
        with st.spinner("Generating email content..."):
            # Call your imported function from app.py to get the email details
            receiver, subject, body = retrieve_items(prompt)
            
            # Store the generated details in the session state
            st.session_state.email_details = {
                "receiver": receiver,
                "subject": subject,
                "body": body
            }
        st.success("Email content generated successfully!")
    else:
        st.warning("Please enter a request to generate an email.")

# Display the generated email if it exists in the session state
if st.session_state.email_details:
    st.subheader("Generated Email")
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.info("Recipient:")
        st.code(st.session_state.email_details["receiver"])
    with col2:
        st.info("Subject:")
        st.code(st.session_state.email_details["subject"])

    st.info("Body:")
    st.text_area(
        label="Email Body",
        value=st.session_state.email_details["body"],
        height=200,
        disabled=True
    )

    # Email sending section
    st.markdown("---")
    st.subheader("Ready to Send?")
    sender_email = st.text_input("Your Sender Email", "testronith@gmail.com")
    
    if st.button("🚀 Send Email", key="send_button"):
        if sender_email:
            with st.spinner(f"Sending email from {sender_email}..."):
                # Call your imported function from send_email.py to send the email
                # This assumes send_email handles its own errors or returns successfully.
                send_email(
                    st.session_state.email_details["subject"],
                    st.session_state.email_details["body"],
                    st.session_state.email_details["receiver"]
                )
            
            # If the code reaches here without an exception, assume success
            st.success(f"Email successfully sent to {st.session_state.email_details['receiver']}!")
            # Clear the email details to reset the UI
            st.session_state.email_details = None
        else:
            st.warning("Please enter a sender email address.")

