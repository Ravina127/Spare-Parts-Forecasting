

import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Spare Parts Forecasting",
    page_icon="🚗",
    layout="wide"
)

# ==========================================
# 2. LOAD DATASETS
# ==========================================

@st.cache_data
def load_data():

    service = pd.read_csv("service_data.csv")
    weekly = pd.read_csv("weekly_demand.csv")
    summary = pd.read_csv("final_summary.csv")
    inventory = pd.read_csv("jit_inventory_plan.csv")

    live_forecast = pd.read_csv(
        "streamlit_forecast_results.csv"
    )

    service["invoice_date"] = pd.to_datetime(
        service["invoice_date"],
        dayfirst=True,
        errors="coerce"
    )

    service["current_km_reading"] = pd.to_numeric(
        service["current_km_reading"],
        errors="coerce"
    )

    weekly["invoice_date"] = pd.to_datetime(
        weekly["invoice_date"],
        errors="coerce"
    )

    return service, weekly, summary, inventory, live_forecast


try:
    (
        df,
        weekly_df,
        forecast_df,
        inventory_df,
        live_forecast_df
    ) = load_data()

except Exception as e:
    st.error(f"Unable to load project files: {e}")
    st.stop()


# ==========================================
# 3. DASHBOARD TITLE
# ==========================================

st.title("🚗 Spare Parts Forecasting Dashboard")

st.markdown(
    "### Vehicle Service Analytics & Inventory Optimization"
)

st.caption(
    "Data Analysis | Machine Learning | Demand Forecasting | Inventory Planning"
)

st.divider()


# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")

models = sorted(
    df["vehicle_model"].dropna().unique().tolist()
)

selected_models = st.sidebar.multiselect(
    "Select Vehicle Models",
    models,
    default=models
)

filtered_df = df[
    df["vehicle_model"].isin(selected_models)
].copy()

st.sidebar.divider()

st.sidebar.info(
    "Use filters to explore vehicle service data."
)


# ==========================================
# 5. BUSINESS OVERVIEW
# ==========================================

st.header("📊 Business Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Records",
    f"{len(filtered_df):,}"
)

c2.metric(
    "Vehicle Models",
    filtered_df["vehicle_model"].nunique()
)

c3.metric(
    "Unique Vehicles",
    filtered_df["vehicle_no"].nunique()
)

c4.metric(
    "Unique Parts / Items",
    filtered_df["invoice_line_text"].nunique()
)

st.divider()


# ==========================================
# 6. EXPLORATORY DATA ANALYSIS
# ==========================================

st.header("📈 Exploratory Data Analysis")

tab1, tab2, tab3 = st.tabs(
    ["Monthly Trend", "Vehicle Analysis", "Parts Analysis"]
)

# MONTHLY TREND

with tab1:

    monthly = (
        filtered_df.dropna(subset=["invoice_date"])
        .set_index("invoice_date")
        .resample("ME")
        .size()
        .reset_index(name="Invoice Lines")
    )

    fig1 = px.line(
        monthly,
        x="invoice_date",
        y="Invoice Lines",
        markers=True,
        title="Monthly Service Line Trend"
    )

    fig1.update_layout(
        xaxis_title="Month",
        yaxis_title="Number of Invoice Lines"
    )

    st.plotly_chart(fig1, use_container_width=True)


# VEHICLE ANALYSIS

with tab2:

    vehicle_counts = (
        filtered_df["vehicle_model"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    vehicle_counts.columns = [
        "Vehicle Model",
        "Records"
    ]

    fig2 = px.bar(
        vehicle_counts,
        x="Records",
        y="Vehicle Model",
        orientation="h",
        title="Top 10 Vehicle Models",
        text="Records"
    )

    fig2.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig2, use_container_width=True)


# PARTS ANALYSIS

with tab3:

    item_counts = (
        filtered_df["invoice_line_text"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    item_counts.columns = [
        "Part / Item",
        "Frequency"
    ]

    fig3 = px.bar(
        item_counts,
        x="Frequency",
        y="Part / Item",
        orientation="h",
        title="Top 10 Frequently Used Parts",
        text="Frequency"
    )

    fig3.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig3, use_container_width=True)


# ==========================================
# 7. VEHICLE KM ANALYSIS
# ==========================================

st.divider()

st.header("🚘 Vehicle KM Analysis")

km_data = filtered_df.dropna(
    subset=["current_km_reading"]
)

fig4 = px.histogram(
    km_data,
    x="current_km_reading",
    nbins=30,
    title="Distribution of Current KM Reading"
)

fig4.update_layout(
    xaxis_title="Current KM Reading",
    yaxis_title="Vehicle Count"
)

st.plotly_chart(fig4, use_container_width=True)


# ==========================================
# 8. SPARE PARTS DEMAND FORECASTING
# ==========================================

st.divider()

st.header("🔮 Spare Parts Demand Forecasting")

st.write(
    "Select a spare part to view its calculated "
    "next-week demand forecast."
)

available_parts = (
    live_forecast_df["part"]
    .dropna()
    .tolist()
)

selected_part = st.selectbox(
    "Select Spare Part",
    available_parts
)

if st.button("🔮 Predict Demand", type="primary"):

    forecast_row = live_forecast_df[
        live_forecast_df["part"] == selected_part
    ]

    summary_row = forecast_df[
        forecast_df["part"] == selected_part
    ]

    if forecast_row.empty:
        st.error("Forecast result not found.")
    else:

        forecast = forecast_row.iloc[0]

        prediction = float(
            forecast["Forecast Next Week"]
        )

        best_model = str(
            forecast["Best Model"]
        )

        st.subheader(
            f"Forecast Results: {selected_part}"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Forecast Demand",
            f"{prediction:.1f} units"
        )

        col2.metric(
            "Best Model",
            best_model
        )

        if not summary_row.empty and "safety_stock" in summary_row.columns:

            safety_stock = summary_row.iloc[0]["safety_stock"]

            col3.metric(
                "Safety Stock",
                f"{float(safety_stock):.1f} units"
            )

        else:
            col3.metric(
                "Safety Stock",
                "Not available"
            )

        st.success(
            "Forecast result loaded successfully!"
        )

        # HISTORICAL DEMAND

        if selected_part in weekly_df.columns:

            part_history = weekly_df[
                ["invoice_date", selected_part]
            ].copy()

            part_history = part_history.dropna(
                subset=["invoice_date"]
            ).sort_values("invoice_date")

            history = part_history.rename(
                columns={selected_part: "Demand"}
            )

            fig5 = px.line(
                history,
                x="invoice_date",
                y="Demand",
                markers=True,
                title=f"Historical Weekly Demand - {selected_part}"
            )

            fig5.update_layout(
                xaxis_title="Week",
                yaxis_title="Demand (Units)"
            )

            st.plotly_chart(
                fig5,
                use_container_width=True
            )

        st.info(
            "Forecast is calculated using the selected "
            "best forecasting model and historical demand. "
            "The displayed result is loaded from the latest "
            "saved notebook forecast CSV."
        )


# ==========================================
# 9. INVENTORY PLANNING
# ==========================================

st.divider()

st.header("📦 Inventory Planning")

st.write(
    "View safety stock, reorder point and "
    "recommended inventory levels."
)

inventory_rows = inventory_df[
    inventory_df["part"] == selected_part
]

if not inventory_rows.empty:

    inventory = inventory_rows.iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Safety Stock",
        f"{float(inventory['safety_stock']):.1f} units"
    )

    col2.metric(
        "Reorder Point",
        f"{inventory['reorder_point']} units"
    )

    col3.metric(
        "Order Up To Level",
        f"{inventory['order_up_to']} units"
    )

    st.subheader("Inventory Recommendation")

    st.write(f"**Selected Part:** {selected_part}")

    st.write(
        f"**Forecast Model:** {inventory['best_model']}"
    )

    st.write(
        f"**Next Week Forecast:** "
        f"{float(inventory['forecast_next_week']):.1f} units"
    )

    st.write(
        f"**Recommended Order-up-to Level:** "
        f"{inventory['order_up_to']} units"
    )

else:
    st.warning("Inventory information not available for this part.")

st.subheader("Complete Inventory Plan")

st.dataframe(
    inventory_df,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 10. DATASET PREVIEW
# ==========================================

st.divider()

st.header("📋 Dataset Preview")

st.dataframe(
    filtered_df.head(100),
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.caption(
    "Spare Parts Forecasting Project | "
    "Python | Pandas | Plotly | Streamlit | Machine Learning"
)

st.success(
    "Dashboard loaded successfully!"
)
