import streamlit as st
import pickle
import numpy as np
import time
import re

model = pickle.load(open("model.pkl", "rb"))

st.set_page_config(page_title="Phishing Detector", page_icon="🔐", layout="wide")

st.markdown("""
<style>
body { background-color: #0e1117; }
.card {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 0 15px rgba(0,255,200,0.2);
}
.glow { text-shadow: 0 0 10px #00ffcc; }
</style>
""", unsafe_allow_html=True) 

st.sidebar.title("🛡️ Phishing Detector")

st.sidebar.markdown("""
### Tips:
- Check URL carefully  
- Avoid unknown links  
- Look for HTTPS  
""")

def extract_features(url):
    features = {}

    # Basic
    features["url_length"] = len(url)
    features["nb_dots"] = url.count('.')
    features["nb_hyphens"] = url.count('-')

    # 🔥 NEW FEATURES
    features["has_https"] = 1 if "https" in url else 0
    features["has_ip"] = 1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0
    features["nb_digits"] = sum(c.isdigit() for c in url)
    features["has_at"] = 1 if "@" in url else 0

    suspicious_words = ["login", "verify", "secure", "account", "update", "bank"]
    features["suspicious_words"] = 1 if any(word in url.lower() for word in suspicious_words) else 0

    return features

def explain(features):
    reasons = []
    if features["url_length"] > 50:
        reasons.append("URL is unusually long")
    if features["nb_dots"] > 3:
        reasons.append("Too many dots in URL")
    if features["nb_hyphens"] > 2:
        reasons.append("Suspicious use of hyphens")
    return reasons



def circular_progress(prob):
    percent = int(prob * 100)
    color = "#00ffcc" if percent < 40 else "#ffa500" if percent < 70 else "#ff4d4d"

    st.markdown(f"""
    <div style="display:flex; justify-content:center;">
        <div style="
            width:150px;
            height:150px;
            border-radius:50%;
            border:10px solid {color};
            display:flex;
            align-items:center;
            justify-content:center;
            font-size:28px;
            font-weight:bold;
            color:{color};
            box-shadow:0 0 20px {color};
        ">
            {percent}%
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<h1 class='glow'>🔐 AI Phishing Detection System</h1>", unsafe_allow_html=True)
st.markdown("Detect phishing websites using Machine Learning")
st.markdown("---")

url = st.text_input("🌐 Enter URL")

st.markdown("---")

st.markdown("### 📊 System Status")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("<div class='card'>🔒 Security Level: Active</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='card'>🤖 Model: Logistic Regression</div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='card'>⚡ Status: Ready to Scan</div>", unsafe_allow_html=True)


if st.button("🔍 Analyze URL"):

    if url:

        # ⚡ SCANNING ANIMATION
        with st.spinner("Scanning URL..."):
            time.sleep(1.5)

        # 📊 LOADING BAR
        progress = st.progress(0)
        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)

        # 🔍 FEATURE EXTRACTION
        features_dict = extract_features(url)
        features = np.array([[
    features_dict["url_length"],
    features_dict["nb_dots"],
    features_dict["nb_hyphens"],
    features_dict["has_https"],
    features_dict["has_ip"],
    features_dict["nb_digits"],
    features_dict["has_at"],
    features_dict["suspicious_words"]
]])

        # 🤖 MODEL
        prediction = model.predict(features)[0]
        prob = model.predict_proba(features)[0][1]

        # 📊 LAYOUT
        col1, col2 = st.columns(2)

        # LEFT PANEL
        with col1:
            st.markdown("<div class='card'>", unsafe_allow_html=True)

            if prediction == 1:
                st.error("⚠️ Phishing Detected")
            else:
                st.success("✅ Safe Website")

            st.markdown("### Risk Level")
            circular_progress(prob)

            st.markdown("</div>", unsafe_allow_html=True)

        # RIGHT PANEL
        with col2:
            st.markdown("<div class='card'>", unsafe_allow_html=True)

            st.write("### Features")
            st.write(features_dict)

            st.markdown("</div>", unsafe_allow_html=True)

        # 🧾 SECURITY REPORT
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        st.markdown("### 🧾 Security Report")

        if prediction == 1:
            st.error("🚨 Threat Level: HIGH")
        else:
            st.success("🟢 Threat Level: LOW")

        st.markdown("#### Indicators")

        reasons = explain(features_dict)

        if reasons:
            for r in reasons:
                st.markdown(f"• ⚠️ {r}")
        else:
            st.markdown("• ✅ No suspicious patterns detected")

        st.markdown("</div>", unsafe_allow_html=True)

    else:
        st.warning("Enter a URL")
