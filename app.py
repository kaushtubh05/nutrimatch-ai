
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="NutriMatch AI",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Theme ----------
st.markdown("""
<style>
:root {
    --green:#176B4D;
    --green2:#23936B;
    --cream:#FFF8E8;
    --gold:#E7A93B;
    --ink:#17332A;
}
.stApp {
    background: linear-gradient(180deg, #F7FBF8 0%, #FFFDF7 100%);
}
[data-testid="stSidebar"] {
    background: #103D30;
}
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}
h1,h2,h3 {
    color:#176B4D !important;
}
.hero {
    background: linear-gradient(120deg,#176B4D,#23936B);
    border-radius:24px;
    padding:30px;
    color:white;
    margin-bottom:22px;
}
.hero h1,.hero h2,.hero h3,.hero p {color:white !important;}
.hero-title {font-size:42px;font-weight:800;margin:0;}
.hero-sub {font-size:18px;margin-top:8px;opacity:.96;}
.card {
    background:white;
    border:1px solid #DDE9E3;
    border-radius:18px;
    padding:18px;
    margin:8px 0 14px 0;
    box-shadow:0 4px 16px rgba(23,107,77,.07);
}
.snack-emoji {font-size:42px;}
.pill {
    display:inline-block;
    padding:5px 10px;
    border-radius:999px;
    background:#E8F5EF;
    color:#176B4D;
    font-weight:700;
    margin:2px;
}
.notice {
    background:#FFF4D8;
    border-left:5px solid #E7A93B;
    color:#4A3A12;
    padding:14px 16px;
    border-radius:10px;
}
.good {
    background:#E8F5EF;
    border-left:5px solid #23936B;
    color:#17332A;
    padding:14px 16px;
    border-radius:10px;
}
div.stButton > button {
    background:#176B4D;
    color:white;
    border:none;
    border-radius:12px;
    font-weight:700;
    min-height:46px;
}
div.stButton > button:hover {
    background:#12543D;
    color:white;
}
[data-testid="stMetric"] {
    background:white;
    border:1px solid #DDE9E3;
    padding:12px;
    border-radius:16px;
}

/* ---------- HIGH-CONTRAST FIX ---------- */
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] p,
[data-testid="stAppViewContainer"] label,
[data-testid="stAppViewContainer"] span,
[data-testid="stAppViewContainer"] div {
    color: #17332A;
}

/* Main page widget labels */
[data-testid="stAppViewContainer"] [data-testid="stWidgetLabel"] p,
[data-testid="stAppViewContainer"] [data-testid="stWidgetLabel"] span {
    color: #17332A !important;
    font-weight: 700 !important;
}

/* Radio labels */
[data-testid="stAppViewContainer"] [role="radiogroup"] label,
[data-testid="stAppViewContainer"] [role="radiogroup"] label p,
[data-testid="stAppViewContainer"] [role="radiogroup"] label span {
    color: #17332A !important;
    font-weight: 700 !important;
}

/* Slider text, tick labels and values */
[data-testid="stAppViewContainer"] [data-testid="stSlider"] p,
[data-testid="stAppViewContainer"] [data-testid="stSlider"] span,
[data-testid="stAppViewContainer"] [data-testid="stSlider"] div {
    color: #17332A !important;
}

/* Selectbox / select slider text */
[data-testid="stAppViewContainer"] [data-baseweb="select"] *,
[data-testid="stAppViewContainer"] [data-testid="stSelectSlider"] * {
    color: #17332A !important;
}

/* Input text */
[data-testid="stAppViewContainer"] input {
    color: #17332A !important;
}

/* Captions and helper text */
[data-testid="stAppViewContainer"] [data-testid="stCaptionContainer"],
[data-testid="stAppViewContainer"] [data-testid="stCaptionContainer"] p,
[data-testid="stAppViewContainer"] small {
    color: #405C52 !important;
}

/* Metrics */
[data-testid="stAppViewContainer"] [data-testid="stMetricLabel"] *,
[data-testid="stAppViewContainer"] [data-testid="stMetricValue"] * {
    color: #17332A !important;
}

/* Keep buttons readable */
[data-testid="stAppViewContainer"] div.stButton > button,
[data-testid="stAppViewContainer"] div.stButton > button * {
    color: #FFFFFF !important;
}

/* Keep hero text white */
[data-testid="stAppViewContainer"] .hero,
[data-testid="stAppViewContainer"] .hero *,
[data-testid="stAppViewContainer"] .hero-title,
[data-testid="stAppViewContainer"] .hero-sub {
    color: #FFFFFF !important;
}

/* Keep sidebar white-on-green */
[data-testid="stSidebar"],
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Stronger slider accent */
[data-testid="stAppViewContainer"] [data-testid="stSlider"] [role="slider"] {
    background-color: #176B4D !important;
}

/* Stronger headings and normal markdown */
[data-testid="stAppViewContainer"] h1,
[data-testid="stAppViewContainer"] h2,
[data-testid="stAppViewContainer"] h3 {
    color: #176B4D !important;
}


/* ---------- FINAL VISIBILITY FIX ---------- */
section[data-testid="stSidebar"] {
    background: #0E4938 !important;
}
section[data-testid="stSidebar"] > div {
    background: #0E4938 !important;
}
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] small,
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] * {
    color: #FFFFFF !important;
    opacity: 1 !important;
}
section[data-testid="stSidebar"] [role="radiogroup"] label,
section[data-testid="stSidebar"] [role="radiogroup"] label *,
section[data-testid="stSidebar"] [data-testid="stRadio"] label,
section[data-testid="stSidebar"] [data-testid="stRadio"] label * {
    color: #FFFFFF !important;
    opacity: 1 !important;
    font-weight: 650 !important;
}
section[data-testid="stSidebar"] [role="radio"] {
    border-color: #FFFFFF !important;
}
section[data-testid="stSidebar"] [aria-checked="true"] {
    accent-color: #F2C14E !important;
}
section[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,.35) !important;
}

/* Main canvas */
main, [data-testid="stMain"], [data-testid="stAppViewContainer"] {
    color: #17332A !important;
}
main p, main span, main label, main li,
[data-testid="stMain"] p, [data-testid="stMain"] span,
[data-testid="stMain"] label, [data-testid="stMain"] li {
    color: #17332A;
}
main [data-testid="stWidgetLabel"] *,
[data-testid="stMain"] [data-testid="stWidgetLabel"] * {
    color: #17332A !important;
    opacity: 1 !important;
    font-weight: 750 !important;
}
main [role="radiogroup"] label *,
[data-testid="stMain"] [role="radiogroup"] label * {
    color: #17332A !important;
    opacity: 1 !important;
}
main [data-baseweb="select"] *,
[data-testid="stMain"] [data-baseweb="select"] * {
    color: #17332A !important;
}
main [data-testid="stSlider"] *,
[data-testid="stMain"] [data-testid="stSlider"] * {
    color: #17332A !important;
}
main .stAlert p, main .stAlert span,
[data-testid="stMain"] .stAlert p,
[data-testid="stMain"] .stAlert span {
    color: #17332A !important;
}


.sidebar-subtitle {
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 750 !important;
    line-height: 1.4 !important;
    opacity: 1 !important;
}
.signin-card {
    background: #FFFFFF;
    border: 1px solid #D8E8E0;
    border-radius: 22px;
    padding: 22px;
    box-shadow: 0 5px 20px rgba(23,107,77,.08);
}
.role-card {
    background: #F1F8F4;
    border: 1px solid #CFE4D9;
    border-radius: 16px;
    padding: 16px;
    min-height: 150px;
}
</style>
""", unsafe_allow_html=True)

# ---------- Fixed fictional catalogue ----------
CATALOGUE = pd.DataFrame([
    ["NM001","Masala Crunch Mix","Spicy","Vegetarian","Balanced","Savoury Mix",55,"🌶️"],
    ["NM002","Roasted Protein Bites","Salty","Vegetarian","Protein","Roasted Snack",70,"🥜"],
    ["NM003","Cocoa Nut Squares","Sweet","Vegan","Balanced","Snack Bar",65,"🍫"],
    ["NM004","Peanut Protein Bar","Sweet","Vegetarian","Protein","Snack Bar",80,"🥜"],
    ["NM005","Tangy Chickpea Crunch","Spicy","Vegan","Fibre","Roasted Snack",60,"🫘"],
    ["NM006","Oat & Seed Bites","Sweet","Vegan","Fibre","Bites",75,"🌾"],
    ["NM007","Lightly Salted Makhana","Salty","Vegetarian","Lower Sugar","Roasted Snack",65,"🍿"],
    ["NM008","Cocoa Oat Crunch","Sweet","Vegetarian","Lower Sugar","Bites",70,"🍪"],
    ["NM009","Spicy Seed Crackers","Spicy","Vegan","Protein","Crackers",75,"🌶️"],
    ["NM010","Mixed Grain Crisps","Salty","Vegetarian","Balanced","Crisps",60,"🥨"],
    ["NM011","Fruit & Nut Bites","Sweet","Vegan","Fibre","Bites",85,"🍓"],
    ["NM012","Masala Lentil Crisps","Spicy","Vegetarian","Protein","Crisps",70,"🥣"],
], columns=["snack_id","snack_name","taste","dietary_category","health_preference","snack_format","price","emoji"])

if "prefs" not in st.session_state:
    st.session_state.prefs = {
        "taste":"Spicy","diet":"Vegetarian","health":"Protein",
        "format":"Roasted Snack","box_price":399,"price_sensitivity":3,
        "monthly_budget":1200,"online":"Medium"
    }

def hero(title, subtitle):
    st.markdown(f"""
    <div class="hero">
      <div class="hero-title">{title}</div>
      <div class="hero-sub">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)

def recommend(p):
    df = CATALOGUE.copy()
    if p["diet"] == "Vegan":
        df = df[df["dietary_category"] == "Vegan"]
    elif p["diet"] == "Vegetarian":
        df = df[df["dietary_category"].isin(["Vegetarian","Vegan"])]

    df["match_score"] = 0
    df.loc[df["taste"] == p["taste"], "match_score"] += 3
    df.loc[df["health_preference"] == p["health"], "match_score"] += 2
    df.loc[df["snack_format"] == p["format"], "match_score"] += 1

    # Human-reviewed rule: avoid weak matches and limit the box.
    df = df[df["match_score"] >= 3].sort_values(
        ["match_score","price"], ascending=[False,True]
    ).head(4)
    return df

def purchase_probability(p, box_price=None):
    """Transparent synthetic demonstration logic, not measured demand."""
    price = p["box_price"] if box_price is None else box_price
    score = 0.15
    score += (p["monthly_budget"] - 1200) / 1200 * 0.55
    # Price sensitivity matters more as price rises.
    price_gap = (price - 299) / 200
    score -= price_gap * (0.35 + 0.10 * (p["price_sensitivity"] - 1))
    score += {"Low":-0.15,"Medium":0.05,"High":0.25}[p["online"]]
    return float(1 / (1 + np.exp(-score)))


def render_box_results(p):
    recs = recommend(p)
    st.markdown("### 🎁 Your NutriMatch Box")
    a,b,c = st.columns(3)
    a.metric("Box tier", f"₹{p['box_price']}")
    b.metric("Taste", p["taste"])
    c.metric("Diet", p["diet"])

    if recs.empty:
        st.warning("No strong catalogue match was found for this combination. Try another taste, format or preference.")
        return

    cols = st.columns(2)
    for i,(_,r) in enumerate(recs.iterrows()):
        with cols[i % 2]:
            reasons=[]
            if r["taste"]==p["taste"]: reasons.append("taste")
            if r["health_preference"]==p["health"]: reasons.append("health preference")
            if r["snack_format"]==p["format"]: reasons.append("format")
            reason_text = ", ".join(reasons) if reasons else "eligible preferences"
            st.markdown(f"""
            <div class="card">
              <div class="snack-emoji">{r['emoji']}</div>
              <h3>{r['snack_name']}</h3>
              <span class="pill">{r['taste']}</span>
              <span class="pill">{r['dietary_category']}</span>
              <span class="pill">{r['health_preference']}</span>
              <p><b>Format:</b> {r['snack_format']} &nbsp; • &nbsp; <b>Catalogue price:</b> ₹{r['price']}</p>
              <p><b>Match score:</b> {int(r['match_score'])}/6</p>
              <p>Recommended because it matches your {reason_text}.</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div class="good"><b>How matching works:</b> incompatible dietary items are removed first.
    Eligible snacks receive points for taste, stated health-oriented preference and format.
    Weak matches are excluded and a maximum of four products is displayed.</div>
    """, unsafe_allow_html=True)




# ---------- Fictional synthetic customer profiles ----------
# These names and attributes are fictional and used only for prototype demonstration.
SYNTHETIC_CUSTOMERS = {
    "Riya Sharma": {
        "segment": "Student",
        "age_band": "18-24",
        "monthly_budget": 1200,
        "price_sensitivity": 3,
        "online": "Medium"
    },
    "Arjun Mehta": {
        "segment": "Young Professional",
        "age_band": "25-34",
        "monthly_budget": 2200,
        "price_sensitivity": 2,
        "online": "High"
    },
    "Mehak Kapoor": {
        "segment": "Frequent Online Shopper",
        "age_band": "25-34",
        "monthly_budget": 1800,
        "price_sensitivity": 3,
        "online": "High"
    },
    "Kabir Verma": {
        "segment": "Budget-Sensitive Student",
        "age_band": "18-24",
        "monthly_budget": 800,
        "price_sensitivity": 5,
        "online": "Medium"
    },
    "Ananya Rao": {
        "segment": "Young Professional",
        "age_band": "25-34",
        "monthly_budget": 1500,
        "price_sensitivity": 4,
        "online": "Medium"
    }
}

# ---------- Authentication / role state ----------
if "signed_in" not in st.session_state:
    st.session_state.signed_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = ""
if "user_role" not in st.session_state:
    st.session_state.user_role = "Buyer"

def sign_out():
    st.session_state.signed_in = False
    st.session_state.user_name = ""
    st.session_state.user_role = "Buyer"

# ---------- Sign-in landing page ----------
if not st.session_state.signed_in:
    hero(
        "Welcome to NutriMatch AI",
        "Personalized Healthy Snack Discovery — choose how you want to explore NutriMatch."
    )

    st.markdown("## Sign in to continue")
    st.write("This prototype has two experiences. Choose the role that matches what you want to do.")

    left, right = st.columns(2)
    with left:
        st.markdown("""
        <div class="role-card">
          <h3>🛍️ Buyer</h3>
          <p><b>For customers looking for personalized snack recommendations.</b></p>
          <p>Pages available:</p>
          <p>1. Preference Quiz<br>2. Build My Box</p>
        </div>
        """, unsafe_allow_html=True)
    with right:
        st.markdown("""
        <div class="role-card">
          <h3>📊 Seller / Business</h3>
          <p><b>For the NutriMatch business team exploring commercial decisions.</b></p>
          <p>Pages available:</p>
          <p>1. Purchase Predictor<br>2. Price Simulator</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Your details")
    name = st.text_input("Name", placeholder="Enter your name")
    role = st.radio(
        "I want to continue as",
        ["Buyer", "Seller / Business"],
        horizontal=True
    )

    if st.button("Sign in to NutriMatch →", use_container_width=True):
        if not name.strip():
            st.error("Please enter your name to continue.")
        else:
            st.session_state.user_name = name.strip()
            st.session_state.user_role = role
            st.session_state.signed_in = True
            st.rerun()

    st.stop()

# ---------- Signed-in sidebar ----------
st.sidebar.markdown("## 🥗 NutriMatch AI")
st.sidebar.markdown(
    '<div class="sidebar-subtitle">Personalized Healthy Snack Discovery</div>',
    unsafe_allow_html=True
)
st.sidebar.markdown("---")
st.sidebar.write(f"👤 **{st.session_state.user_name}**")
st.sidebar.write(f"Role: **{st.session_state.user_role}**")

if st.session_state.user_role == "Buyer":
    page = st.sidebar.radio(
        "Buyer Experience",
        ["1. Preference Quiz", "2. Build My Box"]
    )
else:
    page = st.sidebar.radio(
        "Seller / Business Tools",
        ["1. Purchase Predictor", "2. Price Simulator"]
    )

st.sidebar.markdown("---")
if st.sidebar.button("Sign out", use_container_width=True):
    sign_out()
    st.rerun()

# ---------- BUYER: Preference Quiz ----------
if page == "1. Preference Quiz" and st.session_state.user_role == "Buyer":
    hero(
        "Find your NutriMatch",
        "Tell us what you enjoy and we’ll build a snack profile around your preferences."
    )

    c1,c2 = st.columns(2)
    p = st.session_state.prefs.copy()

    with c1:
        taste = st.selectbox(
            "🌶️ Taste preference",
            ["Spicy","Salty","Sweet","Mixed"],
            index=["Spicy","Salty","Sweet","Mixed"].index(p["taste"])
        )
        diet = st.selectbox(
            "🌱 Dietary preference",
            ["Vegetarian","Vegan","No stated restriction"],
            index=["Vegetarian","Vegan","No stated restriction"].index(p["diet"])
        )
        health = st.selectbox(
            "🎯 Health-oriented preference",
            ["Protein","Fibre","Lower Sugar","Balanced"],
            index=["Protein","Fibre","Lower Sugar","Balanced"].index(p["health"])
        )
        fmt = st.selectbox(
            "🥣 Preferred snack format",
            ["Roasted Snack","Snack Bar","Bites","Crackers","Crisps","Savoury Mix"],
            index=["Roasted Snack","Snack Bar","Bites","Crackers","Crisps","Savoury Mix"].index(p["format"])
        )

    with c2:
        box_price = st.radio(
            "💳 Preferred box price",
            [299,399,499],
            index=[299,399,499].index(p["box_price"]),
            horizontal=True,
            format_func=lambda x:f"₹{x}"
        )
        sensitivity = st.slider(
            "💰 Price sensitivity",1,5,p["price_sensitivity"],
            help="1 = less price-sensitive; 5 = highly price-sensitive"
        )
        monthly = st.slider(
            "🛍️ Monthly snack budget",500,3000,p["monthly_budget"],100
        )
        online = st.select_slider(
            "📱 Online shopping frequency",
            options=["Low","Medium","High"],
            value=p["online"]
        )

    if st.button("✨ Save preferences & build my box", use_container_width=True):
        st.session_state.prefs = {
            "taste":taste,"diet":diet,"health":health,"format":fmt,
            "box_price":box_price,"price_sensitivity":sensitivity,
            "monthly_budget":monthly,"online":online
        }
        st.session_state["show_box_now"] = True
        st.success("Preferences saved — your personalized box is shown below.")

    if st.session_state.get("show_box_now", False):
        render_box_results(st.session_state.prefs)

    st.markdown("""
    <div class="notice"><b>Preference note:</b> “Protein”, “Fibre”, “Lower Sugar” and “Balanced”
    are preference categories used for product matching. NutriMatch does not provide medical or treatment advice.</div>
    """, unsafe_allow_html=True)

# ---------- BUYER: Build My Box ----------
elif page == "2. Build My Box" and st.session_state.user_role == "Buyer":
    hero(
        "Your personalized snack box",
        "Dietary compatibility comes first, then eligible snacks are ranked by preference match."
    )
    render_box_results(st.session_state.prefs)

# ---------- SELLER: Purchase Predictor ----------
elif page == "1. Purchase Predictor" and st.session_state.user_role == "Seller / Business":
    hero(
        "Individual Customer Purchase Predictor",
        "Select a fictional customer profile, test a NutriMatch box price, and view that customer's illustrative purchase probability."
    )

    st.markdown("### Select customer")
    selected_name = st.selectbox(
        "Customer name",
        list(SYNTHETIC_CUSTOMERS.keys())
    )
    customer = SYNTHETIC_CUSTOMERS[selected_name]

    st.markdown("### Customer profile")
    # Use wider text cards for name/segment so Streamlit does not truncate them with ellipses.
    p1,p2 = st.columns(2)
    with p1:
        st.markdown(f"""<div class="card"><p><b>Customer</b></p><h3 style="font-size:28px; margin:4px 0;">{selected_name}</h3></div>""", unsafe_allow_html=True)
    with p2:
        st.markdown(f"""<div class="card"><p><b>Segment</b></p><h3 style="font-size:28px; margin:4px 0;">{customer['segment']}</h3></div>""", unsafe_allow_html=True)

    p3,p4 = st.columns(2)
    p3.metric("Monthly snack budget", f"₹{customer['monthly_budget']}")
    p4.metric("Price sensitivity", f"{customer['price_sensitivity']}/5")

    q1,q2 = st.columns(2)
    with q1:
        st.markdown(f"""
        <div class="card">
          <h3>👤 Profile details</h3>
          <p><b>Age band:</b> {customer['age_band']}</p>
          <p><b>Online shopping:</b> {customer['online']}</p>
          <p><b>Monthly snack budget:</b> ₹{customer['monthly_budget']}</p>
          <p><b>Price sensitivity:</b> {customer['price_sensitivity']}/5</p>
        </div>
        """, unsafe_allow_html=True)

    with q2:
        st.markdown("### Test an offer")
        price = st.radio(
            "NutriMatch box price",
            [299,399,499],
            index=1,
            horizontal=True,
            format_func=lambda x:f"₹{x}",
            key=f"customer_price_{selected_name}"
        )
        st.write(
            "The customer profile stays fixed. Change only the box price "
            "to see how the illustrative purchase probability responds."
        )

    demo = st.session_state.prefs.copy()
    demo.update({
        "monthly_budget": customer["monthly_budget"],
        "price_sensitivity": customer["price_sensitivity"],
        "online": customer["online"],
        "box_price": price
    })
    prob = purchase_probability(demo)

    st.markdown("### Prediction for this customer")
    m1,m2 = st.columns([1,2])
    with m1:
        st.metric(
            f"{selected_name}'s illustrative probability",
            f"{prob*100:.1f}%"
        )
        st.metric(
            "Model classification",
            "Purchase" if prob >= .5 else "No Purchase"
        )
    with m2:
        st.progress(int(prob*100))
        st.markdown(
            f"**Interpretation:** For the selected fictional profile, "
            f"**{selected_name}** has an illustrative **{prob*100:.1f}%** "
            f"predicted probability of purchasing the **₹{price}** NutriMatch box."
        )
        if prob >= .5:
            st.success("This profile is above the 50% classification threshold.")
        else:
            st.info("This profile is below the 50% classification threshold.")

    st.markdown("""
    <div class="notice"><b>Prototype data note:</b> all customer names and profiles on this page
    are fictional/synthetic. The probability is generated from synthetic assumptions for demonstration
    and is not a measured probability for a real person.</div>
    """, unsafe_allow_html=True)

# ---------- SELLER: Price Simulator ----------
elif page == "2. Price Simulator" and st.session_state.user_role == "Seller / Business":
    hero(
        "Price Simulator",
        "Compare ₹299, ₹399 and ₹499 while keeping the same customer profile constant."
    )
    p = st.session_state.prefs.copy()
    prospects = st.slider("Number of simulated prospects",100,5000,1000,100)

    rows=[]
    for price in [299,399,499]:
        prob = purchase_probability(p, price)
        conversions = prospects * prob
        revenue = conversions * price
        rows.append([price,prob*100,conversions,revenue])

    sim = pd.DataFrame(
        rows,
        columns=[
            "Box Price",
            "Predicted Conversion (%)",
            "Expected Conversions",
            "Illustrative Revenue (₹)"
        ]
    )

    c1,c2,c3=st.columns(3)
    for col,(_,r) in zip([c1,c2,c3],sim.iterrows()):
        with col:
            st.markdown(f"""
            <div class="card">
              <h2>₹{int(r['Box Price'])}</h2>
              <p><b>{r['Predicted Conversion (%)']:.1f}%</b> predicted conversion</p>
              <p>{r['Expected Conversions']:.0f} expected conversions</p>
              <p><b>₹{r['Illustrative Revenue (₹)']:,.0f}</b> illustrative revenue</p>
            </div>
            """,unsafe_allow_html=True)

    chart = sim.set_index("Box Price")
    st.markdown("### Conversion comparison")
    st.line_chart(chart["Predicted Conversion (%)"])
    st.markdown("### Illustrative revenue comparison")
    st.bar_chart(chart["Illustrative Revenue (₹)"])

    best=sim.loc[sim["Illustrative Revenue (₹)"].idxmax()]
    st.success(
        f"Highest illustrative revenue in this simulation: ₹{int(best['Box Price'])} box tier."
    )
    st.caption(
        "This is a synthetic scenario comparison, not a validated real-world pricing recommendation."
    )
