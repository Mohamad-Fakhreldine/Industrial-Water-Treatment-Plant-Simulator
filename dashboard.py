
import streamlit as st
import importlib
import html
import main

st.set_page_config(
    page_title="Industrial Water Treatment Plant",
    page_icon="💧",
    layout="wide"
)


# --------------------------------------------------
# INDUSTRIAL SCADA THEME
# --------------------------------------------------

st.html("""
<style>

/* Main application */
.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #101820;
    color: #E2E8F0;
}

[data-testid="stHeader"] {
    background-color: #101820;
}

/* Headings */
h1, h2, h3 {
    color: #E2E8F0 !important;
    font-weight: 650 !important;
}

h1 {
    letter-spacing: -1px;
}

h2 {
    border-bottom: 1px solid #263746;
    padding-bottom: 8px;
    margin-top: 0.35rem !important;
    margin-bottom: 0.65rem !important;
}

h3 {
    color: #42D6C5 !important;
}

/* Regular text */
.stMarkdown, .stCaption {
    color: #CBD5E1;
}

/* Buttons */
.stButton > button {
    border-radius: 7px;
    border: 1px solid #334B5D;
    background-color: #1B2935;
    color: #E2E8F0;
    font-weight: 600;
    min-height: 42px;
    transition: 0.2s;
}

.stButton > button:hover {
    border-color: #42D6C5;
    color: #42D6C5;
}

/* Primary buttons */
.stButton > button[kind="primary"] {
    background-color: #087E8B;
    color: white;
    border: none;
}

.stButton > button[kind="primary"]:hover {
    background-color: #0A9BAA;
    color: white;
}

/* Compact, centered Plant Statistics */
[data-testid="stMetric"] {
    background-color: #1B2935;
    border: 1px solid #2B4050;
    padding: 10px 12px;
    border-radius: 8px;
    text-align: center;
    align-items: center;
}

/* Center metric titles */
[data-testid="stMetricLabel"] {
    color: #94A3B8;
    font-size: 11px;
    width: 100%;
    justify-content: center !important;
    text-align: center !important;
    align-items: center !important;
}

[data-testid="stMetricLabel"] > div {
    justify-content: center !important;
    width: 100%;
    text-align: center !important;
}

[data-testid="stMetricLabel"] label {
    width: 100%;
    text-align: center !important;
}

/* Center metric values */
[data-testid="stMetricValue"] {
    color: #42D6C5;
    font-size: 22px;
    width: 100%;
    justify-content: center !important;
    text-align: center !important;
    align-items: center !important;
}

/* Center metric value contents */
[data-testid="stMetricValue"] > div {
    width: 100%;
    text-align: center !important;
}

/* Input fields */
.stNumberInput input {
    background-color: #1B2935;
    color: #E2E8F0;
    border: 1px solid #334B5D;
}

/* Progress bars */
.stProgress > div > div > div {
    background-color: #42D6C5;
}

/* Horizontal dividers */
hr {
    border-color: #263746 !important;
    margin-top: 1.15rem !important;
    margin-bottom: 1.15rem !important;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 8px;
}

/* Equipment status */
.equipment-group {
    background-color: #172530;
    border: 1px solid #2B4050;
    border-radius: 9px;
    padding: 10px;
    min-height: 45px;
}

.equipment-items {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
}

.equipment-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 9px;
    background-color: #233442;
    border-radius: 5px;
    color: #CBD5E1;
    font-size: 11px;
    font-weight: 600;
}

.status-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    display: inline-block;
    flex-shrink: 0;
}

.dot-running {
    background-color: #22C55E;
    box-shadow: 0 0 6px #22C55E;
}

.dot-stopped {
    background-color: #64748B;
}

/* Treatment exhaustion circles */
.condition-card {
    background-color: #172530;
    border: 1px solid #2B4050;
    border-radius: 10px;
    padding: 14px 6px;
    text-align: center;
    min-height: 165px;
    box-sizing: border-box;
}

.condition-circle {
    width: 88px;
    height: 88px;
    border-radius: 50%;
    margin: 5px auto 10px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.condition-circle-inner {
    width: 69px;
    height: 69px;
    border-radius: 50%;
    background-color: #172530;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #42D6C5;
    font-size: 17px;
    font-weight: 750;
}

.condition-name {
    color: #E2E8F0;
    font-size: 13px;
    font-weight: 700;
    margin-bottom: 7px;
}

.condition-status {
    font-size: 11px;
    font-weight: 650;
}

.condition-normal {
    color: #22C55E;
}

.condition-warning {
    color: #FBBF24;
}

/* Water quality cards */
.sensor-card {
    background-color: #172530;
    border: 1px solid #2B4050;
    border-radius: 9px;
    padding: 12px;
    min-height: 80px;
    box-sizing: border-box;
}

.sensor-heading {
    color: #42D6C5;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 10px;
}

.sensor-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.sensor-reading {
    background-color: #223341;
    border-radius: 6px;
    padding: 6px 9px;
    min-width: 90px;
    flex: 1;
}

.sensor-label {
    color: #94A3B8;
    font-size: 10px;
    margin-bottom: 3px;
}

.sensor-value {
    color: #E2E8F0;
    font-size: 13px;
    font-weight: 700;
}

/* Main spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #141F29;
}

/* Control labels */
.control-label {
    color: #42D6C5;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.8px;
    margin-bottom: 6px;
}

</style>
""")


# --------------------------------------------------
# PLANT CONTROLLER
# --------------------------------------------------

controller = main.get_plant_controller()

if "confirm_reset" not in st.session_state:
    st.session_state.confirm_reset = False


# --------------------------------------------------
# PLANT OVERVIEW
# --------------------------------------------------

st.title("💧 Industrial Water Treatment Plant")
st.subheader("Monitoring Dashboard")


# --------------------------------------------------
# PLANT CONTROLS
# --------------------------------------------------

control_col1, control_col2, control_col3 = st.columns(
    [1, 1, 1],
    vertical_alignment="bottom"
)

with control_col1:

    st.markdown(
        '<div class="control-label">NUMBER OF BATCHES</div>',
        unsafe_allow_html=True
    )

    batch_count = st.number_input(
        "Number of batches",
        min_value=1,
        value=1,
        step=1,
        label_visibility="collapsed"
    )

with control_col2:

    st.markdown(
        '<div class="control-label">PLANT OPERATION</div>',
        unsafe_allow_html=True
    )

    enough_water = (
        controller.raw_water_tank.current_volume >= 1000
    )

    start_button = st.button(
        "▶  START PLANT",
        type="primary",
        use_container_width=True,
        disabled=not enough_water
    )

with control_col3:

    st.markdown(
        '<div class="control-label">SYSTEM</div>',
        unsafe_allow_html=True
    )

    if st.button(
        "⟲  RESET PLANT",
        use_container_width=True
    ):
        st.session_state.confirm_reset = True


if not enough_water:
    st.warning(
        "Insufficient raw water. At least 1,000 L is required to start the plant."
    )


# --------------------------------------------------
# RESET CONFIRMATION
# --------------------------------------------------

if st.session_state.confirm_reset:

    st.warning(
        "Are you sure? All plant data and equipment states will be reset."
    )

    confirm_col1, confirm_col2 = st.columns(2)

    with confirm_col1:

        if st.button(
            "CONFIRM RESET",
            type="primary",
            use_container_width=True
        ):

            importlib.reload(main)
            controller = main.get_plant_controller()

            st.session_state.confirm_reset = False

            st.success(
                "Plant successfully restored to its initial state!"
            )

            st.rerun()

    with confirm_col2:

        if st.button(
            "CANCEL",
            use_container_width=True
        ):

            st.session_state.confirm_reset = False
            st.rerun()

# --------------------------------------------------
# PLANT STATISTICS
# --------------------------------------------------

st.divider()
st.header("Plant Statistics")

st.html("""
<style>
/* Center all three statistic cards */
[data-testid="stMetric"] {
    background-color: #1B2935;
    border: 1px solid #2B4050;
    border-radius: 8px;
    padding: 12px;
    text-align: center !important;
}

/* Center the metric label */
[data-testid="stMetricLabel"] {
    display: flex !important;
    justify-content: center !important;
    width: 100% !important;
    text-align: center !important;
}

[data-testid="stMetricLabel"] > div {
    width: 100% !important;
    justify-content: center !important;
}

[data-testid="stMetricLabel"] p {
    width: 100% !important;
    text-align: center !important;
    margin: 0 !important;
}

/* Center the metric value */
[data-testid="stMetricValue"] {
    display: flex !important;
    justify-content: center !important;
    width: 100% !important;
    text-align: center !important;
}

[data-testid="stMetricValue"] > div {
    width: 100% !important;
    text-align: center !important;
    justify-content: center !important;
}
</style>
""")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Plant Status",
    "RUNNING" if controller.is_running else "STOPPED"
)

col2.metric(
    "Batches Processed",
    controller.total_batches_processed
)

col3.metric(
    "Clean Water Stored",
    f"{controller.clean_water_tank.current_volume:.1f} L"
)


# --------------------------------------------------
# EQUIPMENT STATUS
# --------------------------------------------------

st.divider()
st.header("Equipment Status")

equipment_col1, equipment_col2 = st.columns(2)

with equipment_col1:
    st.caption("PUMPS")
    pump_status_placeholder = st.empty()

with equipment_col2:
    st.caption("TREATMENT UNITS")
    unit_status_placeholder = st.empty()


# --------------------------------------------------
# TANK MONITORING
# --------------------------------------------------

st.divider()
st.header("Tank Monitoring")

tanks = {
    "Raw Water Tank": controller.raw_water_tank,
    "Sediment Input Tank": controller.tanks["sediment_input"],
    "Sediment Output Tank": controller.tanks["sediment_output"],
    "Sediment Buffer Tank": controller.tanks["sediment_buffer"],
    "Carbon Input Tank": controller.tanks["carbon_input"],
    "Carbon Output Tank": controller.tanks["carbon_output"],
    "Carbon Buffer Tank": controller.tanks["carbon_buffer"],
    "RO Input Tank": controller.tanks["ro_input"],
    "RO Output Tank": controller.tanks["ro_output"],
    "Clean Water Tank": controller.clean_water_tank
}

tank_columns = st.columns(2)
tank_placeholders = {}

for index, (name, tank) in enumerate(tanks.items()):

    with tank_columns[index % 2]:

        st.write(f"**{name}**")

        volume_placeholder = st.empty()
        bar_placeholder = st.empty()

        tank_placeholders[name] = (
            volume_placeholder,
            bar_placeholder
        )


# --------------------------------------------------
# TREATMENT UNIT CONDITION
# --------------------------------------------------

st.divider()
st.header("Treatment Unit Condition")

condition_columns = st.columns(3)
condition_placeholders = {}

for index, unit in enumerate(controller.treatment_units):

    with condition_columns[index]:

        placeholder = st.empty()
        condition_placeholders[unit.name] = placeholder


# --------------------------------------------------
# WATER QUALITY MONITORING
# --------------------------------------------------

st.divider()
st.header("Water Quality Monitoring")

sensor_pairs = []

for unit in controller.treatment_units:

    input_sensor = unit.input_sensor
    output_sensor = unit.output_sensor

    sensor_pairs.append(
        (input_sensor, output_sensor)
    )

sensor_placeholders = {}

for input_sensor, output_sensor in sensor_pairs:

    input_col, output_col = st.columns(2)

    with input_col:
        sensor_placeholders[input_sensor.name] = st.empty()

    with output_col:
        sensor_placeholders[output_sensor.name] = st.empty()


# --------------------------------------------------
# DASHBOARD REFRESH FUNCTION
# --------------------------------------------------

def refresh_dashboard():

    # ----------------------------------------------
    # TANK VOLUMES
    # ----------------------------------------------

    for name, tank in tanks.items():

        volume_placeholder, bar_placeholder = (
            tank_placeholders[name]
        )

        percentage = (
            tank.current_volume / tank.capacity
            if tank.capacity > 0 else 0
        )

        volume_placeholder.write(
            f"{tank.current_volume:.1f} / {tank.capacity} L"
        )

        bar_placeholder.progress(
            max(0.0, min(percentage, 1.0)),
            text=f"{percentage * 100:.1f}% capacity"
        )


    # ----------------------------------------------
    # PUMP STATUS
    # ----------------------------------------------

    pump_items = []

    for name, pump in controller.pumps.items():

        running = pump.is_running

        status_class = (
            "dot-running" if running else "dot-stopped"
        )

        status_text = (
            "RUNNING" if running else "STOPPED"
        )

        pump_items.append(
            f"""
            <span class="equipment-pill">
                <span class="status-dot {status_class}"></span>
                {html.escape(name.replace("_", " ").title())}
                · {status_text}
            </span>
            """
        )

    with pump_status_placeholder.container():

        st.html(f"""
            <div class="equipment-group">
                <div class="equipment-items">
                    {"".join(pump_items)}
                </div>
            </div>
        """)


    # ----------------------------------------------
    # TREATMENT UNIT STATUS
    # ----------------------------------------------

    unit_items = []

    for unit in controller.treatment_units:

        running = unit.is_running

        status_class = (
            "dot-running" if running else "dot-stopped"
        )

        status_text = (
            "RUNNING" if running else "STOPPED"
        )

        unit_items.append(
            f"""
            <span class="equipment-pill">
                <span class="status-dot {status_class}"></span>
                {html.escape(unit.name)}
                · {status_text}
            </span>
            """
        )

    with unit_status_placeholder.container():

        st.html(f"""
            <div class="equipment-group">
                <div class="equipment-items">
                    {"".join(unit_items)}
                </div>
            </div>
        """)


    # ----------------------------------------------
    # TREATMENT UNIT EXHAUSTION
    # ----------------------------------------------

    for unit in controller.treatment_units:

        exhaustion_percentage = (
            unit.exhaustion / unit.exhaustion_limit * 100
            if unit.exhaustion_limit > 0 else 0
        )

        exhaustion_percentage = max(
            0.0,
            min(exhaustion_percentage, 100.0)
        )

        circle_color = (
            "#FBBF24"
            if unit.needs_cleaning()
            else "#42D6C5"
        )

        status_class = (
            "condition-warning"
            if unit.needs_cleaning()
            else "condition-normal"
        )

        status_text = (
            "Cleaning required"
            if unit.needs_cleaning()
            else "No cleaning required"
        )

        with condition_placeholders[unit.name].container():

            st.html(f"""
                <div class="condition-card">

                    <div class="condition-name">
                        {html.escape(unit.name)}
                    </div>

                    <div class="condition-circle"
                         style="background: conic-gradient(
                             {circle_color} {exhaustion_percentage}%,
                             #334155 {exhaustion_percentage}% 100%
                         );">

                        <div class="condition-circle-inner">
                            {exhaustion_percentage:.1f}%
                        </div>

                    </div>

                    <div class="condition-status {status_class}">
                        {status_text}
                    </div>

                </div>
            """)


    # ----------------------------------------------
    # WATER QUALITY READINGS
    # ----------------------------------------------

    for input_sensor, output_sensor in sensor_pairs:

        for sensor in (input_sensor, output_sensor):

            with sensor_placeholders[sensor.name].container():

                if sensor.last_readings is None:

                    st.html(f"""
                        <div class="sensor-card">
                            <div class="sensor-heading">
                                {html.escape(sensor.name)}
                            </div>
                            <span style="color:#94A3B8;font-size:11px;">
                                No inspection readings available yet.
                            </span>
                        </div>
                    """)

                    continue

                readings_html = []

                for parameter, value in sensor.last_readings.items():

                    readings_html.append(
                        f"""
                        <div class="sensor-reading">
                            <div class="sensor-label">
                                {html.escape(str(parameter).replace("_", " ").title())}
                            </div>
                            <div class="sensor-value">
                                {html.escape(str(value))}
                            </div>
                        </div>
                        """
                    )

                st.html(f"""
                    <div class="sensor-card">

                        <div class="sensor-heading">
                            {html.escape(sensor.name)}
                        </div>

                        <div class="sensor-grid">
                            {"".join(readings_html)}
                        </div>

                    </div>
                """)


# --------------------------------------------------
# INITIAL DASHBOARD REFRESH
# --------------------------------------------------

refresh_dashboard()


# --------------------------------------------------
# PLANT OPERATION
# --------------------------------------------------

if start_button:

    if controller.is_running:

        st.warning("The plant is already running.")

    else:

        try:

            progress = st.progress(0)
            batch_status = st.empty()

            for batch in range(batch_count):

                batch_status.write(
                    f"Processing batch {batch + 1}/{batch_count}..."
                )

                controller.run_plant(
                    on_update=refresh_dashboard,
                    delay=0.075,
                    steps=40
                )

                progress.progress(
                    (batch + 1) / batch_count
                )

            st.success(
                f"Successfully processed {batch_count} batches!"
            )

            st.rerun()

        except Exception as error:

            st.error(
                f"Plant operation failed: {error}"
            )


# --------------------------------------------------
# ALERTS AND FAULTS
# --------------------------------------------------

st.divider()
st.header("Alerts & Faults")

alerts = []

for name, tank in tanks.items():

    if tank.current_volume > tank.capacity:
        alerts.append(
            f"{name}: Capacity exceeded"
        )

    if tank.current_volume < 0:
        alerts.append(
            f"{name}: Negative water volume"
        )

for pump in controller.pumps.values():

    if pump.is_running and not controller.is_running:

        alerts.append(
            f"{pump.name}: Pump running while plant is stopped"
        )

for unit in controller.treatment_units:

    if unit.needs_cleaning():

        alerts.append(
            f"{unit.name}: Cleaning required"
        )

if alerts:

    for alert in alerts:
        st.warning(alert)

else:

    st.success(
        "No dashboard-detected alerts."
    )

st.caption(
    "Alerts are based on currently available simulator state. "
    "They are not a replacement for the simulator's fault-testing framework."
)
