# app.py
import streamlit as st

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(page_title="MarketMind AI", layout="wide")

# Load external HTML template
with open("templates/index.html", "r", encoding="utf-8") as f:
    html_template = f.read()

st.markdown(html_template, unsafe_allow_html=True)

# ==============================
# FAKE AI FUNCTION FOR DEMO
# ==============================
def generate_response(prompt):
    """Return fake AI responses for demo purposes."""
    prompt = prompt.lower()
    if "marketing" in prompt:
        return """Campaign Ideas:
1️⃣ Instagram stories showcasing product
2️⃣ Influencer collaboration on TikTok
3️⃣ Launch giveaway contest
4️⃣ Email campaign with discounts
5️⃣ LinkedIn sponsored posts targeting professionals"""
    elif "sales pitch" in prompt:
        return """Sales Pitch:
🚀 Elevator Pitch: SmartWatch X100 is the perfect companion for active lifestyles.
💡 Key Value: Heart-rate monitoring, GPS, app integration.
🎯 Differentiators: Long battery, stylish design, cross-platform.
✅ Strong CTA: Buy now and stay ahead of the game!"""
    elif "lead score" in prompt:
        return """Lead Analysis:
- Lead Score: 85/100
- Category: Hot
- Reason: Interested in wearable tech, budget ready
- Probability of Conversion: 90%"""
    else:
        return "This is a demo response."

# ==============================
# SIDEBAR NAVIGATION
# ==============================
option = st.sidebar.selectbox(
    "Select Feature",
    ["Marketing Campaign Generator", "Sales Pitch Generator", "Lead Scoring"]
)

# ==============================
# MARKETING CAMPAIGN GENERATOR
# ==============================
if option == "Marketing Campaign Generator":
    st.header("📢 AI Marketing Campaign Generator")
    product = st.text_area("Enter Product Details", "SmartWatch X100")
    audience = st.text_area("Target Audience", "Tech enthusiasts, age 18-35")
    platform = st.text_input("Platform (LinkedIn, Instagram, etc.)", "Instagram")

    if st.button("Generate Campaign"):
        prompt = f"""
        Create a complete marketing campaign strategy.
        Product: {product}
        Target Audience: {audience}
        Platform: {platform}
        Include:
        - Campaign Objectives
        - 5 Content Ideas
        - 3 Ad Copy Variations
        - Strong Call To Action
        """
        with st.spinner("Generating Campaign..."):
            result = generate_response("marketing")
            st.success("Campaign Generated Successfully!")
            st.write(result)

# ==============================
# SALES PITCH GENERATOR
# ==============================
elif option == "Sales Pitch Generator":
    st.header("🎯 AI Sales Pitch Generator")
    product = st.text_input("Product / Solution Name", "SmartWatch X100")
    customer = st.text_area("Customer Persona Description", "Tech-savvy young adults")

    if st.button("Generate Pitch"):
        prompt = f"""
        Create a professional sales pitch.
        Product: {product}
        Customer Persona: {customer}
        Include:
        - 30 Second Elevator Pitch
        - Clear Value Proposition
        - Key Differentiators
        - Strong Call To Action
        """
        with st.spinner("Generating Sales Pitch..."):
            result = generate_response("sales pitch")
            st.success("Sales Pitch Generated Successfully!")
            st.write(result)

# ==============================
# LEAD SCORING
# ==============================
elif option == "Lead Scoring":
    st.header("📊 AI Lead Scoring & Qualification")
    name = st.text_input("Lead Name", "John Doe")
    budget = st.text_area("Budget Information", "$5000")
    need = st.text_area("Business Need", "Smartwatch for fitness tracking")
    urgency = st.text_area("Urgency Level", "High")

    if st.button("Score Lead"):
        prompt = f"""
        Evaluate the following sales lead and generate:
        Lead Name: {name}
        Budget: {budget}
        Need: {need}
        Urgency: {urgency}
        Provide:
        - Lead Score (0-100)
        - Category (Hot/Warm/Lukewarm/Cold)
        - Reasoning
        - Probability of Conversion (%)
        """
        with st.spinner("Analyzing Lead..."):
            result = generate_response("lead score")
            st.success("Lead Scored Successfully!")
            st.write(result)