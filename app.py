# 

import streamlit as st
import urllib.parse

# 1. Page Config & Professional Styling
st.set_page_config(page_title="Jodhpur Gupchup Wala", page_icon="🌮", layout="centered")

def local_css():
    st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg, #FF9A8B 0%, #FF6A88 55%, #FF99AC 100%); }
    .auth-box { 
        background: white; padding: 30px; border-radius: 20px; 
        box-shadow: 0px 10px 30px rgba(0,0,0,0.2); 
    }
    .main-card {
        background: rgba(255, 255, 255, 0.9);
        padding: 25px; border-radius: 15px;
        border-left: 8px solid #d35400;
        margin-bottom: 15px;
    }
    .stButton>button {
        width: 100%; border-radius: 25px; height: 3em;
        background-color: #d35400; color: white; font-weight: bold;
        border: none; transition: 0.3s;
    }
    .stButton>button:hover { background-color: #e67e22; border: none; }
    h1, h2, h3 { color: white; text-align: center; text-shadow: 2px 2px 4px rgba(0,0,0,0.3); }
    </style>
    """, unsafe_allow_html=True)

local_css()

# 2. Session State for Database
if 'user_db' not in st.session_state:
    st.session_state['user_db'] = {}
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

# --- FUNCTION: SMS SENDER ---
def send_whatsapp(number, msg):
    encoded_msg = urllib.parse.quote(msg)
    url = f"https://wa.me/{number}?text={encoded_msg}"
    st.markdown(f'<a href="{url}" target="_blank"><button style="width:100%; background-color:#25D366; color:white; border:none; padding:12px; border-radius:25px; cursor:pointer; font-weight:bold;">📲 Click to get Message on Mobile</button></a>', unsafe_allow_html=True)

# --- PAGE: LOGIN / REGISTER ---
def auth_page():
    st.title("🌟 Jodhpur Gupchup Wala 🌟")
    tab1, tab2 = st.tabs(["🔐 Login", "📝 New Registration"])

    with tab1:
        with st.container():
            st.markdown("<div class='auth-box'>", unsafe_allow_html=True)
            l_user = st.text_input("Username", key="l_user")
            l_pwd = st.text_input("Password", type="password", key="l_pwd")
            if st.button("Login"):
                if l_user in st.session_state['user_db'] and st.session_state['user_db'][l_user]['pwd'] == l_pwd:
                    st.session_state['logged_in'] = True
                    st.session_state['current_user'] = l_user
                    st.session_state['user_phone'] = st.session_state['user_db'][l_user]['phone']
                    st.rerun()
                else:
                    st.error("Invalid Username/Password!")
            st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.subheader("Naya Account Banao")
        r_user = st.text_input("Username", key="r_user")
        r_phone = st.text_input("WhatsApp Number (with 91)", key="r_phone", placeholder="91XXXXXXXXXX")
        r_pwd = st.text_input("Set Password", type="password", key="r_pwd")
        
        if st.button("Register & Send SMS"):
            if r_user and r_phone and r_pwd:
                st.session_state['user_db'][r_user] = {'pwd': r_pwd, 'phone': r_phone}
                st.success("Registration Successful!")
                # Registration Message
                reg_msg = f"Congratulations {r_user}! 🎉\nYour Registration on Jodhpur Gupchup Wala is SUCCESSFUL! ✅\nNow Login to order tasty Gupchups!"
                send_whatsapp(r_phone, reg_msg)
            else:
                st.warning("Saari details bharo bhai!")

# --- PAGE: MAIN MENU ---
def main_menu():
    st.sidebar.markdown(f"### Welcome\n👤 *{st.session_state['current_user']}*")
    if st.sidebar.button("Logout"):
        st.session_state['logged_in'] = False
        st.rerun()

    st.title("🥘 Special Gupchup Menu")
    
    with st.container():
        st.markdown("<div class='main-card'>", unsafe_allow_html=True)
        selection = st.radio(
            "Aaj kaun sa Gupchup khana hai?",
            ["Classic Pani Puri 🌮", "Dahi Puri Blast 🥘", "Chocolate Fusion 🍫", "Pizza Gupchup 🍕"]
        )
        st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Confirm Order & Send Mobile Message"):
        user_phone = st.session_state['user_phone']
        order_msg = f"Order Confirmed! 🎊\n\nHello {st.session_state['current_user']},\nYour order for {selection} is Successful! ✅\nThank you for choosing Jodhpur Gupchup Wala! 🌮"
        
        st.balloons()
        st.success("✅ Order Successful!")
        send_whatsapp(user_phone, order_msg)

# --- APP FLOW ---
if not st.session_state['logged_in']:
    auth_page()
else:
    main_menu()


