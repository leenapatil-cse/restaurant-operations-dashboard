from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ------------------------------------------------------------
# Restaurant Operations Analytics | Data Engineering & Visualisation
# ------------------------------------------------------------
st.set_page_config(
    page_title="Restaurant Operations Analytics",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_DIR = Path(__file__).parent / "data"
REQUIRED_FILES = {
    "orders": "orders.csv",
    "order_items": "order_items.csv",
    "tickets": "kitchen_tickets.csv",
    "modifications": "modifications.csv",
    "table_logs": "table_logs.csv",
    "menu": "menu.csv",
    "outlets": "outlets.csv",
    "staff": "staff.csv",
}

# Visual theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: #0b1220; color: #edf3fb; }
    [data-testid="stSidebar"] { background: #101b2d; border-right: 1px solid #26364d; }
    [data-testid="stHeader"] { background: rgba(11,18,32,0.85); }
    h1, h2, h3 { font-family: 'Manrope', sans-serif !important; letter-spacing: -0.03em; }
    h1 { color: #f4f7fb; font-weight: 800 !important; }
    h2, h3 { color: #e8f0fa; }
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #142238, #111d30);
        border: 1px solid #293b54; padding: 17px 18px; border-radius: 14px;
    }
    [data-testid="stMetricLabel"] { color: #9fb1c8 !important; }
    [data-testid="stMetricValue"] { color: #f4f8fd !important; font-family: 'Manrope', sans-serif; }
    div[data-testid="stDataFrame"] { border: 1px solid #293b54; border-radius: 12px; }
    .eyebrow { color: #48d6bd; text-transform: uppercase; letter-spacing: .14em;
               font-size: .72rem; font-weight: 700; margin-bottom: .25rem; }
    .subtle { color: #9fb1c8; }
    .insight {
        background: #142238; border: 1px solid #293b54; border-left: 4px solid #36cbb2;
        border-radius: 10px; padding: 13px 16px; margin: 8px 0;
    }
    .warning {
        background: #2a2418; border: 1px solid #66502a; border-left: 4px solid #e9b85c;
        border-radius: 10px; padding: 13px 16px; margin: 8px 0;
    }
    section[data-testid="stMain"] .block-container { padding-top: 2rem; padding-bottom: 3rem; }
    .stTabs [data-baseweb="tab-list"] { gap: 8px; }
    .stTabs [data-baseweb="tab"] { background: #142238; border-radius: 8px 8px 0 0; }


/* HIGH CONTRAST TEXT FIX */

[data-testid="stSidebar"],
[data-testid="stSidebar"] * {
    color: #E7EEF8 !important;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
[data-testid="stSidebar"] small {
    color: #AEBED2 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #17263B !important;
    border-color: #40536D !important;
    color: #F4F7FB !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #176E68 !important;
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label,
[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: #E7EEF8 !important;
}

[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3 {
    color: #EDF3FB !important;
}

[data-testid="stMain"] [data-testid="stMarkdownContainer"] p {
    color: #C3D1E2 !important;
}



/* DATE FILTER - DARK THEME HIGH CONTRAST */

[data-testid="stSidebar"] [data-testid="stDateInput"] input {
    background-color: #17263B !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
    font-weight: 700 !important;
    border: none !important;
}

[data-testid="stSidebar"] [data-testid="stDateInput"] div[data-baseweb="input"],
[data-testid="stSidebar"] [data-testid="stDateInput"] div[data-baseweb="input"] > div {
    background-color: #17263B !important;
    border: 1px solid #526780 !important;
}

[data-testid="stSidebar"] [data-testid="stDateInput"] button,
[data-testid="stSidebar"] [data-testid="stDateInput"] button svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
    stroke: #FFFFFF !important;
}


/* FORCE DARK BACKGROUND ON SIDEBAR SELECTBOX CONTROLS */
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"],
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div > div,
[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="combobox"] {
    background: #17263B !important;
    background-color: #17263B !important;
    color: #FFFFFF !important;
    border-color: #526780 !important;
}

/* Keep all text inside the date dropdown readable */
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] *,
[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="combobox"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Dropdown arrow */
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

/* Dropdown menu options */
[data-baseweb="popover"] [role="listbox"],
[data-baseweb="popover"] [role="option"] {
    background: #17263B !important;
    background-color: #17263B !important;
    color: #FFFFFF !important;
}
[data-baseweb="popover"] [role="option"]:hover {
    background: #263D5B !important;
    background-color: #263D5B !important;
    color: #FFFFFF !important;
}

/* Preserve the outlet multi-select styling */
[data-testid="stSidebar"] [data-baseweb="tag"] {
    background: #176E68 !important;
    color: #FFFFFF !important;
}


</style>
""", unsafe_allow_html=True)


@st.cache_data(show_spinner="Loading restaurant datasets...")
def load_data(data_dir_string: str):
    folder = Path(data_dir_string)
    missing = [filename for filename in REQUIRED_FILES.values() if not (folder / filename).exists()]
    if missing:
        raise FileNotFoundError("Missing files in the data folder: " + ", ".join(missing))

    frames = {key: pd.read_csv(folder / filename) for key, filename in REQUIRED_FILES.items()}

    # Parse timestamps explicitly so date/time analysis is reliable.
    datetime_columns = {
        "orders": ["order_time"],
        "tickets": ["received_time", "start_time", "ready_time"],
        "modifications": ["modification_time"],
        "table_logs": ["seating_time", "release_time"],
    }
    for key, cols in datetime_columns.items():
        for col in cols:
            frames[key][col] = pd.to_datetime(frames[key][col], errors="coerce")

    return frames


def money(value):
    return f"₹{value:,.0f}"


def minutes(value):
    return f"{value:,.1f} min"


def make_chart(fig, height=360):
    fig.update_layout(
title=dict(font=dict(color="#EDF3FB", size=17)),
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#dbe7f5"),
        margin=dict(l=10, r=10, t=45, b=10),
        height=height,
        legend_title_text="",
        hoverlabel=dict(bgcolor="#17263b", font_color="#ffffff"),
    )
    fig.update_xaxes(showgrid=False, linecolor="#34465e")
    fig.update_yaxes(gridcolor="#26364b", zerolinecolor="#34465e")
    return fig


def section_heading(kicker, heading, description=None):
    st.markdown(f'<div class="eyebrow">{kicker}</div>', unsafe_allow_html=True)
    st.markdown(f"## {heading}")
    if description:
        st.markdown(f'<div class="subtle">{description}</div>', unsafe_allow_html=True)


def metric_row(items):
    cols = st.columns(len(items))
    for col, (label, value, help_text) in zip(cols, items):
        col.metric(label, value, help=help_text)


def build_analysis(frames):
    orders = frames["orders"].copy()
    order_items = frames["order_items"].copy()
    tickets = frames["tickets"].copy()
    tables = frames["table_logs"].copy()
    menu = frames["menu"].copy()
    outlets = frames["outlets"].copy()
    mods = frames["modifications"].copy()

    tickets["prep_time_minutes"] = (
        tickets["ready_time"] - tickets["start_time"]
    ).dt.total_seconds() / 60

    tickets = tickets.merge(
        menu[["item_id", "item_name", "category", "target_prep_minutes", "unit_price"]],
        on="item_id", how="left", validate="many_to_one"
    )
    tickets["delay_minutes"] = tickets["prep_time_minutes"] - tickets["target_prep_minutes"]
    tickets["is_delayed"] = tickets["delay_minutes"] > 0
    tickets["order_date"] = tickets["received_time"].dt.date
    tickets["hour"] = tickets["received_time"].dt.hour
    tickets["time_slot"] = tickets["hour"].apply(
        lambda h: "Lunch" if 11 <= h < 16 else ("Dinner" if 17 <= h < 23 else "Other")
        if pd.notna(h) else "Unknown"
    )

    # Attach outlet and order attributes to each kitchen ticket.
    ticket_analysis = tickets.merge(
        orders[["order_id", "outlet_id", "table_id", "order_time", "total_amount", "order_status"]],
        on="order_id", how="left", validate="many_to_one"
    ).merge(
        outlets[["outlet_id", "outlet_name", "city", "available_tables"]],
        on="outlet_id", how="left", validate="many_to_one"
    )

    # Modifications are counted at order-line-item grain, not by joining raw rows
    # (which could multiply tickets when multiple changes exist).
    mod_counts = (
        mods.groupby(["order_id", "line_no", "item_id"], dropna=False)
        .size().reset_index(name="modification_count")
    )
    ticket_analysis = ticket_analysis.merge(
        mod_counts, on=["order_id", "line_no", "item_id"], how="left"
    )
    ticket_analysis["modification_count"] = ticket_analysis["modification_count"].fillna(0).astype(int)
    ticket_analysis["has_modification"] = ticket_analysis["modification_count"] > 0

    tables["occupancy_minutes"] = (
        tables["release_time"] - tables["seating_time"]
    ).dt.total_seconds() / 60
    tables = tables.merge(
        outlets[["outlet_id", "outlet_name", "city", "available_tables"]],
        on="outlet_id", how="left", validate="many_to_one"
    )
    tables["seat_hours"] = tables["party_size"] * tables["occupancy_minutes"] / 60
    tables["order_date"] = tables["seating_time"].dt.date
    tables = tables.merge(
        orders[["order_id", "total_amount", "order_status"]],
        on="order_id", how="left", validate="one_to_one"
    )
    return {
        **frames,
        "orders": orders,
        "tickets_analysis": ticket_analysis,
        "table_analysis": tables,
        "menu": menu,
        "outlets": outlets,
        "order_items": order_items,
    }


# Load and validate
try:
    data = build_analysis(load_data(str(DATA_DIR)))
except Exception as exc:
    st.error("The dashboard could not load the datasets.")
    st.markdown(
        "**Check that your project has this structure:**\n\n"
        "`Restaurant_Operations_Project/app.py` and "
        "`Restaurant_Operations_Project/data/` containing all eight CSV files."
    )
    st.code("data/orders.csv\ndata/order_items.csv\ndata/kitchen_tickets.csv\n"
            "data/modifications.csv\ndata/table_logs.csv\ndata/menu.csv\n"
            "data/outlets.csv\ndata/staff.csv")
    st.exception(exc)
    st.stop()

orders = data["orders"]
tickets_all = data["tickets_analysis"]
tables_all = data["table_analysis"]
outlets = data["outlets"]

# Sidebar navigation and filters
with st.sidebar:
    st.markdown("## 🍽️ Restaurant Ops")
    st.caption("DATA ENGINEERING & VISUALISATION")
    st.divider()
    page = st.radio(
        "WORKSPACE",
        ["Executive Overview", "Kitchen Intelligence", "Menu Performance",
         "Table Turnover", "Data & Methodology"],
        label_visibility="visible",
    )
    st.divider()
    st.markdown("### ANALYSIS FILTERS")
    outlet_options = ["All outlets"] + sorted(outlets["outlet_name"].dropna().unique().tolist())
    selected_outlets = st.multiselect("Outlet", outlet_options, default=["All outlets"])
    if not selected_outlets or "All outlets" in selected_outlets:
        selected_ids = outlets["outlet_id"].tolist()
        selected_outlet_names = outlets["outlet_name"].tolist()
    else:
        selected_outlet_names = selected_outlets
        selected_ids = outlets.loc[outlets["outlet_name"].isin(selected_outlets), "outlet_id"].tolist()

   
    valid_dates = orders["order_time"].dropna()
    min_date = valid_dates.min().date()
    max_date = valid_dates.max().date()

    date_options = [
        date.strftime("%d %b %Y")
        for date in pd.date_range(min_date, max_date).date
    ]

    st.markdown("**Order date range**")
    start_label = st.selectbox(
        "Start date",
        date_options,
        index=0,
    )
    end_label = st.selectbox(
        "End date",
        date_options,
        index=len(date_options) - 1,
    )

    start_date = pd.to_datetime(start_label, format="%d %b %Y").date()
    end_date = pd.to_datetime(end_label, format="%d %b %Y").date()

    if start_date > end_date:
        st.warning("Start date must be before end date.")
        start_date, end_date = end_date, start_date


    st.divider()
    st.caption("Dataset: 17–23 November 2026")
    st.caption("Project data is synthetic and intended for academic analysis.")

orders_f = orders[
    orders["outlet_id"].isin(selected_ids)
    & orders["order_time"].dt.date.between(start_date, end_date)
].copy()
tickets_f = tickets_all[
    tickets_all["outlet_id"].isin(selected_ids)
    & tickets_all["order_date"].between(start_date, end_date)
].copy()
tables_f = tables_all[
    tables_all["outlet_id"].isin(selected_ids)
    & tables_all["order_date"].between(start_date, end_date)
].copy()

# Header
st.markdown('<div class="eyebrow">OPERATIONS PERFORMANCE / ANALYTICS SUITE</div>', unsafe_allow_html=True)
st.title("Restaurant Operations Dashboard")
st.markdown(
    '<div class="subtle">A unified view of kitchen efficiency, menu execution, '
    'and dining-room utilisation.</div>',
    unsafe_allow_html=True,
)
st.write("")

# --------------------------- EXECUTIVE OVERVIEW ---------------------------
if page == "Executive Overview":
    section_heading("01 / Leadership view", "Executive Overview",
                    "Monitor service performance across outlets and the selected reporting period.")

    revenue = orders_f["total_amount"].sum()
    order_count = orders_f["order_id"].nunique()
    avg_prep = tickets_f["prep_time_minutes"].mean()
    avg_occupancy = tables_f["occupancy_minutes"].mean()
    delayed_pct = tickets_f["is_delayed"].mean() * 100 if len(tickets_f) else 0

    metric_row([
        ("Total revenue", money(revenue), "Sum of order-level total_amount for filtered orders"),
        ("Orders processed", f"{order_count:,}", "Distinct orders in the selected period"),
        ("Average kitchen prep", minutes(avg_prep) if pd.notna(avg_prep) else "—", "Ready time minus kitchen start time"),
        ("Tickets delayed", f"{delayed_pct:.1f}%", "Actual preparation time greater than menu target"),
    ])
    st.write("")
    metric_row([
        ("Average table occupancy", minutes(avg_occupancy) if pd.notna(avg_occupancy) else "—",
         "Release time minus seating time"),
        ("Kitchen tickets", f"{len(tickets_f):,}", "Ticket-level records in the selected period"),
        ("Parties served", f"{len(tables_f):,}", "Table-log records in the selected period"),
        ("Active outlets", f"{orders_f['outlet_id'].nunique():,}", "Outlets with orders in the selected period"),
    ])

    st.write("")
    left, right = st.columns([1.35, 1])
    with left:
        daily = orders_f.assign(order_day=orders_f["order_time"].dt.date).groupby("order_day", as_index=False).agg(
            Revenue=("total_amount", "sum"), Orders=("order_id", "nunique")
        )
        fig = px.area(daily, x="order_day", y="Revenue", markers=True,
                      title="Daily revenue trend", labels={"order_day": "Order date", "Revenue": "Revenue (₹)"})
        fig.update_traces(line_color="#38cdb5", fillcolor="rgba(56,205,181,0.13)")
        st.plotly_chart(make_chart(fig, 370), use_container_width=True)
    with right:
        outlet_perf = tickets_f.groupby("outlet_name", as_index=False).agg(
            Avg_Prep=("prep_time_minutes", "mean"),
            Tickets=("ticket_id", "count")
        ).sort_values("Avg_Prep", ascending=True)
        fig = px.bar(outlet_perf, x="Avg_Prep", y="outlet_name", orientation="h",
                     color="Avg_Prep", color_continuous_scale=["#36cbb2", "#e8b65b"],
                     title="Average preparation time by outlet",
                     labels={"Avg_Prep": "Average prep (minutes)", "outlet_name": "Outlet"})
        st.plotly_chart(make_chart(fig, 370), use_container_width=True)

    st.write("")
    section_heading("Outlet scorecard", "Compare outlet performance",
                    "Revenue is calculated from orders; preparation and occupancy metrics are calculated at their respective record grains.")
    revenue_by_outlet = orders_f.groupby("outlet_id", as_index=False).agg(
        Revenue=("total_amount", "sum"), Orders=("order_id", "nunique")
    ).merge(outlets, on="outlet_id", how="left")
    prep_by_outlet = tickets_f.groupby("outlet_id", as_index=False).agg(
        Avg_prep_min=("prep_time_minutes", "mean"),
        Delay_rate_pct=("is_delayed", lambda x: x.mean() * 100),
    )
    occ_by_outlet = tables_f.groupby("outlet_id", as_index=False).agg(
        Avg_occupancy_min=("occupancy_minutes", "mean"),
        Seat_hours=("seat_hours", "sum"),
        Table_parties=("order_id", "nunique"),
    )
    scorecard = revenue_by_outlet.merge(prep_by_outlet, on="outlet_id", how="left").merge(
        occ_by_outlet, on="outlet_id", how="left"
    )
    scorecard["Revenue_per_seat_hour"] = scorecard["Revenue"] / scorecard["Seat_hours"].replace(0, pd.NA)
    display_scorecard = scorecard[[
        "outlet_name", "city", "Revenue", "Orders", "Avg_prep_min", "Delay_rate_pct",
        "Avg_occupancy_min", "Revenue_per_seat_hour"
    ]].rename(columns={
        "outlet_name": "Outlet", "city": "City", "Revenue": "Revenue (₹)",
        "Avg_prep_min": "Avg prep (min)", "Delay_rate_pct": "Delayed tickets (%)",
        "Avg_occupancy_min": "Avg occupancy (min)", "Revenue_per_seat_hour": "Revenue / seat-hour (₹)"
    })
    st.dataframe(
        display_scorecard.style.format({
            "Revenue (₹)": "₹{:,.0f}", "Avg prep (min)": "{:.2f}",
            "Delayed tickets (%)": "{:.1f}%", "Avg occupancy (min)": "{:.1f}",
            "Revenue / seat-hour (₹)": "₹{:.2f}",
        }, na_rep="—"),
        use_container_width=True, hide_index=True
    )

    if len(tickets_f):
        slowest = tickets_f.groupby("item_name")["prep_time_minutes"].mean().idxmax()
        st.markdown(
            f'<div class="insight"><b>Operational signal:</b> {slowest} has the highest '
            f'average preparation time in the current selection. Investigate its recipe complexity, '
            f'workstation, and demand before drawing conclusions.</div>',
            unsafe_allow_html=True,
        )

# --------------------------- KITCHEN INTELLIGENCE ---------------------------
elif page == "Kitchen Intelligence":
    section_heading("02 / Production performance", "Kitchen Intelligence",
                    "Understand ticket throughput, preparation-time variation, and target adherence.")

    valid_t = tickets_f.dropna(subset=["prep_time_minutes", "target_prep_minutes"]).copy()
    delay_pct = valid_t["is_delayed"].mean() * 100 if len(valid_t) else 0
    avg_delay = valid_t.loc[valid_t["is_delayed"], "delay_minutes"].mean()
    metric_row([
        ("Tickets analysed", f"{len(valid_t):,}", "Tickets with valid start and ready timestamps"),
        ("Average prep time", minutes(valid_t["prep_time_minutes"].mean()) if len(valid_t) else "—", "Mean start-to-ready duration"),
        ("Target delay rate", f"{delay_pct:.1f}%", "Share of tickets exceeding target preparation time"),
        ("Mean over-target time", minutes(avg_delay) if pd.notna(avg_delay) else "—", "Average excess time among delayed tickets"),
    ])
    st.write("")
    c1, c2 = st.columns(2)
    with c1:
        fig = px.histogram(valid_t, x="prep_time_minutes", nbins=22, marginal="box",
                           title="Distribution of kitchen preparation time",
                           labels={"prep_time_minutes": "Preparation time (minutes)", "count": "Tickets"},
                           color_discrete_sequence=["#36cbb2"])
        st.plotly_chart(make_chart(fig, 390), use_container_width=True)
    with c2:
        slot = valid_t.groupby("time_slot", as_index=False).agg(
            Avg_prep=("prep_time_minutes", "mean"), Tickets=("ticket_id", "count")
        )
        slot = slot[slot["time_slot"] != "Unknown"]
        fig = px.bar(slot, x="time_slot", y="Avg_prep", text_auto=".1f",
                     title="Average preparation time by service period",
                     labels={"time_slot": "Service period", "Avg_prep": "Average prep (minutes)"},
                     color="time_slot", color_discrete_sequence=["#36cbb2", "#5c8fe6", "#e8b65b"])
        st.plotly_chart(make_chart(fig, 390), use_container_width=True)

    item_perf = valid_t.groupby(["item_name", "category"], as_index=False).agg(
        Tickets=("ticket_id", "count"),
        Avg_prep=("prep_time_minutes", "mean"),
        Target=("target_prep_minutes", "mean"),
        Delay_rate=("is_delayed", lambda x: x.mean() * 100),
    ).sort_values("Avg_prep", ascending=False)
    item_perf["Avg excess"] = item_perf["Avg_prep"] - item_perf["Target"]
    fig = px.bar(item_perf.head(12).sort_values("Avg_prep"), x="Avg_prep", y="item_name",
                 orientation="h", color="Delay_rate", color_continuous_scale=["#36cbb2", "#e8b65b", "#e87575"],
                 title="Menu items with the longest average preparation time",
                 labels={"Avg_prep": "Average prep (minutes)", "item_name": "Menu item", "Delay_rate": "Delay rate (%)"})
    st.plotly_chart(make_chart(fig, 460), use_container_width=True)

    st.markdown("### Target adherence detail")
    st.dataframe(item_perf.rename(columns={
        "item_name": "Menu item", "category": "Category", "Tickets": "Tickets",
        "Avg_prep": "Avg prep (min)", "Target": "Target (min)",
        "Delay_rate": "Delayed (%)", "Avg excess": "Avg excess (min)"
    }).style.format({
        "Avg prep (min)": "{:.2f}", "Target (min)": "{:.1f}",
        "Delayed (%)": "{:.1f}%", "Avg excess (min)": "{:.2f}"
    }), use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="warning"><b>Interpretation note:</b> A high delay percentage and a high average preparation time '
        'are different signals. Delay percentage measures target adherence; average preparation time measures elapsed '
        'kitchen work time. Neither metric alone proves the cause of a delay.</div>',
        unsafe_allow_html=True,
    )

# --------------------------- MENU PERFORMANCE ---------------------------
elif page == "Menu Performance":
    section_heading("03 / Product-level analysis", "Menu Performance",
                    "Identify menu items that contribute to preparation workload and target misses.")

    valid_t = tickets_f.dropna(subset=["prep_time_minutes"]).copy()
    item = valid_t.groupby(["item_id", "item_name", "category"], as_index=False).agg(
        Ticket_count=("ticket_id", "count"),
        Avg_prep_min=("prep_time_minutes", "mean"),
        Delay_pct=("is_delayed", lambda x: x.mean() * 100),
        Avg_target_min=("target_prep_minutes", "mean"),
        Modification_tickets=("has_modification", "sum"),
    )
    item["Avg_excess_min"] = item["Avg_prep_min"] - item["Avg_target_min"]
    total_mods = int(data["modifications"].shape[0])
    metric_row([
        ("Menu items analysed", f"{item['item_id'].nunique():,}", "Distinct menu items with ticket records"),
        ("Modification records", f"{total_mods:,}", "Rows in modifications.csv for the full dataset"),
        ("Most time-intensive item", item.sort_values("Avg_prep_min", ascending=False)["item_name"].iloc[0] if len(item) else "—",
         "Highest mean preparation time in the current selection"),
        ("Highest delay item", item.sort_values("Delay_pct", ascending=False)["item_name"].iloc[0] if len(item) else "—",
         "Highest share of tickets above target"),
    ])
    st.write("")
    c1, c2 = st.columns(2)
    with c1:
        fig = px.scatter(item, x="Ticket_count", y="Avg_prep_min", size="Delay_pct",
                         color="category", hover_name="item_name",
                         hover_data={"Delay_pct": ":.1f", "Avg_target_min": ":.1f"},
                         title="Menu workload vs average preparation time",
                         labels={"Ticket_count": "Ticket volume", "Avg_prep_min": "Average prep (min)"})
        st.plotly_chart(make_chart(fig, 410), use_container_width=True)
    with c2:
        fig = px.bar(item.sort_values("Delay_pct"), x="Delay_pct", y="item_name", orientation="h",
                     color="Delay_pct", color_continuous_scale=["#36cbb2", "#e8b65b", "#e87575"],
                     title="Delay rate by menu item",
                     labels={"Delay_pct": "Delayed tickets (%)", "item_name": "Menu item"})
        st.plotly_chart(make_chart(fig, 410), use_container_width=True)

    st.markdown("### Modification comparison")
    mod_summary = valid_t.groupby("has_modification", as_index=False).agg(
        Tickets=("ticket_id", "count"),
        Avg_prep_min=("prep_time_minutes", "mean"),
        Delay_pct=("is_delayed", lambda x: x.mean() * 100),
    )
    mod_summary["Modification status"] = mod_summary["has_modification"].map(
        {True: "With modification", False: "No modification"}
    )
    st.dataframe(mod_summary[["Modification status", "Tickets", "Avg_prep_min", "Delay_pct"]].style.format({
        "Avg_prep_min": "{:.2f}", "Delay_pct": "{:.1f}%"
    }), use_container_width=True, hide_index=True)
    st.markdown(
        '<div class="warning"><b>Analytical caution:</b> Differences between modified and unmodified tickets are '
        'descriptive, not causal. Ticket complexity, item mix, demand, and staffing may also influence preparation time.</div>',
        unsafe_allow_html=True,
    )

    st.markdown("### Item-level detail")
    st.dataframe(item.rename(columns={
        "item_name": "Menu item", "category": "Category", "Ticket_count": "Tickets",
        "Avg_prep_min": "Avg prep (min)", "Delay_pct": "Delayed (%)",
        "Avg_target_min": "Target (min)", "Modification_tickets": "Modified tickets",
        "Avg_excess_min": "Avg excess (min)"
    }).style.format({
        "Avg prep (min)": "{:.2f}", "Delayed (%)": "{:.1f}%",
        "Target (min)": "{:.1f}", "Avg excess (min)": "{:.2f}"
    }), use_container_width=True, hide_index=True)

# --------------------------- TABLE TURNOVER ---------------------------
elif page == "Table Turnover":
    section_heading("04 / Dining-room utilisation", "Table Turnover",
                    "Evaluate guest occupancy duration, table utilisation, and revenue productivity.")

    avg_occ = tables_f["occupancy_minutes"].mean()
    parties = tables_f["order_id"].nunique()
    seat_hours = tables_f["seat_hours"].sum()
    revenue = tables_f["total_amount"].sum()
    rev_seat_hour = revenue / seat_hours if seat_hours else 0

    metric_row([
        ("Parties served", f"{parties:,}", "Distinct orders with table-log records"),
        ("Average occupancy", minutes(avg_occ) if pd.notna(avg_occ) else "—", "Mean seating-to-release duration"),
        ("Occupied seat-hours", f"{seat_hours:,.1f}", "Sum of party size × occupancy duration in hours"),
        ("Revenue / seat-hour", f"₹{rev_seat_hour:,.2f}", "Order revenue divided by occupied seat-hours"),
    ])
    st.write("")
    outlet_table = tables_f.groupby(["outlet_id", "outlet_name", "available_tables"], as_index=False).agg(
        Parties=("order_id", "nunique"),
        Avg_occupancy=("occupancy_minutes", "mean"),
        Seat_hours=("seat_hours", "sum"),
        Revenue=("total_amount", "sum"),
    )
    # Use the actual inclusive number of calendar days in the selected reporting window.
    days_in_window = max((end_date - start_date).days + 1, 1)
    outlet_table["Turnover_per_table_per_day"] = (
        outlet_table["Parties"] / outlet_table["available_tables"] / days_in_window
    )
    outlet_table["Revenue_per_seat_hour"] = (
        outlet_table["Revenue"] / outlet_table["Seat_hours"].replace(0, pd.NA)
    )

    c1, c2 = st.columns(2)
    with c1:
        fig = px.bar(outlet_table, x="outlet_name", y="Turnover_per_table_per_day",
                     color="Turnover_per_table_per_day", color_continuous_scale=["#5c8fe6", "#36cbb2"],
                     title="Average table turns per table per day",
                     labels={"outlet_name": "Outlet", "Turnover_per_table_per_day": "Turns / table / day"})
        st.plotly_chart(make_chart(fig, 390), use_container_width=True)
    with c2:
        fig = px.bar(outlet_table, x="outlet_name", y="Revenue_per_seat_hour",
                     color="Revenue_per_seat_hour", color_continuous_scale=["#5c8fe6", "#36cbb2"],
                     title="Revenue productivity by outlet",
                     labels={"outlet_name": "Outlet", "Revenue_per_seat_hour": "Revenue / seat-hour (₹)"})
        st.plotly_chart(make_chart(fig, 390), use_container_width=True)

    st.markdown("### Outlet utilisation scorecard")
    st.dataframe(outlet_table.rename(columns={
        "outlet_name": "Outlet", "available_tables": "Available tables",
        "Parties": "Parties served", "Avg_occupancy": "Avg occupancy (min)",
        "Seat_hours": "Occupied seat-hours", "Revenue": "Revenue (₹)",
        "Turnover_per_table_per_day": "Turns / table / day",
        "Revenue_per_seat_hour": "Revenue / seat-hour (₹)"
    }).style.format({
        "Avg occupancy (min)": "{:.1f}", "Occupied seat-hours": "{:.1f}",
        "Revenue (₹)": "₹{:,.0f}", "Turns / table / day": "{:.2f}",
        "Revenue / seat-hour (₹)": "₹{:.2f}"
    }, na_rep="—"), use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="insight"><b>Metric definitions:</b> Table turnover per day = parties served ÷ available tables ÷ '
        'days in the selected date window. Revenue per seat-hour = outlet revenue ÷ occupied seat-hours. '
        'These are operational ratios, not measures of profit.</div>',
        unsafe_allow_html=True,
    )

# --------------------------- DATA & METHODOLOGY ---------------------------
elif page == "Data & Methodology":
    section_heading("05 / Engineering notes", "Data & Methodology",
                    "Understand the source tables, integration logic, metric definitions, and limitations.")

    st.markdown("### Data inventory")
    inventory = []
    for key, filename in REQUIRED_FILES.items():
        df = data[key]
        inventory.append({"Source file": filename, "Rows": len(df), "Columns": len(df.columns),
                          "Fields": ", ".join(df.columns)})
    st.dataframe(pd.DataFrame(inventory), use_container_width=True, hide_index=True)

    st.markdown("### Data integration model")
    st.markdown("""
    - **Orders** is the order-level source for outlet, order timestamp, and revenue.
    - **Order items** contains line-level quantities and item values.
    - **Kitchen tickets** records received, start, and ready timestamps for each item ticket.
    - **Menu** supplies item names, categories, and target preparation times.
    - **Table logs** records party size and seating/release timestamps.
    - **Modifications** records order-line changes and is aggregated before joining to ticket data.
    - **Outlets** supplies outlet names, cities, and available table counts.
    - **Staff roster** supplies role and shift information for future staffing analysis.

    Ticket records are enriched using `item_id`, `order_id`, and outlet metadata. Modifications are
    aggregated by `order_id + line_no + item_id` before joining, preventing duplicate ticket rows.
    """)

    st.markdown("### KPI calculation dictionary")
    definitions = pd.DataFrame([
        ["Preparation time", "(ready_time − start_time) in minutes", "Kitchen ticket"],
        ["Delayed ticket", "Preparation time > target_prep_minutes", "Kitchen ticket"],
        ["Delay rate", "Delayed tickets ÷ valid tickets × 100", "Filtered ticket set"],
        ["Occupancy time", "(release_time − seating_time) in minutes", "Table log"],
        ["Table turnover / day", "Parties ÷ available tables ÷ days in selected window", "Outlet"],
        ["Occupied seat-hours", "Σ(party_size × occupancy_minutes ÷ 60)", "Table log"],
        ["Revenue / seat-hour", "Order revenue ÷ occupied seat-hours", "Outlet"],
    ], columns=["Metric", "Formula", "Grain"])
    st.dataframe(definitions, use_container_width=True, hide_index=True)

    st.markdown("### Data quality and limitations")
    st.markdown("""
    - The project dataset is **synthetic**, created for academic demonstration; it does not represent verified
      performance at real restaurant outlets.
    - Timestamp fields are parsed into datetime values. Invalid or missing timestamps are excluded from
      duration calculations where pandas returns missing values.
    - Preparation time measures kitchen start-to-ready duration; it does not include all waiting time before
      work starts.
    - Revenue per seat-hour is not profit per seat-hour because operating costs are not included.
    - Associations involving modifications, service periods, or outlet performance do not establish causation.
    - Staff roster data describes scheduled shifts; it is not joined to ticket timestamps as actual attendance
      or station assignment data is unavailable.
    """)

    st.markdown("### Staff roster snapshot")
    staff = data["staff"].merge(
        outlets[["outlet_id", "outlet_name"]], on="outlet_id", how="left"
    )
    staff_summary = staff.groupby(["outlet_name", "role"], as_index=False).agg(
        Staff_count=("staff_id", "nunique")
    )
    fig = px.bar(staff_summary, x="outlet_name", y="Staff_count", color="role",
                 barmode="stack", title="Rostered staff by outlet and role",
                 labels={"outlet_name": "Outlet", "Staff_count": "Staff count", "role": "Role"})
    st.plotly_chart(make_chart(fig, 360), use_container_width=True)
    st.dataframe(staff, use_container_width=True, hide_index=True)

# Download filtered ticket data on every page
st.divider()
with st.expander("Export filtered analysis data"):
    export_cols = [
        "ticket_id", "order_id", "outlet_name", "item_name", "category",
        "received_time", "start_time", "ready_time", "prep_time_minutes",
        "target_prep_minutes", "delay_minutes", "is_delayed", "modification_count"
    ]
    available_cols = [c for c in export_cols if c in tickets_f.columns]
    csv_data = tickets_f[available_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download filtered kitchen ticket analysis (CSV)",
        data=csv_data,
        file_name="filtered_kitchen_ticket_analysis.csv",
        mime="text/csv",
    )

st.markdown(
    '<div class="subtle" style="text-align:center; padding-top:16px; font-size:0.8rem;">'
    'RESTAURANT OPERATIONS ANALYTICS · ACADEMIC MINI-PROJECT · SYNTHETIC DATA'
    '</div>',
    unsafe_allow_html=True,
)

