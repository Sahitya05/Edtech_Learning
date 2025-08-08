
import streamlit as st
import requests

st.title("User Login")

# Input fields
username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if not username or not password:
        st.warning("Please enter both username and password.")
    else:
        payload = {
            "username": username,
            "password": password
        }
        try:
            response = requests.post("http://127.0.0.1:8000/Login", json=payload)
            if response.status_code == 200:
                st.success("Login successful!")
                st.session_state.logged_in = True
                st.session_state.username = username
            else:
                st.error(f"Login failed: {response.json()['detail']}")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to FastAPI backend.")