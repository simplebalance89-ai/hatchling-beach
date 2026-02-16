"""
Hatchling Beach — Premium DIY Coastal Centerpiece Kits
Business Dashboard & Storefront
"""

import streamlit as st
import pandas as pd
from datetime import datetime

# --- Page Config ---
st.set_page_config(
    page_title="Hatchling Beach",
    page_icon="🐢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Lato:wght@300;400;600;700&display=swap');
    .main-header {
        font-family: 'Playfair Display', serif;
        font-size: 2.5rem;
        font-weight: 700;
        color: #008B8B;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        margin-top: -10px;
        margin-bottom: 20px;
        font-style: italic;
    }
    .product-card {
        background: white;
        border-radius: 12px;
        padding: 24px;
        border: 1px solid #e0d5c1;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }
    .metric-teal {
        background: #008B8B;
        color: white;
        border-radius: 8px;
        padding: 16px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown('<div class="main-header">🐢 Hatchling Beach</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Premium DIY Coastal Centerpiece Kits — Where Every Turtle Has a Story</div>', unsafe_allow_html=True)

# --- Tabs ---
tabs = st.tabs(["Dashboard", "Products", "Orders", "Inventory", "Marketing", "Financials", "Vendors"])

# =====================================================
# TAB 1: Dashboard
# =====================================================
with tabs[0]:
    st.header("Business Dashboard")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Status", "Pre-Launch")
    with col2:
        st.metric("Target Launch", "Spring 2026")
    with col3:
        st.metric("Startup Capital", "$10,000")
    with col4:
        st.metric("Break-Even", "78 Standard Kits")

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Year 1 Targets")
        st.markdown("""
        - **Units:** 500-800 sold
        - **Revenue:** $65,000 - $115,000
        - **Gross Margins:** 63-66%
        - **Avg Order Value:** $129 (Standard Kit)
        """)

    with col2:
        st.subheader("What's Done")
        checklist = {
            "Professional logo & business cards": True,
            "Marketing flyer printed": True,
            "Domain registered (HatchlingBeach.com)": True,
            "Social handles claimed (@hatchlingbeach)": True,
            "Conservation partnership (Loggerhead Marine Life Center)": True,
            "Business plan V2 complete": True,
            "BOM & vendor sourcing": True,
            "Pitch deck V4 complete": True,
            "Video pitch reel built": True,
            "Storefront HTML built": True,
            "Shopify / live store": False,
            "First inventory order": False,
            "First sale": False,
        }
        for item, done in checklist.items():
            st.checkbox(item, value=done, disabled=True, key=f"done_{item}")

    st.divider()

    st.subheader("Key Contacts")
    st.markdown("""
    | Person | Role | Contact |
    |--------|------|---------|
    | **Dave Wallis** | Founder | 954.275.9494 |
    | **Peter** | CEO / Strategy | — |
    | **Loggerhead Marine Life Center** | Conservation Partner | Juno Beach, FL |
    """)

# =====================================================
# TAB 2: Products
# =====================================================
with tabs[1]:
    st.header("Classic Collection — Product Line")

    products = [
        {
            "name": "Mini Kit",
            "sku": "HB-MINI-001",
            "dish": '6" bubble bowl',
            "turtles": "3 premium",
            "sand": "4 oz",
            "accents": "1 starfish, 1 sand dollar",
            "cogs": 24.35,
            "price": 69.00,
            "margin": 65,
        },
        {
            "name": "Standard Kit",
            "sku": "HB-STD-001",
            "dish": '8" scalloped bowl',
            "turtles": "6 premium (mixed poses)",
            "sand": "8 oz",
            "accents": "1 starfish, 1 sand dollar, shell mix",
            "cogs": 48.00,
            "price": 129.00,
            "margin": 63,
        },
        {
            "name": "Deluxe Kit",
            "sku": "HB-DLX-001",
            "dish": '10" premium bowl',
            "turtles": "8 premium (mixed poses)",
            "sand": "16 oz",
            "accents": "2 starfish, 1 sand dollar, premium shells, driftwood",
            "cogs": 67.70,
            "price": 199.00,
            "margin": 66,
        },
    ]

    cols = st.columns(3)
    for i, product in enumerate(products):
        with cols[i]:
            st.subheader(f"{product['name']}")
            st.markdown(f"**SKU:** {product['sku']}")
            st.markdown(f"**Price:** ${product['price']:.2f}")
            st.markdown(f"**COGS:** ${product['cogs']:.2f}")
            st.markdown(f"**Margin:** {product['margin']}%")
            st.divider()
            st.markdown(f"**Dish:** {product['dish']}")
            st.markdown(f"**Turtles:** {product['turtles']}")
            st.markdown(f"**Sand:** {product['sand']}")
            st.markdown(f"**Accents:** {product['accents']}")

    st.divider()
    st.subheader("Standard Kit BOM Breakdown")
    bom_data = {
        "Component": [
            '8" scalloped glass bubble bowl',
            "Premium hatching turtle figurines",
            "Fine craft sand (8 oz bag)",
            "Natural mini starfish",
            "Natural sand dollar",
            "Mixed shell accents",
            "Gift box + tissue",
            "Instruction card",
            "Branded sticker",
        ],
        "Qty": [1, 6, 1, 1, 1, 1, 1, 1, 1],
        "Unit Cost": ["$9.20", "$5.50", "$1.00", "$0.25", "$0.25", "$0.80", "$2.00", "$0.25", "$0.25"],
        "Vendor": [
            "VaseMarket",
            "CA Seashell / Amazon",
            "ACTIVA Products",
            "Bulk suppliers",
            "Bulk suppliers",
            "Bulk suppliers",
            "uline / Amazon",
            "Vistaprint",
            "Vistaprint",
        ],
    }
    st.dataframe(pd.DataFrame(bom_data), use_container_width=True, hide_index=True)

# =====================================================
# TAB 3: Orders
# =====================================================
with tabs[2]:
    st.header("Order Tracker")
    st.markdown("*No orders yet — pre-launch. This will track all sales once the store is live.*")

    st.subheader("Sales Channels")
    channels = {
        "Shopify Store": "Not set up",
        "Etsy": "Not set up",
        "Amazon Handmade": "Not set up",
        "Instagram Shop": "Not set up",
        "Local Markets / Pop-ups": "Planned for Spring 2026",
        "Direct (Dave's network)": "Active — word of mouth",
    }
    for channel, status in channels.items():
        st.markdown(f"**{channel}** — {status}")

# =====================================================
# TAB 4: Inventory
# =====================================================
with tabs[3]:
    st.header("Inventory Management")
    st.markdown("*Pre-launch — tracking vendor samples and initial orders.*")

    st.subheader("Component Inventory")
    inv_data = {
        "Component": [
            "Bubble bowls (6\"/8\"/10\")",
            "Turtle figurines (premium)",
            "Craft sand",
            "Starfish",
            "Sand dollars",
            "Shell mix",
            "Gift boxes",
            "Instruction cards",
            "Branded stickers",
        ],
        "On Hand": [0, 0, 0, 0, 0, 0, 0, 0, 0],
        "On Order": [0, 0, 0, 0, 0, 0, 0, 0, 0],
        "Reorder Point": [50, 300, 100, 100, 100, 50, 50, 200, 200],
        "Status": ["Need to order", "Need to order", "Need to order", "Need to order",
                    "Need to order", "Need to order", "Need to order", "Need to order", "Need to order"],
    }
    st.dataframe(pd.DataFrame(inv_data), use_container_width=True, hide_index=True)

# =====================================================
# TAB 5: Marketing
# =====================================================
with tabs[4]:
    st.header("Marketing & Content")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Assets Created")
        assets = [
            "Logo (professional)",
            "Business cards (printed)",
            "Marketing flyer (printed)",
            "Pitch deck V4 (PDF + PPTX)",
            "Video pitch reel V3 (MP4)",
            "Storefront HTML (complete)",
            "AI-generated product images (10+)",
            "Dave's voice transcripts",
            "Image generation prompts",
            "CapCut assembly guide",
            "Sora video prompts",
        ]
        for asset in assets:
            st.markdown(f"- {asset}")

    with col2:
        st.subheader("Content Calendar")
        st.markdown("""
        **Pre-Launch (Now)**
        - Build anticipation on @hatchlingbeach
        - Share Dave's story / behind the scenes
        - Conservation angle content

        **Launch Week**
        - Product reveal posts
        - Unboxing video
        - "Build your own" tutorial reel
        - Launch email to Dave's client list

        **Ongoing**
        - Customer showcase (UGC)
        - Seasonal themes (summer, holiday gifting)
        - Conservation updates
        - Behind-the-scenes sourcing
        """)

    st.divider()
    st.subheader("Brand Identity")
    st.markdown("""
    | Element | Details |
    |---------|---------|
    | **Domain** | HatchlingBeach.com |
    | **Instagram** | @hatchlingbeach |
    | **Colors** | Teal (#008B8B), Gold (#C5A55A), Sand (#FAF0E6) |
    | **Fonts** | Playfair Display (headers), Lato (body) |
    | **Tagline** | "Where Every Turtle Has a Story" |
    | **Conservation** | Loggerhead Marine Life Center partnership |
    """)

# =====================================================
# TAB 6: Financials
# =====================================================
with tabs[5]:
    st.header("Financial Projections")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Year 1 Scenario — Conservative")
        st.markdown("""
        - **Units:** 500
        - **Revenue:** $65,000
        - **COGS:** ~$24,000
        - **Gross Profit:** ~$41,000
        - **Gross Margin:** 63%
        """)

    with col2:
        st.subheader("Year 1 Scenario — Optimistic")
        st.markdown("""
        - **Units:** 800
        - **Revenue:** $115,000
        - **COGS:** ~$39,000
        - **Gross Profit:** ~$76,000
        - **Gross Margin:** 66%
        """)

    st.divider()

    st.subheader("Unit Economics")
    unit_data = {
        "Kit": ["Mini ($69)", "Standard ($129)", "Deluxe ($199)"],
        "COGS": ["$24.35", "$48.00", "$67.70"],
        "Gross Profit": ["$44.65", "$81.00", "$131.30"],
        "Margin": ["65%", "63%", "66%"],
    }
    st.dataframe(pd.DataFrame(unit_data), use_container_width=True, hide_index=True)

    st.divider()

    st.subheader("Startup Capital Allocation ($10,000)")
    capital_data = {
        "Category": ["Initial Inventory (50 Standard kits)", "Packaging & Branding", "Shopify + Tools",
                      "Marketing & Ads", "Shipping Supplies", "Reserve"],
        "Amount": ["$4,500", "$1,500", "$500", "$2,000", "$500", "$1,000"],
    }
    st.dataframe(pd.DataFrame(capital_data), use_container_width=True, hide_index=True)

# =====================================================
# TAB 7: Vendors
# =====================================================
with tabs[6]:
    st.header("Vendor Directory")

    vendors = [
        {"name": "VaseMarket", "products": "Glass bowls (bubble, scalloped)", "moq": "Low", "notes": "Primary bowl supplier"},
        {"name": "CA Seashell", "products": "Premium turtle figurines", "moq": "Medium", "notes": "Hand-painted options"},
        {"name": "Amazon", "products": "Turtle figurines, shells, supplies", "moq": "Low", "notes": "Backup / small orders"},
        {"name": "ACTIVA Products", "products": "Craft sand", "moq": "Low", "notes": "Quality fine sand"},
        {"name": "Bulk shell suppliers", "products": "Starfish, sand dollars, shell mix", "moq": "Medium", "notes": "Multiple sources"},
        {"name": "Vistaprint", "products": "Business cards, instruction cards, stickers", "moq": "Low", "notes": "Print on demand"},
        {"name": "Uline", "products": "Gift boxes, shipping supplies", "moq": "Medium", "notes": "Bulk packaging"},
    ]

    vendor_df = pd.DataFrame(vendors)
    vendor_df.columns = ["Vendor", "Products", "MOQ", "Notes"]
    st.dataframe(vendor_df, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("Sourcing Notes")
    st.markdown("""
    - **Turtle figurines** are the key differentiator. Quality and pose variety matter.
    - **Bowls** need to be premium — no cheap glass. Scalloped edge is the signature.
    - **Sand** must be fine craft sand, not play sand. Color consistency matters.
    - **Conservation angle** is real — Loggerhead Marine Life Center partnership on all materials.
    """)

# --- Sidebar ---
with st.sidebar:
    st.markdown("### 🐢 Hatchling Beach")
    st.markdown("**Dave Wallis** — Founder")
    st.markdown("West Palm Beach, FL")
    st.markdown("954.275.9494")
    st.divider()
    st.markdown(f"**Today:** {datetime.now().strftime('%B %d, %Y')}")
    st.markdown("**Status:** Pre-Launch")
    st.markdown("**Target:** Spring 2026")
    st.divider()
    st.markdown("**Quick Links:**")
    st.markdown("- [HatchlingBeach.com](https://hatchlingbeach.com)")
    st.markdown("- [@hatchlingbeach](https://instagram.com/hatchlingbeach)")
    st.divider()
    st.markdown("*Conservation-aligned coastal decor*")
    st.markdown("*Loggerhead Marine Life Center*")
