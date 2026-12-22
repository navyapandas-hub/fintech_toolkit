import streamlit as st
from urllib.parse import urlparse

st.set_page_config(page_title="Fintech Fee & Security Toolkit", page_icon="💳")

st.title("💳 Fintech Fee & Security Toolkit")
st.write("Built to help local businesses compare payment fees and spot suspicious payment links.")

tab1, tab2 = st.tabs(["💰 Payment Fee Comparator", "🛡️ Payment Link Scanner"])

# --- TAB 1: FEE COMPARATOR ---
with tab1:
    st.subheader("Compare Merchant Processing Fees")
    sale_amount = st.number_input("Enter average sale amount ($):", min_value=1.0, value=25.0, step=1.0)
    monthly_sales = st.number_input("Estimated sales per month:", min_value=1, value=200, step=10)

    processors = {
        "Square (In-Person Tap/Chip)": (sale_amount * 0.026) + 0.10,
        "Stripe (Online Card)": (sale_amount * 0.029) + 0.30,
        "Venmo Business (QR/Tap)": (sale_amount * 0.019) + 0.10,
    }

    best_name = min(processors, key=processors.get)
    worst_fee = max(processors.values())
    best_fee = processors[best_name]
    monthly_savings = (worst_fee - best_fee) * monthly_sales

    st.success(f"**Best Option:** {best_name} — saves **${monthly_savings:,.2f}/month** compared to the highest-fee option.")

    for name, fee in processors.items():
        net = sale_amount - fee
        st.write(f"**{name}:** Fee = `${fee:.2f}` | Merchant Keeps = `${net:.2f}`")

# --- TAB 2: LINK SECURITY SCANNER ---
with tab2:
    st.subheader("Check a Payment Link for Phishing Risks")
    url = st.text_input("Paste a payment or login URL:", placeholder="https://example.com")

    if st.button("Scan Link"):
        if not url.strip():
            st.warning("Please paste a URL first.")
        else:
            risk_score = 0
            warnings = []
            parsed = urlparse(url.strip().lower())
            domain = parsed.netloc

            if parsed.scheme != "https":
                risk_score += 40
                warnings.append("Missing HTTPS encryption (traffic is unencrypted).")
            if domain.replace(".", "").isdigit():
                risk_score += 50
                warnings.append("Uses a raw IP address instead of a verified domain.")

            scam_keywords = ["paypa1", "venm0", "verify-account", "login-security", "chase-alert", "urgent"]
            for word in scam_keywords:
                if word in domain:
                    risk_score += 50
                    warnings.append(f"Suspicious keyword '{word}' found in domain.")

            if domain.count(".") >= 3:
                risk_score += 25
                warnings.append("Unusually high number of subdomains (common phishing trick).")

            if risk_score == 0:
                st.success("✅ Risk Score: 0/100 — HTTPS active and standard domain structure.")
            elif risk_score < 50:
                st.warning(f"⚠️ Risk Score: {risk_score}/100 — Caution advised:")
                for w in warnings:
                    st.write(f"- {w}")
            else:
                st.error(f"🚨 Risk Score: {min(risk_score, 100)}/100 — HIGH DANGER:")
                for w in warnings:
                    st.write(f"- {w}")
