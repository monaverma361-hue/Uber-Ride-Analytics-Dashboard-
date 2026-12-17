from pathlib import Path

import streamlit as st
from backend.overview import Overview
from backend.revenue import Revenue
from backend.vehicle import Vehicle
from backend.cancellation import Cancellation
import plotly.express as px
import pandas as pd


overview = Overview()
revenue_dashboard = Revenue()
vehicle_dashboard = Vehicle()
cancellation_dashboard = Cancellation()


logo_path = str(Path(__file__).resolve().parent / "uber-512.png")
st.sidebar.image(logo_path, width=180)
st.sidebar.title("UBER")

st.markdown(
    """
    <style>
    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
        min-height: 2.8rem;
        margin: 0.25rem 0;
        border: 1px solid rgba(49, 51, 63, 0.18);
        border-radius: 0.6rem;
        background-color: #ffffff;
        color: #222222;
        font-weight: 600;
        text-align: left;
        padding: 0.65rem 1rem;
        transition: background-color 120ms ease, border-color 120ms ease;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: #f2f5f7;
        border-color: #9aa4ad;
        color: #111111;
    }
    [data-testid="stSidebar"] [data-testid="stImage"] {
        background-color: #ffffff;
        border-radius: 0.5rem;
        padding: 0.5rem;
        box-sizing: border-box;
    }
    [data-testid="stMainBlockContainer"] {
        padding-left: 0.5rem;
        padding-right: 0.5rem;
    }
    [data-testid="stMetricLabel"] {
    display: flex;
    justify-content: center;
    width: 100%;
    text-align: center;
    }
    [data-testid="stMetricLabel"] > div {
        width: 100%;
        text-align: center;
    }
    [data-testid="stMetricValue"] {
        display: flex;
        justify-content: center;
        width: 100%;
        text-align: center;
    }
    [data-testid="stMetric"] {
        text-align: center;
    }
    [data-testid="stColumn"]:first-child h3 {
        text-align: center;
    }
    [data-testid="stColumn"]:first-child [data-testid="stVerticalBlock"] {
        gap: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


if "selected_tab" not in st.session_state:
    st.session_state.selected_tab = "Overview"

if st.sidebar.button("Overview", use_container_width=True):
    st.session_state.selected_tab = "Overview"
if st.sidebar.button("Revenue", use_container_width=True):
    st.session_state.selected_tab = "Revenue"
if st.sidebar.button("Vehicle Details", use_container_width=True):
    st.session_state.selected_tab = "Vehicle Details"
if st.sidebar.button("Cancellation", use_container_width=True):
    st.session_state.selected_tab = "Cancellation"


if st.session_state.selected_tab == "Overview":
# First row: Left section and right section

    col1, col2 = st.columns([0.42, 0.58], gap="small", vertical_alignment="top")
    # Left section: Two KPIs vertically
    with col1:
        with st.container(border=True, height=140, width="stretch"):
            st.metric("Total Bookings", "150,000")

        with st.container(border=True, height=140, width="stretch"):
            st.metric("Completed Bookings", "93,000")

        st.markdown("<div style='height: 35px;'></div>", unsafe_allow_html=True)
        with st.container(border=True,height=350, width="stretch"):
            st.subheader("Top 5 Pickup Locations")
            location, booking_value = overview.booking_by_pickup()
            pickup_df = pd.DataFrame({
                "Pickup Location": location,
                "Total Booking Value": booking_value
            })
            st.dataframe(pickup_df, hide_index=True, width="stretch")

    with col2:
        hour, count = overview.booking_by_hours()

        fig = px.bar(
            x=hour,
            y=count,
            labels={
                "x": "Hour of Day",
                "y": "Number of Bookings"
            },
            title="Bookings by Hour"
        )
        fig.update_layout(
        height=350,
        title_x=0.5,
        margin=dict(
            l=45,
            r=15,
            t=55,
            b=40
        )
    )
        st.plotly_chart(
        fig,
        width="stretch",
        config={"responsive": True}
    )
        month, booking = overview.booking_by_month()
        monthly_fig = px.line(
            x=month,
            y=booking,
            labels={
                "x": "Month",
                "y": "Total Bookings"
            },
            title="Monthly Bookings",
            markers=True
        )
        monthly_fig.update_layout(title_x=0.5,margin=dict(t=25))
        st.plotly_chart(
            monthly_fig,
            width="stretch",
            config={"responsive": True}
        )


if st.session_state.selected_tab == "Revenue":
    col1, col2 = st.columns([0.5, 0.5], gap="small", vertical_alignment="top")
    with col1:
        st.markdown("<div style='height: 70px;'></div>", unsafe_allow_html=True)
        with st.container(border=True, height=140, width="stretch"):

            st.metric("Total Revenue", "₹7,52,54,474")

        with st.container(border=True, height=140, width="stretch"):

            st.metric("Average Booking Value", "₹508")


        vehicle_type, vehicle_revenue = revenue_dashboard.revenue_by_vehicle_type()
        st.markdown("<div style='height: 55px;'></div>", unsafe_allow_html=True)
        vehicle_fig = px.bar(
            x=vehicle_type,
            y=vehicle_revenue,
            labels={
                "x": "Vehicle Type",
                "y": "Total Revenue"
            },
            title="Revenue by Vehicle Type"
        )
        vehicle_fig.update_layout(title_x=0.5)
        st.plotly_chart(
            vehicle_fig,
            width="stretch",
            config={"responsive": True}
        )

    with col2:
        day_name, daily_revenue = revenue_dashboard.revenue_by_day()
        day_fig = px.bar(
            x=day_name,
            y=daily_revenue,
            labels={
                "x": "Day",
                "y": "Total Revenue"
            },
            title="Revenue by Day of Week"
        )
        day_fig.update_layout(
    title=dict(
        text="Revenue by Day of Week",
        x=0.5,
        xanchor="center",
        y=0.95,
        yanchor="top"
    ),
    height=400,
    margin=dict(t=60, b=40, l=40, r=20)
)
        st.plotly_chart(
            day_fig,
            width="stretch",
            config={"responsive": True}
        )

        month, monthly_values = revenue_dashboard.monthly_revenue()

        revenue_fig = px.line(x=month, y=monthly_values, labels={"x": "Month", "y": "Total Revenue"}, title="Monthly Revenue", markers=True)

        revenue_fig.update_layout(title_x=0.5, margin=dict(t=25))

        st.plotly_chart(revenue_fig, width="stretch", config={"responsive": True})
if st.session_state.selected_tab == "Vehicle Details":
    customer_vehicle_types, customer_ratings = vehicle_dashboard.customer_average_rating_by_vehicle_type()
    driver_vehicle_types, driver_ratings = vehicle_dashboard.driver_average_rating_by_vehicle_type()

    customer_rating_values = [rating for rating in customer_ratings if rating is not None]
    driver_rating_values = [rating for rating in driver_ratings if rating is not None]
    average_customer_rating = (
        sum(customer_rating_values) / len(customer_rating_values)
        if customer_rating_values else None
    )
    average_driver_rating = (
        sum(driver_rating_values) / len(driver_rating_values)
        if driver_rating_values else None
    )

    rating_col1, rating_col2 = st.columns([0.5, 0.5], gap="small", vertical_alignment="top")
    with rating_col1:
        with st.container(border=True, height=140, width="stretch"):
            st.metric(
                "Average Customer Rating",
                f"{average_customer_rating:.2f}" if average_customer_rating is not None else "N/A"
            )
    with rating_col2:
        with st.container(border=True, height=140, width="stretch"):
            st.metric(
                "Average Driver Rating",
                f"{average_driver_rating:.2f}" if average_driver_rating is not None else "N/A"
            )

    booking_vehicle_types, booking_counts = vehicle_dashboard.booking_count_by_vehicle_type()
    distance_vehicle_types, average_ride_distances = vehicle_dashboard.average_ride_distance_by_vehicle_type()

    chart_col1, chart_col2 = st.columns([0.5, 0.5], gap="small", vertical_alignment="top")
    with chart_col1:
        booking_fig = px.bar(
            x=booking_vehicle_types,
            y=booking_counts,
            labels={"x": "Vehicle Type", "y": "Booking Count"},
            title="Booking Count by Vehicle Type"
        )
        booking_fig.update_layout(title_x=0.35, height=350)
        st.plotly_chart(
            booking_fig,
            width="stretch",
            config={"responsive": True}
        )

    with chart_col2:
        distance_fig = px.bar(
            x=distance_vehicle_types,
            y=average_ride_distances,
            labels={"x": "Vehicle Type", "y": "Average Ride Distance"},
            title="Average Ride Distance by Vehicle Type"
        )
        distance_fig.update_layout(title_x=0.20, height=350)
        st.plotly_chart(
            distance_fig,
            width="stretch",
            config={"responsive": True}
        )

if st.session_state.selected_tab == "Cancellation":
    customer_cancellation_percentage = cancellation_dashboard.customer_cancellation_percentage()
    driver_cancellation_percentage = cancellation_dashboard.driver_cancellation_percentage()
    overall_cancellation_percentage = cancellation_dashboard.overall_cancellation_percentage()

    booking_status, booking_counts = cancellation_dashboard.booking_status_count()
    customer_reasons, customer_reason_counts = cancellation_dashboard.customer_cancellation_reasons()
    driver_reasons, driver_reason_counts = cancellation_dashboard.driver_cancellation_reasons()

    kpi_col1, kpi_col2, kpi_col3 = st.columns(
        [1, 1, 1], gap="small", vertical_alignment="top"
    )
    with kpi_col1:
        with st.container(border=True, height=140, width="stretch"):
            st.metric(
                "Customer Cancellation Percentage",
                f"{customer_cancellation_percentage:.2f}%"
                if customer_cancellation_percentage is not None else "N/A"
            )
    with kpi_col2:
        with st.container(border=True, height=140, width="stretch"):
            st.metric(
                "Driver Cancellation Percentage",
                f"{driver_cancellation_percentage:.2f}%"
                if driver_cancellation_percentage is not None else "N/A"
            )
    with kpi_col3:
        with st.container(border=True, height=140, width="stretch"):
            st.metric(
                "Overall Cancellation Percentage",
                f"{overall_cancellation_percentage:.2f}%"
                if overall_cancellation_percentage is not None else "N/A"
            )

    status_total = sum(booking_counts)
    status_shares = [
        (count / status_total * 100) if status_total else 0
        for count in booking_counts
    ]
    booking_status_df = pd.DataFrame({
        "Booking Status": booking_status,
        "Total Count": booking_counts,
        "Share": status_shares
    })
    booking_status_fig = px.bar(
        booking_status_df,
        x="Total Count",
        y="Booking Status",
        orientation="h",
        custom_data=["Share"],
        title="Booking Status Distribution"
    )
    booking_status_fig.update_traces(
        texttemplate="%{x:,} (%{customdata[0]:.1f}%)",
        textposition="outside",
        cliponaxis=False
    )
    booking_status_fig.update_layout(
        title=dict(text="Booking Status Distribution", x=0.5, xanchor="center"),
        height=390,
        margin=dict(t=65, b=45, l=190, r=100),
        showlegend=False,
        xaxis_title="Booking Count",
        yaxis_title=None,
        yaxis=dict(categoryorder="total ascending")
    )
    with st.container(border=True, width="stretch"):
        st.plotly_chart(
            booking_status_fig,
            width="stretch",
            config={"responsive": True}
        )

    reason_col1, reason_col2 = st.columns(
        [1, 1], gap="small", vertical_alignment="top"
    )
    with reason_col1:
        customer_reason_df = pd.DataFrame({
            "Cancellation Reason": customer_reasons,
            "Cancellation Count": customer_reason_counts
        })
        customer_reason_fig = px.pie(
            customer_reason_df,
            names="Cancellation Reason",
            values="Cancellation Count",
            title="Customer Cancellation Reasons"
        )
        customer_reason_fig.update_traces(
            textinfo="none",
            hovertemplate=(
                "%{label}<br>Count: %{value:,}<br>Share: %{percent}<extra></extra>"
            ),
            domain=dict(x=[0, 1], y=[0.22, 1])
        )
        customer_reason_fig.update_layout(
            title=dict(text="Customer Cancellation Reasons", x=0.5, xanchor="center"),
            height=520,
            margin=dict(t=60, b=35, l=10, r=10),
            showlegend=True,
            legend=dict(
                orientation="h",
                x=0.5,
                xanchor="center",
                y=0.10,
                yanchor="top",
                font=dict(size=11),
                itemsizing="constant",
                tracegroupgap=5
            )
        )
        with st.container(border=True, width="stretch"):
            st.plotly_chart(
                customer_reason_fig,
                width="stretch",
                config={"responsive": True}
            )

    with reason_col2:
        driver_reason_df = pd.DataFrame({
            "Cancellation Reason": driver_reasons,
            "Cancellation Count": driver_reason_counts
        })
        driver_reason_fig = px.pie(
            driver_reason_df,
            names="Cancellation Reason",
            values="Cancellation Count",
            title="Driver Cancellation Reasons"
        )
        driver_reason_fig.update_traces(
            textinfo="none",
            hovertemplate=(
                "%{label}<br>Count: %{value:,}<br>Share: %{percent}<extra></extra>"
            ),
            domain=dict(x=[0, 1], y=[0.22, 1])
        )
        driver_reason_fig.update_layout(
            title=dict(text="Driver Cancellation Reasons", x=0.5, xanchor="center"),
            height=520,
            margin=dict(t=60, b=35, l=10, r=10),
            showlegend=True,
            legend=dict(
                orientation="h",
                x=0.5,
                xanchor="center",
                y=0.10,
                yanchor="top",
                font=dict(size=11),
                itemsizing="constant",
                tracegroupgap=5
            )
        )
        with st.container(border=True, width="stretch"):
            st.plotly_chart(
                driver_reason_fig,
                width="stretch",
                config={"responsive": True}
            )
