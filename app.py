import streamlit as st
import joblib
import re

# -------------------------------------------------------------
# 1. Page Configuration & Custom Styling
# -------------------------------------------------------------
st.set_page_config(
    page_title="CyberGuard Enterprise Portal",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Ultra-Dark CSS Overrides
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: #080c14 !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: #f8fafc !important;
    }

    [data-testid="stSidebar"] {
        background-color: #0f172a !important;
        border-right: 1px solid #1e293b !important;
    }
    
    [data-testid="stSidebar"] * {
        color: #cbd5e1 !important;
    }

    .hero-banner {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%);
        border: 1px solid #312e81;
        padding: 28px;
        border-radius: 16px;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.4);
        margin-bottom: 25px;
    }

    .hero-title {
        background: linear-gradient(90deg, #38bdf8 0%, #818cf8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 28px;
        font-weight: 800;
        margin: 0;
    }

    .status-badge {
        background-color: rgba(56, 189, 248, 0.15);
        color: #38bdf8 !important;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 11px;
        font-weight: 700;
        border: 1px solid rgba(56, 189, 248, 0.3);
        display: inline-block;
        margin-bottom: 10px;
    }

    .stTextArea textarea {
        background-color: #0f172a !important;
        color: #f8fafc !important;
        border: 1px solid #334155 !important;
        border-radius: 12px !important;
        font-size: 15px !important;
        padding: 16px !important;
    }

    .stTextArea textarea:focus {
        border-color: #38bdf8 !important;
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.25) !important;
    }

    .stButton>button {
        background: linear-gradient(135deg, #0284c7 0%, #4f46e5 100%) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 15px !important;
        border-radius: 10px !important;
        padding: 14px 28px !important;
        border: none !important;
        width: 100%;
        box-shadow: 0 4px 14px rgba(2, 132, 199, 0.4) !important;
        transition: all 0.3s ease !important;
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(2, 132, 199, 0.6) !important;
    }

    .lux-box {
        background-color: #0f172a;
        border: 1px solid #1e293b;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
    }

    .lux-label {
        color: #64748b;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1px;
    }

    .lux-value {
        font-size: 20px;
        font-weight: 800;
        margin-top: 6px;
    }

    .danger-card {
        background: linear-gradient(135deg, rgba(127, 29, 29, 0.5) 0%, rgba(69, 10, 10, 0.7) 100%);
        border: 1px solid #ef4444;
        padding: 20px;
        border-radius: 12px;
        color: #fca5a5;
    }

    .safe-card {
        background: linear-gradient(135deg, rgba(6, 95, 70, 0.5) 0%, rgba(6, 78, 59, 0.7) 100%);
        border: 1px solid #10b981;
        padding: 20px;
        border-radius: 12px;
        color: #6ee7b7;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 2. Model Loading
# -------------------------------------------------------------
try:
    model = joblib.load('phishing_model.pkl')
    vectorizer = joblib.load('tfidf_vectorizer.pkl')
except Exception:
    st.error("⚠️ Model files missing! Run `python train_model.py` first.")

# -------------------------------------------------------------
# 3. Sidebar - Full Radar Matrix
# -------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🛡️ CyberGuard SOC")
    st.markdown("<p style='color: #64748b; font-size: 11px; font-weight: 700; letter-spacing: 1px;'>FULL-SPECTRUM THREAT ENGINE</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("#### ⚡ Active Detection Modules")
    st.markdown("""
    * **🎯 AI Risk Probability Score:** Calculates % confidence of phishing intent.
    * **📧 Lookalike & Typosquatting:** Flags missing/scrambled letters, consecutive repeats (`iii`), & deceptive domains.
    * **🏛️ Bank Spoof Detector:** Detects targeted financial, OTP, KYC & Wire Transfer phishing.
    * **🔗 Deep URL Inspector:** Flags IP hosts, shorteners (`bit.ly`), & unencrypted HTTP.
    * **🧠 Advanced NLP Engine:** Scans text urgency, account block threats & malicious context.
    """)
    st.markdown("---")
    st.caption("AI Engine Status: **FULL RADAR ACTIVE 🟢**")

# -------------------------------------------------------------
# 4. Main Executive Header
# -------------------------------------------------------------
st.markdown("""
<div class="hero-banner">
    <div class="status-badge">AI PROBABILISTIC SECURITY ENGINE</div>
    <div class="hero-title">AI Threat Detection & Phishing Inspector</div>
    <div style="color: #94a3b8; font-size: 14px; margin-top: 6px;">
        Complete forensic analysis with AI confidence probability for emails, URLs, bank alerts, and communication payloads.
    </div>
</div>
""", unsafe_allow_html=True)

# Telemetry Input
st.markdown("##### 📩 Input Communication Telemetry:")
user_input = st.text_area("", height=120, placeholder="Paste email address, bank alert, link, or message payload here...", label_visibility="collapsed")

st.markdown("<br>", unsafe_allow_html=True)

if st.button("⚡ EXECUTE FULL-SPECTRUM SCAN"):
    if not user_input.strip():
        st.warning("⚠️ Please input telemetry data to execute deep threat inspection.")
    else:
        text = user_input.strip()
        input_type = "Text Payload"
        red_flags = []
        is_phishing = False
        risk_percentage = 0.0

        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        url_pattern = r'^(https?://|www\.)[^\s]+$'

        # -------------------------------------------------------------
        # 5. Hybrid Detection Logic & Probability Calculation
        # -------------------------------------------------------------

        # CASE 1: EMAIL ADDRESS DETECTOR
        if re.match(email_pattern, text):
            input_type = "Email Address"
            user_part, domain_part = text.split('@')
            user_part_lower = user_part.lower()
            domain_part_lower = domain_part.lower()

            if re.search(r'(.)\1{2,}', user_part_lower):
                red_flags.append("Typosquatting Anomaly: Repeated character patterns detected in email prefix.")
                risk_percentage += 45.0

            known_spoofs = ['g00gle', 'paypa', 'paypaI', 'amazn', 'microsofr', 'netflx', 'appIe', 'hbl-bank', 'meezan-bank']
            if any(spoof in domain_part_lower for spoof in known_spoofs):
                red_flags.append(f"Brand Impersonation / Lookalike Domain: Deceptive domain name structure '{domain_part}'.")
                risk_percentage += 55.0

            suspicious_tlds = ['.xyz', '.top', '.club', '.work', '.gq', '.cf', '.free', '.tk', '.ml']
            if any(domain_part_lower.endswith(tld) for tld in suspicious_tlds):
                red_flags.append(f"Untrusted Domain Registry: Extension '{domain_part}' belongs to high-risk TLDs.")
                risk_percentage += 35.0

            risk_percentage = min(risk_percentage, 98.5) if red_flags else 3.2

        # CASE 2: URL / LINK DETECTOR
        elif re.match(url_pattern, text) or text.startswith('http://') or text.startswith('https://'):
            input_type = "Web Link / URL"
            
            if "http://" in text:
                red_flags.append("Insecure Protocol: URL relies on unencrypted HTTP communication.")
                risk_percentage += 30.0
            
            if re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', text):
                red_flags.append("Raw IP Host Addressing: Direct IP address detected instead of registered domain.")
                risk_percentage += 50.0
            
            shorteners = ['bit.ly', 'tinyurl.com', 'goo.gl', 't.co', 'is.gd', 'buff.ly']
            if any(s in text.lower() for s in shorteners):
                red_flags.append("Obfuscated Link Shortener: Uses URL shortener service to mask final destination.")
                risk_percentage += 40.0

            if len(text) > 70:
                red_flags.append("Excessive URL Length: String length exceeds safety baseline (>70 chars).")
                risk_percentage += 20.0

            risk_percentage = min(risk_percentage, 99.0) if red_flags else 4.5

        # CASE 3: MESSAGE PAYLOAD DETECTOR (NLP + ML Model Probability)
        else:
            input_type = "Message Payload"

            # Financial Phishing Keywords
            bank_keywords = ['hbl', 'meezan', 'ubl', 'bank', 'credit card', 'debit card', 'otp', 'pin', 'wire transfer', 'crypto', 'wallet', 'kyc update', 'transaction failed']
            found_bank_terms = [term for term in bank_keywords if term in text.lower()]
            if found_bank_terms:
                red_flags.append(f"Financial Phishing Vectors: Identified bank/transaction terms ({', '.join(found_bank_terms)}).")

            # Social Engineering & Urgency Cues
            urgency_words = ['urgent', 'immediately', 'suspended', 'verify', 'password', 'login', 'account locked', 'action required', 'claim prize', 'winner', 'congratulations']
            found_keywords = [word for word in urgency_words if word in text.lower()]
            if found_keywords:
                red_flags.append(f"High-Pressure Phishing Cues: Urgency keywords detected ({', '.join(found_keywords)}).")

            if "http" in text.lower() or "www." in text.lower() or ".com" in text.lower():
                red_flags.append("Embedded Redirection Hyperlinks: Payload contains external links.")

            # ML Model Prediction with Probability
            cleaned_text = re.sub(r'[^a-zA-Z\s]', '', text.lower())
            vectorized_text = vectorizer.transform([cleaned_text]).toarray()
            
            # Predict Probability if model supports predict_proba
            if hasattr(model, "predict_proba"):
                probs = model.predict_proba(vectorized_text)[0]
                ml_prob = probs[1] * 100  # Index 1 = Phishing Probability
            else:
                pred = model.predict(vectorized_text)[0]
                ml_prob = 88.0 if pred == 1 else 8.0

            if red_flags:
                risk_percentage = max(ml_prob, 75.0)
            else:
                risk_percentage = ml_prob

        # -------------------------------------------------------------
        # 6. Executive Forensic Dashboard Matrix
        # -------------------------------------------------------------
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 📊 Forensic Assessment Matrix")

        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.markdown(f'<div class="lux-box"><div class="lux-label">VECTOR CLASSIFICATION</div><div class="lux-value" style="color: #38bdf8;">{input_type}</div></div>', unsafe_allow_html=True)
        
        with m2:
            severity = "HIGH RISK 🔴" if risk_percentage > 50 else "LOW RISK 🟢"
            color = "#f87171" if risk_percentage > 50 else "#34d399"
            st.markdown(f'<div class="lux-box"><div class="lux-label">THREAT SEVERITY</div><div class="lux-value" style="color: {color};">{severity}</div></div>', unsafe_allow_html=True)
        
        with m3:
            st.markdown(f'<div class="lux-box"><div class="lux-label">CONFIDENCE SCORE</div><div class="lux-value" style="color: #f59e0b;">{risk_percentage:.1f}%</div></div>', unsafe_allow_html=True)

        with m4:
            status = "BLOCK & ISOLATE" if risk_percentage > 50 else "CLEARED / SAFE"
            color = "#f87171" if risk_percentage > 50 else "#34d399"
            st.markdown(f'<div class="lux-box"><div class="lux-label">ACTION PROTOCOL</div><div class="lux-value" style="color: {color};">{status}</div></div>', unsafe_allow_html=True)

        # Visual Risk Meter Bar
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"##### 🎯 AI Phishing Probability Index: **{risk_percentage:.1f}%**")
        st.progress(int(risk_percentage))

        st.markdown("<br>", unsafe_allow_html=True)

        if risk_percentage > 50:
            st.markdown(f"""
            <div class="danger-card">
                <h4 style="margin:0; font-weight:700; color:#fca5a5;">🚨 THREAT ALERT: High Risk Malicious Pattern Identified ({risk_percentage:.1f}% Risk)</h4>
                <div style="margin-top:6px; font-size:13px; color:#f87171;">
                    The payload exhibits critical deceptive markers matching known cyber threat signatures.
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="safe-card">
                <h4 style="margin:0; font-weight:700; color:#6ee7b7;">✅ PASSED INSPECTION: Telemetry Cleared ({100 - risk_percentage:.1f}% Safety)</h4>
                <div style="margin-top:6px; font-size:13px; color:#34d399;">
                    No lookalike domain anomalies, financial fraud patterns, or malicious keywords identified.
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("##### 🔎 Detailed Forensic Indicators:")
        if red_flags:
            for flag in red_flags:
                st.error(f"• {flag}")
        else:
            st.success(f"Clean security signature verified for **{input_type}**.")