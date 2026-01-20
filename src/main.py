import streamlit as st

# --- Page Configuration ---
st.set_page_config(
    page_title="Stock Agent Authentication",
    page_icon="🤖",
    layout="centered",
)

# --- Main UI ---
st.title("🤖 Stock Agent Authentication")

st.write(
    "Welcome! To connect your brokerage account, please follow these steps:"
)

# --- Step 1: Login Link ---
# st.subheader("Step 1: Log in to Your Broker")
# st.warning(
#     "This link is currently a placeholder. We will replace it once we add your API key."
# )
# In the future, this will be: f"https://kite.trade/connect/login?v=3&api_key={YOUR_API_KEY}"
login_url = "#" 
st.markdown(
    f'<a href="{login_url}" target="_blank" style="display: inline-block; padding: 10px 20px; color: white; background-color: #337ab7; text-decoration: none; border-radius: 5px;">Login to Zerodha (Disabled)</a>',
    unsafe_allow_html=True,
)


# --- Step 2: Paste Request Token ---
# st.subheader("Step 2: Provide the Request Token")
# st.write(
#     "After logging in, you will be redirected. Copy the `request_token` from the URL in your browser's address bar and paste it below."
# )

request_token = st.text_input(
    "Paste your request_token here:",
    placeholder="The token looks like a long string of random characters",
)

# --- Step 3: Submit and Verify ---
if st.button("Connect Account"):
    if request_token:
        st.session_state["request_token"] = request_token
        st.success("Token captured successfully! We will now proceed to get the access token.")
        st.code(request_token)
    else:
        st.error("Please paste the request_token before connecting.")

# --- For debugging: Display captured token ---
if "request_token" in st.session_state:
    st.write("---")
    st.write("Captured Token (for debugging):")
    st.info(st.session_state["request_token"])
