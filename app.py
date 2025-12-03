import streamlit as st
import sys
import os

# Add the project root to sys.path to allow absolute imports
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from telecom_hackathon.ui.streamlit_app import render_login, render_admin_dashboard, render_customer_dashboard

# Page Config
st.set_page_config(
    page_title="Telecom Assistant",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Modern Minimal Aesthetic
st.markdown("""
<style>
:root {
    --primary-color: #6366F1;
    --secondary-color: #EC4899;
    --accent-color: #14B8A6;
    --background-light: #F8F7FF;
    --background-card: #FFFFFF;
    --text-primary: #1F2937;
    --text-secondary: #6B7280;
    --border-color: #E5E7EB;
    --success-color: #10B981;
    --error-color: #EF4444;
    --warning-color: #F59E0B;
}
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #F8F7FF 0%, #F3F0FF 50%, #FDF2F8 100%);
    background-attachment: fixed;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #FFFFFF 0%, #F8F7FF 100%);
    border-right: 1px solid #E5E7EB;
}
[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.5);
}
h1 {
    color: #1F2937 !important;
    font-weight: 600 !important;
    font-size: 2.5rem !important;
    margin-bottom: 0.5rem !important;
    letter-spacing: -0.02em;
}
h2 {
    color: #374151 !important;
    font-weight: 600 !important;
    font-size: 1.875rem !important;
    margin-top: 1.5rem !important;
    margin-bottom: 1rem !important;
    letter-spacing: -0.01em;
}
h3 {
    color: #4B5563 !important;
    font-weight: 600 !important;
    font-size: 1.25rem !important;
    margin-top: 1.25rem !important;
    margin-bottom: 0.75rem !important;
}
p, [data-testid="stText"], [data-testid="stMarkdownContainer"] {
    color: #6B7280 !important;
    font-size: 0.95rem !important;
    line-height: 1.6 !important;
}
button {
    border-radius: 8px !important;
    font-weight: 500 !important;
    transition: all 0.3s ease !important;
    border: none !important;
    text-transform: capitalize;
}
[data-testid="baseButton-primary"] {
    background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%) !important;
    color: white !important;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.25) !important;
}
[data-testid="baseButton-primary"]:hover {
    box-shadow: 0 6px 25px rgba(99, 102, 241, 0.35) !important;
    transform: translateY(-2px);
}
[data-testid="baseButton-secondary"] {
    background: rgba(99, 102, 241, 0.1) !important;
    color: #6366F1 !important;
    border: 1px solid rgba(99, 102, 241, 0.2) !important;
}
[data-testid="baseButton-secondary"]:hover {
    background: rgba(99, 102, 241, 0.15) !important;
    border-color: rgba(99, 102, 241, 0.3) !important;
}
input, textarea, select {
    background-color: #F9FAFB !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
    color: #1F2937 !important;
    padding: 0.75rem 1rem !important;
    transition: all 0.3s ease !important;
}
input:focus, textarea:focus, select:focus {
    border-color: #6366F1 !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
    outline: none !important;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.7) !important;
    border-radius: 12px !important;
    border: 1px solid rgba(230, 230, 250, 0.5) !important;
    backdrop-filter: blur(10px) !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04) !important;
    transition: all 0.3s ease !important;
    padding: 1.5rem !important;
}
[data-testid="stVerticalBlockBorderWrapper"]:hover {
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.06) !important;
}
[data-testid="stExpander"] {
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
    background-color: rgba(255, 255, 255, 0.5) !important;
}
[data-testid="stForm"] {
    border: 1px solid #E5E7EB !important;
    border-radius: 12px !important;
    padding: 2rem !important;
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.8) 0%, rgba(248, 247, 255, 0.5) 100%) !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.03) !important;
}
[data-testid="stAlert"] {
    border-radius: 8px !important;
    border: none !important;
    padding: 1rem 1.25rem !important;
}
hr {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, #E5E7EB, transparent);
    margin: 1.5rem 0;
}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2 {
    font-size: 1.5rem !important;
    margin-bottom: 1rem !important;
}
[data-testid="chatMessage"] {
    border-radius: 12px !important;
}
[data-testid="stFileUploader"] {
    border: 2px dashed #E5E7EB !important;
    border-radius: 8px !important;
    padding: 1.5rem !important;
    background-color: rgba(249, 250, 251, 0.5) !important;
}
[data-testid="column"] {
    padding: 0 0.5rem;
}
[data-testid="stTabs"] {
    margin-top: 1.5rem;
}
.stProgress > div > div > div {
    background: linear-gradient(90deg, #6366F1, #8B5CF6) !important;
}
[data-testid="metric-container"] {
    background: rgba(255, 255, 255, 0.6) !important;
    border-radius: 12px !important;
    padding: 1.5rem !important;
    border: 1px solid #E5E7EB !important;
}
.stSpinner {
    color: #6366F1 !important;
}
</style>
""", unsafe_allow_html=True)

# Page Config
st.set_page_config(
    page_title="Telecom Assistant",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Modern Minimal Aesthetic
st.markdown("""
<style>
:root {
    --primary-color: #6366F1;
    --secondary-color: #EC4899;
    --accent-color: #14B8A6;
    --background-light: #F8F7FF;
    --background-card: #FFFFFF;
    --text-primary: #1F2937;
    --text-secondary: #6B7280;
    --border-color: #E5E7EB;
    --success-color: #10B981;
    --error-color: #EF4444;
    --warning-color: #F59E0B;
}
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #F8F7FF 0%, #F3F0FF 50%, #FDF2F8 100%);
    background-attachment: fixed;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #FFFFFF 0%, #F8F7FF 100%);
    border-right: 1px solid #E5E7EB;
}
[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.5);
}
h1 {
    color: #1F2937 !important;
    font-weight: 600 !important;
    font-size: 2.5rem !important;
    margin-bottom: 0.5rem !important;
    letter-spacing: -0.02em;
}
h2 {
    color: #374151 !important;
    font-weight: 600 !important;
    font-size: 1.875rem !important;
    margin-top: 1.5rem !important;
    margin-bottom: 1rem !important;
    letter-spacing: -0.01em;
}
h3 {
    color: #4B5563 !important;
    font-weight: 600 !important;
    font-size: 1.25rem !important;
    margin-top: 1.25rem !important;
    margin-bottom: 0.75rem !important;
}
p, [data-testid="stText"], [data-testid="stMarkdownContainer"] {
    color: #6B7280 !important;
    font-size: 0.95rem !important;
    line-height: 1.6 !important;
}
button {
    border-radius: 8px !important;
    font-weight: 500 !important;
    transition: all 0.3s ease !important;
    border: none !important;
    text-transform: capitalize;
}
[data-testid="baseButton-primary"] {
    background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%) !important;
    color: white !important;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.25) !important;
}
[data-testid="baseButton-primary"]:hover {
    box-shadow: 0 6px 25px rgba(99, 102, 241, 0.35) !important;
    transform: translateY(-2px);
}
[data-testid="baseButton-secondary"] {
    background: rgba(99, 102, 241, 0.1) !important;
    color: #6366F1 !important;
    border: 1px solid rgba(99, 102, 241, 0.2) !important;
}
[data-testid="baseButton-secondary"]:hover {
    background: rgba(99, 102, 241, 0.15) !important;
    border-color: rgba(99, 102, 241, 0.3) !important;
}
input, textarea, select {
    background-color: #F9FAFB !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
    color: #1F2937 !important;
    padding: 0.75rem 1rem !important;
    transition: all 0.3s ease !important;
}
input:focus, textarea:focus, select:focus {
    border-color: #6366F1 !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
    outline: none !important;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.7) !important;
    border-radius: 12px !important;
    border: 1px solid rgba(230, 230, 250, 0.5) !important;
    backdrop-filter: blur(10px) !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04) !important;
    transition: all 0.3s ease !important;
    padding: 1.5rem !important;
}
[data-testid="stVerticalBlockBorderWrapper"]:hover {
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.06) !important;
}
[data-testid="stExpander"] {
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
    background-color: rgba(255, 255, 255, 0.5) !important;
}
[data-testid="stForm"] {
    border: 1px solid #E5E7EB !important;
    border-radius: 12px !important;
    padding: 2rem !important;
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.8) 0%, rgba(248, 247, 255, 0.5) 100%) !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.03) !important;
}
[data-testid="stAlert"] {
    border-radius: 8px !important;
    border: none !important;
    padding: 1rem 1.25rem !important;
}
hr {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, #E5E7EB, transparent);
    margin: 1.5rem 0;
}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2 {
    font-size: 1.5rem !important;
    margin-bottom: 1rem !important;
}
[data-testid="chatMessage"] {
    border-radius: 12px !important;
}
[data-testid="stFileUploader"] {
    border: 2px dashed #E5E7EB !important;
    border-radius: 8px !important;
    padding: 1.5rem !important;
    background-color: rgba(249, 250, 251, 0.5) !important;
}
[data-testid="column"] {
    padding: 0 0.5rem;
}
[data-testid="stTabs"] {
    margin-top: 1.5rem;
}
.stProgress > div > div > div {
    background: linear-gradient(90deg, #6366F1, #8B5CF6) !important;
}
[data-testid="metric-container"] {
    background: rgba(255, 255, 255, 0.6) !important;
    border-radius: 12px !important;
    padding: 1.5rem !important;
    border: 1px solid #E5E7EB !important;
}
.stSpinner {
    color: #6366F1 !important;
}
</style>
""", unsafe_allow_html=True)

# Page Config
st.set_page_config(
    page_title="Telecom Assistant",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Modern Minimal Aesthetic
st.markdown("""
<style>
:root {
    --primary-color: #6366F1;
    --secondary-color: #EC4899;
    --accent-color: #14B8A6;
    --background-light: #F8F7FF;
    --background-card: #FFFFFF;
    --text-primary: #1F2937;
    --text-secondary: #6B7280;
    --border-color: #E5E7EB;
    --success-color: #10B981;
    --error-color: #EF4444;
    --warning-color: #F59E0B;
}
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #F8F7FF 0%, #F3F0FF 50%, #FDF2F8 100%);
    background-attachment: fixed;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #FFFFFF 0%, #F8F7FF 100%);
    border-right: 1px solid #E5E7EB;
}
[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.5);
}
h1 {
    color: #1F2937 !important;
    font-weight: 600 !important;
    font-size: 2.5rem !important;
    margin-bottom: 0.5rem !important;
    letter-spacing: -0.02em;
}
h2 {
    color: #374151 !important;
    font-weight: 600 !important;
    font-size: 1.875rem !important;
    margin-top: 1.5rem !important;
    margin-bottom: 1rem !important;
    letter-spacing: -0.01em;
}
h3 {
    color: #4B5563 !important;
    font-weight: 600 !important;
    font-size: 1.25rem !important;
    margin-top: 1.25rem !important;
    margin-bottom: 0.75rem !important;
}
p, [data-testid="stText"], [data-testid="stMarkdownContainer"] {
    color: #6B7280 !important;
    font-size: 0.95rem !important;
    line-height: 1.6 !important;
}
button {
    border-radius: 8px !important;
    font-weight: 500 !important;
    transition: all 0.3s ease !important;
    border: none !important;
    text-transform: capitalize;
}
[data-testid="baseButton-primary"] {
    background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%) !important;
    color: white !important;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.25) !important;
}
[data-testid="baseButton-primary"]:hover {
    box-shadow: 0 6px 25px rgba(99, 102, 241, 0.35) !important;
    transform: translateY(-2px);
}
[data-testid="baseButton-secondary"] {
    background: rgba(99, 102, 241, 0.1) !important;
    color: #6366F1 !important;
    border: 1px solid rgba(99, 102, 241, 0.2) !important;
}
[data-testid="baseButton-secondary"]:hover {
    background: rgba(99, 102, 241, 0.15) !important;
    border-color: rgba(99, 102, 241, 0.3) !important;
}
input, textarea, select {
    background-color: #F9FAFB !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
    color: #1F2937 !important;
    padding: 0.75rem 1rem !important;
    transition: all 0.3s ease !important;
}
input:focus, textarea:focus, select:focus {
    border-color: #6366F1 !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
    outline: none !important;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.7) !important;
    border-radius: 12px !important;
    border: 1px solid rgba(230, 230, 250, 0.5) !important;
    backdrop-filter: blur(10px) !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04) !important;
    transition: all 0.3s ease !important;
    padding: 1.5rem !important;
}
[data-testid="stVerticalBlockBorderWrapper"]:hover {
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.06) !important;
}
[data-testid="stExpander"] {
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
    background-color: rgba(255, 255, 255, 0.5) !important;
}
[data-testid="stForm"] {
    border: 1px solid #E5E7EB !important;
    border-radius: 12px !important;
    padding: 2rem !important;
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.8) 0%, rgba(248, 247, 255, 0.5) 100%) !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.03) !important;
}
[data-testid="stAlert"] {
    border-radius: 8px !important;
    border: none !important;
    padding: 1rem 1.25rem !important;
}
hr {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, #E5E7EB, transparent);
    margin: 1.5rem 0;
}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2 {
    font-size: 1.5rem !important;
    margin-bottom: 1rem !important;
}
[data-testid="chatMessage"] {
    border-radius: 12px !important;
}
[data-testid="stFileUploader"] {
    border: 2px dashed #E5E7EB !important;
    border-radius: 8px !important;
    padding: 1.5rem !important;
    background-color: rgba(249, 250, 251, 0.5) !important;
}
[data-testid="column"] {
    padding: 0 0.5rem;
}
[data-testid="stTabs"] {
    margin-top: 1.5rem;
}
.stProgress > div > div > div {
    background: linear-gradient(90deg, #6366F1, #8B5CF6) !important;
}
[data-testid="metric-container"] {
    background: rgba(255, 255, 255, 0.6) !important;
    border-radius: 12px !important;
    padding: 1.5rem !important;
    border: 1px solid #E5E7EB !important;
}
.stSpinner {
    color: #6366F1 !important;
}
</style>
""", unsafe_allow_html=True)

def main():
    # Initialize Session State
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
    
    if "role" not in st.session_state:
        st.session_state["role"] = None

    # Navigation Logic
    if not st.session_state["logged_in"]:
        render_login()
    else:
        if st.session_state["role"] == "admin":
            render_admin_dashboard()
        elif st.session_state["role"] == "customer":
            render_customer_dashboard()

if __name__ == "__main__":
    main()
