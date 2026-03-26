import streamlit as st
import urllib.parse

# 1. Background aur Design
st.set_page_config(page_title="Jodhpur Gupchup Wala", page_icon="🌮", layout="centered")

def local_css():
    st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); }
    .auth-box { background: white; padding: 30px; border-radius: 15px; box-shadow: 0px 4px 15px rgba(0,0,0,0.1); }
    .gupchup-card { background: #fff3e0; padding: 15px; border-radius: 10px; border-left: 5px solid #e67e22; margin-bottom: 10px; }
    h1 { color: #d35400; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

local_css()

# 2. Database (BCA style: Session State use karenge data save karne ke liye)
if 'user_db' not in st.session_state:
    st.session_state['user_db'] = {"admin": "123"} # Default user
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

# --- PAGE: LOGIN / REGISTER ---
def auth_page():
    st.title("🌮 Jodhpur Gupchup Wala")
    tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

    with tab1:
        st.subheader("Login Karo")
        l_user = st.text_input("Username", key="l_user")
        l_pwd = st.text_input("Password", type="password", key="l_pwd")
        if st.button("Login Now"):
            if l_user in st.session_state['user_db'] and st.session_state['user_db'][l_user] == l_pwd:
                st.session_state['logged_in'] = True
                st.session_state['current_user'] = l_user
                st.success(f"Welcome {l_user}!")
                st.rerun()
            else:
                st.error("Galat Details! Pehle Register karo.")

    with tab2:
        st.subheader("Naya Account Banao")
        r_user = st.text_input("Naya Username", key="r_user")
        r_pwd = st.text_input("Naya Password", type="password", key="r_pwd")
        if st.button("Register Now"):
            if r_user and r_pwd:
                st.session_state['user_db'][r_user] = r_pwd
                st.success("Registration Successful! Ab Login karo.")
            else:
                st.warning("Details bharo bhai!")

# --- PAGE: MAIN MENU ---
def main_menu():
    st.sidebar.write(f"👤 User: *{st.session_state['current_user']}*")
    if st.sidebar.button("Logout"):
        st.session_state['logged_in'] = False
        st.rerun()

    st.title("🌯 Hamara Gupchup Menu")
    st.write("---")

    name = st.text_input("Aapka Naam:", value=st.session_state['current_user'])
    phone = st.text_input("WhatsApp Number (with 91):", placeholder="919296XXXXXX")

    menu = {
        "Classic Pani Puri": "🌮 20/-",
        "Dahi Puri Special": "🥘 40/-",
        "Chocolate Gupchup": "🍫 50/-",
        "Pizza Gupchup": "🍕 60/-"
    }

    selection = st.radio("Kaun sa Gupchup khana hai?", list(menu.keys()))
    
    st.markdown(f"<div class='gupchup-card'>Selected: <b>{selection} ({menu[selection]})</b></div>", unsafe_allow_html=True)

    if st.button("Confirm & Send Message"):
        if phone and len(phone) >= 12:
            # Message logic
            msg = f"Order Successful! 🎉\nName: {name}\nItem: {selection}\nCongratulations! Jodhpur Gupchup Wala is ready!"
            encoded_msg = urllib.parse.quote(msg)
            wa_url = f"https://wa.me/{phone}?text={encoded_msg}"
            
            st.balloons()
            st.success("✅ Order Successful! Click button below for SMS.")
            st.markdown(f'<a href="{wa_url}" target="_blank"><button style="width:100%; background-color:#25D366; color:white; border:none; padding:10px; border-radius:5px;">📲 Mobile Message (WhatsApp)</button></a>', unsafe_allow_html=True)
        else:
            st.error("Sahi WhatsApp Number dalo (Example: 919296132542)")

# --- APP CONTROL ---
if not st.session_state['logged_in']:
    auth_page()
else:
    main_menu()