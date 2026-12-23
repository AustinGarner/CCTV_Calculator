
import streamlit as st

# =========================================================
# CCTV STORAGE CALCULATOR
# =========================================================

st.set_page_config(
    page_title="CCTV Storage Calculator",
    page_icon="📹",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>

/* Main application text */
.stApp,
.stApp p,
.stApp label,
.stApp span,
.stApp div,
.stApp li {
    color: #000000;
    font-weight: 600;
}

/* General font */
html, body, [class*="css"] {
    font-size: 17px !important;
    font-weight: 600 !important;
}

/* Main headings */
.main-title {
    font-size: 36px !important;
    font-weight: 900 !important;
    color: #000000 !important;
}

.subtitle {
    color: #000000 !important;
    font-size: 18px !important;
    font-weight: 600 !important;
}

/* Section headings */
.section-title {
    color: #000000 !important;
    font-size: 25px !important;
    font-weight: 900 !important;
}

/* All Streamlit headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #000000 !important;
    font-weight: 900 !important;
}

/* Input labels */
.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stRadio label,
.stCheckbox label,
.stMultiSelect label,
.stSlider label {
    color: #000000 !important;
    font-size: 18px !important;
    font-weight: 800 !important;
}

/* Input text */
.stNumberInput input,
.stTextInput input,
.stSelectbox div,
.stTextArea textarea {
    color: #000000 !important;
    font-size: 18px !important;
    font-weight: 700 !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    font-size: 17px !important;
    font-weight: 800 !important;
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #000000 !important;
    font-size: 17px !important;
    font-weight: 800 !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #000000 !important;
    font-size: 27px !important;
    font-weight: 900 !important;
}

/* Camera group information */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #000000 !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

/* Information and success boxes */
.stAlert,
.stAlert p {
    color: #000000 !important;
    font-size: 17px !important;
    font-weight: 700 !important;
}

/* Main background */
.stApp {
    background: #F4F7FB;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #FFFFFF !important;
}

[data-testid="stSidebar"] * {
    color: #000000 !important;
    font-weight: 700 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    padding: 18px;
    border-radius: 12px;
}

/* Buttons */
div.stButton > button[kind="primary"] {
    background: #2563EB;
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
    font-weight: 800 !important;
}

div.stButton > button {
    border-radius: 8px;
}

/* Tables */
.stDataFrame {
    font-size: 17px !important;
    font-weight: 700 !important;
}



/* INPUT FIELDS - BLACK BACKGROUND, WHITE TEXT */

.stApp input,
.stApp textarea,
.stApp [data-baseweb="select"] > div {
    background-color: #000000 !important;
    color: #FFFFFF !important;
    border-color: #64748B !important;
    font-weight: 700 !important;
}

/* DROPDOWN SELECTED VALUE */

.stApp [data-baseweb="select"] *,
.stApp [data-baseweb="select"] input {
    color: #FFFFFF !important;
}

/* DROPDOWN MENU */

[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="select"] ul {
    background-color: #000000 !important;
    color: #FFFFFF !important;
}

/* DROPDOWN OPTIONS */

[data-baseweb="menu"] li,
[data-baseweb="menu"] li div,
[data-baseweb="menu"] li span {
    background-color: #000000 !important;
    color: #FFFFFF !important;
    font-size: 17px !important;
    font-weight: 700 !important;
}

/* DROPDOWN HOVER */

[data-baseweb="menu"] li:hover {
    background-color: #333333 !important;
    color: #FFFFFF !important;
}

/* DROPDOWN ARROW */

[data-baseweb="select"] svg {
    fill: #FFFFFF !important;
}

/* NUMBER INPUT CONTROLS */

.stNumberInput button {
    background-color: #222222 !important;
    color: #FFFFFF !important;
    border-color: #64748B !important;
}



/* RESET ALL CALCULATIONS BUTTON */

[data-testid="stSidebar"] div.stButton > button {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 2px solid #2563EB !important;
    border-radius: 8px !important;
    font-size: 16px !important;
    font-weight: 800 !important;
    transition: all 0.2s ease-in-out !important;
}

/* RESET BUTTON HOVER */

[data-testid="stSidebar"] div.stButton > button:hover {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: 2px solid #2563EB !important;
}

/* RESET BUTTON TEXT AND ICON */

[data-testid="stSidebar"] div.stButton > button p,
[data-testid="stSidebar"] div.stButton > button span {
    color: inherit !important;
    font-weight: 800 !important;
}



/* MOBILE RESPONSIVE DESIGN */

@media screen and (max-width: 768px) {

    /* Main title */
    .main-title {
        font-size: 27px !important;
    }

    .subtitle {
        font-size: 16px !important;
    }

    /* Section headings */
    .section-title {
        font-size: 22px !important;
    }

    /* General text */
    .stApp p,
    .stApp label {
        font-size: 16px !important;
    }

    /* Metric values */
    [data-testid="stMetricValue"] {
        font-size: 22px !important;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        padding: 12px !important;
    }

    /* Buttons */
    .stButton button,
    .stFormSubmitButton button {
        min-height: 48px !important;
        font-size: 16px !important;
        width: 100% !important;
    }

    /* Input fields */
    .stNumberInput input,
    .stSelectbox div {
        min-height: 45px !important;
        font-size: 17px !important;
    }

    /* Camera group containers */
    [data-testid="stVerticalBlockBorderWrapper"] {
        padding: 10px !important;
    }

}

/* SMALL PHONE SCREENS */

@media screen and (max-width: 480px) {

    .main-title {
        font-size: 24px !important;
    }

    [data-testid="stMetricValue"] {
        font-size: 19px !important;
    }

    .stApp {
        padding-left: 0 !important;
        padding-right: 0 !important;
    }

}



/* CALCULATE BUTTON APPEARANCE */

.stFormSubmitButton button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    font-size: 19px !important;
    font-weight: 900 !important;
    min-height: 55px !important;
    border-radius: 10px !important;
    border: 2px solid #1D4ED8 !important;
}

/* CALCULATE BUTTON HOVER */

.stFormSubmitButton button:hover {
    background-color: #1D4ED8 !important;
    color: #FFFFFF !important;
    border-color: #1E40AF !important;
}

# -------- Added 12/22/2026 -------
/* HIDE GITHUB AND STREAMLIT TOP-RIGHT MENU */

#MainMenu {
    visibility: hidden !important;
}

/* Hide Streamlit header toolbar */
header[data-testid="stHeader"] {
    visibility: hidden !important;
    height: 0 !important;
}

/* Hide top-right toolbar actions */
[data-testid="stToolbar"] {
    visibility: hidden !important;
}

/* Hide Deploy button */
[data-testid="stAppDeployButton"] {
    display: none !important;
}

/* Hide footer */
footer {
    visibility: hidden !important;
}

/* Hide GitHub link and toolbar links */
a[href*="github.com"] {
    display: none !important;
}


</style>
""", unsafe_allow_html=True)



# ---------------- CAMERA DATABASE ----------------

IP_CAMERA_MODELS = {
    "March Networks EL2": {
    "5 FPS": {
        "fps": 5,
        "storage_gb": 0.200,
        "baseline_hours": 1,
        "bandwidth": 0.455
    },
    "15 FPS": {
        "fps": 15,
        "storage_gb": 0.3625,
        "baseline_hours": 1,
        "bandwidth": 0.825
    }
},

    "March Networks EL5": {
        "5 FPS": {
            "fps": 5,
            "storage_gb": 1.1,
            "baseline_hours": 1,
            "bandwidth": 2.5
        },
        "15 FPS": {
            "fps": 15,
            "storage_gb": 1.5,
            "baseline_hours": 1,
            "bandwidth": 3.5
        }
    }
}

ANALOG_PRESETS = {
    "1 FPS - 4 CIF": {
        "storage": 11.3,
        "hours": 12,
        "retention": 15
    },
    "2 FPS - 4 CIF": {
        "storage": 15.1,
        "hours": 12,
        "retention": 15
    },
    "3 FPS - 4 CIF": {
        "storage": 20.4,
        "hours": 12,
        "retention": 15
    },
    "4 FPS - 4 CIF": {
        "storage": 27.5,
        "hours": 12,
        "retention": 15
    },
    "5 FPS - 4 CIF": {
        "storage": 37.2,
        "hours": 12,
        "retention": 15
    }
}


# ---------------- CALCULATION FUNCTIONS ----------------

def format_storage(gb):
    if gb >= 1024:
        return f"{gb / 1024:,.2f} TB"
    elif gb < 1:
        return f"{gb * 1000:,.1f} MB"
    return f"{gb:,.2f} GB"


def storage_required(
    cameras,
    hours_per_day,
    retention_days,
    baseline_hours,
    baseline_storage_gb
):
    return (
        cameras
        * hours_per_day
        / baseline_hours
        * retention_days
        * baseline_storage_gb
    )


def calculate_ip(group):
    settings = IP_CAMERA_MODELS[
        group["model"]
    ][group["fps"]]

    storage = storage_required(
        cameras=group["cameras"],
        hours_per_day=group["hours"],
        retention_days=group["retention"],
        baseline_hours=settings["baseline_hours"],
        baseline_storage_gb=settings["storage_gb"]
    )

    bandwidth = settings["bandwidth"] * group["cameras"]

    return storage, bandwidth


def calculate_analog(group):
    preset = ANALOG_PRESETS[group["quality"]]

    storage = (
        group["cameras"]
        * group["hours"]
        / preset["hours"]
        * group["retention"]
        / preset["retention"]
        * preset["storage"]
    )

    return storage


# ---------------- SESSION STATE ----------------

if "ip_groups" not in st.session_state:
    st.session_state.ip_groups = []

if "analog_groups" not in st.session_state:
    st.session_state.analog_groups = []


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 📹 CCTV PLANNER")
    st.caption("Storage & Bandwidth Calculator")

    st.divider()

    mode = st.radio(
        "CALCULATOR MODE",
        [
            "IP Cameras",
            "Analog Cameras",
            "Both"
        ],
        index=2
    )

    st.divider()

    st.markdown("### Project Tools")

    if st.button(
        "🔄 Reset All Calculations",
        use_container_width=True
    ):
        st.session_state.ip_groups = []
        st.session_state.analog_groups = []
        st.rerun()

    st.divider()

    st.caption("CCTV Storage Calculator")
    st.caption("Local Application • v1.0")


# ---------------- PAGE HEADER ----------------

st.markdown(
    '<div class="main-title">CCTV Storage Calculator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Calculate storage capacity and bandwidth requirements '
    'for your camera installations.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------- TOTAL CALCULATIONS ----------------

ip_storage = 0
ip_bandwidth = 0
analog_storage = 0

for group in st.session_state.ip_groups:
    storage, bandwidth = calculate_ip(group)
    ip_storage += storage
    ip_bandwidth += bandwidth

for group in st.session_state.analog_groups:
    analog_storage += calculate_analog(group)

total_storage = ip_storage + analog_storage


# ---------------- DASHBOARD METRICS ----------------

metric1, metric2, metric3, metric4 = st.columns(4)

with metric1:
    st.metric(
        "TOTAL STORAGE",
        format_storage(total_storage)
    )

with metric2:
    st.metric(
        "IP STORAGE",
        format_storage(ip_storage)
    )

with metric3:
    st.metric(
        "ANALOG STORAGE",
        format_storage(analog_storage)
    )

with metric4:
    st.metric(
        "IP BANDWIDTH",
        f"{ip_bandwidth:,.3f} Mbps"
    )

st.divider()


# =========================================================
# IP CAMERA CALCULATOR
# =========================================================

if mode in ["IP Cameras", "Both"]:

    st.markdown(
        '<div class="section-title">🌐 IP Camera Calculator</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Configure IP camera groups, frame rates, "
        "recording schedules and retention."
    )

    with st.container(border=True):

        st.markdown("### Add IP Camera Group")

        with st.form("ip_camera_form"):

            col1, col2 = st.columns(2)

            with col1:
                model = st.selectbox(
                    "Camera Model",
                    list(IP_CAMERA_MODELS.keys())
                )

                fps = st.selectbox(
                    "Frame Rate",
                    list(IP_CAMERA_MODELS[model].keys())
                )

                cameras = st.number_input(
                    "Number of Cameras",
                    min_value=1,
                    max_value=10000,
                    value=1,
                    step=1
                )

            with col2:
                hours = st.number_input(
                    "Recording Hours Per Day",
                    min_value=0.1,
                    max_value=24.0,
                    value=24.0,
                    step=0.5
                )

                retention = st.number_input(
                    "Retention Days",
                    min_value=0.1,
                    max_value=3650.0,
                    value=30.0,
                    step=1.0
                )

                settings = IP_CAMERA_MODELS[model][fps]

                st.info(
                    f"Baseline storage: "
                    f"{settings['storage_gb']} GB/hour/camera"
                    f"\n\nBandwidth: {settings['bandwidth']} Mbps/camera"
                )

            submitted = st.form_submit_button(
    "🧮 CALCULATE IP STORAGE",
    type="primary",
    use_container_width=True
)

            if submitted:
                st.session_state.ip_groups.append({
                    "model": model,
                    "fps": fps,
                    "cameras": int(cameras),
                    "hours": float(hours),
                    "retention": float(retention)
                })

                st.rerun()

    # IP GROUP LIST

    if st.session_state.ip_groups:

        st.markdown("### Configured IP Camera Groups")

        for i, group in enumerate(
            st.session_state.ip_groups
        ):

            storage, bandwidth = calculate_ip(group)

            with st.container(border=True):

                col1, col2, col3 = st.columns([3, 2, 1])

                with col1:
                    st.markdown(
                        f"**IP Camera Group {i + 1}**"
                    )
                    st.write(group["model"])
                    st.caption(
                        f"{group['cameras']} cameras • "
                        f"{group['fps']} • "
                        f"{group['hours']} recording hours/day • "
                        f"{group['retention']} retention days"
                    )

                with col2:
                    st.metric(
                        "Storage Required",
                        format_storage(storage)
                    )
                    st.caption(
                        f"Bandwidth: {bandwidth:.3f} Mbps"
                    )

                with col3:
                    st.write("")
                    if st.button(
                        "🗑️ Remove",
                        key=f"remove_ip_{i}"
                    ):
                        st.session_state.ip_groups.pop(i)
                        st.rerun()

    else:
        st.info("No IP camera groups have been added yet.")

    st.divider()


# =========================================================
# ANALOG CAMERA CALCULATOR
# =========================================================

if mode in ["Analog Cameras", "Both"]:

    st.markdown(
        '<div class="section-title">📷 Analog Camera Calculator</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Configure analog camera groups using "
        "the predefined 4 CIF quality presets."
    )

    with st.container(border=True):

        st.markdown("### Add Analog Camera Group")

        with st.form("analog_camera_form"):

            col1, col2 = st.columns(2)

            with col1:
                quality = st.selectbox(
                    "Camera Quality / FPS",
                    list(ANALOG_PRESETS.keys())
                )

                cameras = st.number_input(
                    "Number of Cameras",
                    min_value=1,
                    max_value=10000,
                    value=1,
                    step=1,
                    key="analog_cameras"
                )

            with col2:
                hours = st.number_input(
                    "Recording Hours Per Day",
                    min_value=0.1,
                    max_value=24.0,
                    value=24.0,
                    step=0.5,
                    key="analog_hours"
                )

                retention = st.number_input(
                    "Retention Days",
                    min_value=0.1,
                    max_value=3650.0,
                    value=30.0,
                    step=1.0,
                    key="analog_retention"
                )

                preset = ANALOG_PRESETS[quality]

                st.info(
                    f"Baseline: {preset['storage']} GB "
                    f"per camera at "
                    f"{preset['hours']} hours/day "
                    f"for {preset['retention']} days."
                )

            submitted = st.form_submit_button(
    "🧮 CALCULATE ANALOG STORAGE",
    type="primary",
    use_container_width=True
)
            if submitted:
                st.session_state.analog_groups.append({
                    "quality": quality,
                    "cameras": int(cameras),
                    "hours": float(hours),
                    "retention": float(retention)
                })

                st.rerun()

    # ANALOG GROUP LIST

    if st.session_state.analog_groups:

        st.markdown("### Configured Analog Camera Groups")

        for i, group in enumerate(
            st.session_state.analog_groups
        ):

            storage = calculate_analog(group)

            with st.container(border=True):

                col1, col2, col3 = st.columns([3, 2, 1])

                with col1:
                    st.markdown(
                        f"**Analog Camera Group {i + 1}**"
                    )
                    st.write(group["quality"])
                    st.caption(
                        f"{group['cameras']} cameras • "
                        f"{group['hours']} recording hours/day • "
                        f"{group['retention']} retention days"
                    )

                with col2:
                    st.metric(
                        "Storage Required",
                        format_storage(storage)
                    )

                with col3:
                    st.write("")
                    if st.button(
                        "🗑️ Remove",
                        key=f"remove_analog_{i}"
                    ):
                        st.session_state.analog_groups.pop(i)
                        st.rerun()

    else:
        st.info("No analog camera groups have been added yet.")

    st.divider()


# =========================================================
# FINAL PROJECT SUMMARY
# =========================================================

st.markdown(
    '<div class="section-title">📊 Final Storage Summary</div>',
    unsafe_allow_html=True
)

st.caption(
    "Combined storage and bandwidth requirements "
    "for all configured camera groups."
)

with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Storage Breakdown")

        st.write("IP Camera Storage")
        st.progress(
            ip_storage / total_storage
            if total_storage > 0 else 0
        )
        st.write(format_storage(ip_storage))

        st.write("Analog Camera Storage")
        st.progress(
            analog_storage / total_storage
            if total_storage > 0 else 0
        )
        st.write(format_storage(analog_storage))

    with col2:
        st.markdown("### Project Totals")

        st.metric(
            "TOTAL STORAGE REQUIRED",
            format_storage(total_storage)
        )

        st.metric(
            "TOTAL IP BANDWIDTH",
            f"{ip_bandwidth:,.3f} Mbps"
        )

        st.metric(
            "TOTAL CAMERA COUNT",
            sum(g["cameras"] for g in st.session_state.ip_groups)
            + sum(g["cameras"] for g in st.session_state.analog_groups)
        )

    st.divider()

    st.success(
        f"Total recommended calculated storage: "
        f"{format_storage(total_storage)}"
    )

    st.caption(
        "Calculated capacity is the mathematical recording "
        "requirement. Additional capacity for RAID, filesystem "
        "overhead, bitrate variation and operational headroom "
        "should be considered separately."
    )

# ---------------- FOOTER ----------------

st.markdown("---")
st.caption(
    "CCTV Storage Calculator • Local Edition • "
    "Storage values based on configured camera presets."
)
