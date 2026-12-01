import html 
import re
import os
import streamlit as st
import pandas as pd
import lab_rules as rules
from pathlib import Path
from datetime import datetime
from urllib.parse import quote_plus


# =========================================================
# FEROSLAB — APPLICATION
# =========================================================

st.set_page_config(
    page_title="FerosLab | Your Health, Made Clear",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).parent
MASCOT_PATH = BASE_DIR / "dr_lens.png"

# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "language": "English",
    "results": [],
    "patient_name": "",
    "patient_age": 0,
    "patient_sex": "na",
    "nav_page": "Home",
    "city": "",
    "dr_fero_messages": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =========================================================
# LANGUAGE
# =========================================================

EN = st.session_state.language == "English"


def tr(en, ar):
    return en if EN else ar


def _box(kind, body):
    st.markdown(
        f'<div class="notice notice-{kind}">{html.escape(str(body))}</div>',
        unsafe_allow_html=True
    )


def info_box(body):
    _box("info", body)


def warning_box(body):
    _box("warning", body)


def error_box(body):
    _box("error", body)


def success_box(body):
    _box("success", body)


# =========================================================
# DESIGN — AUTOMATIC LIGHT / DARK MODE
# =========================================================

st.markdown("""
<style>

:root {
    color-scheme: light dark;
    --page-bg: #E8F3F1;
    --surface: #FFFFFF;
    --surface-soft: #F4FAF8;
    --surface-hover: #EAF5F2;
    --text-main: #183C40;
    --text-heading: #073B40;
    --text-muted: #55716E;
    --border: #D6E7E3;
    --input-border: #B8CBC7;
    --primary: #0F766E;
    --primary-hover: #0B5F58;
    --primary-text: #FFFFFF;
    --sidebar-top: #073B40;
    --sidebar-bottom: #0D6664;
    --hero-top: #073B40;
    --hero-bottom: #117F78;
    --shadow: 0 5px 18px rgba(10,60,60,.08);
    --success-bg: #E6F6EE;
    --success-border: #16845B;
    --success-text: #145C40;
    --warning-bg: #FFF7E0;
    --warning-border: #B7791F;
    --warning-text: #714A0C;
    --error-bg: #FDECEA;
    --error-border: #B42318;
    --error-text: #8A1B12;
    --info-bg: #EAF5F4;
    --info-border: #0F766E;
    --info-text: #183C40;
}

@media (prefers-color-scheme: dark) {
    :root {
        color-scheme: dark;
        --page-bg: #101D20;
        --surface: #1B2B2E;
        --surface-soft: #223639;
        --surface-hover: #294346;
        --text-main: #E3F1EF;
        --text-heading: #BDE8DF;
        --text-muted: #B0C7C3;
        --border: #365154;
        --input-border: #52716F;
        --primary: #2BB5A5;
        --primary-hover: #36C6B4;
        --primary-text: #062C2A;
        --sidebar-top: #071F23;
        --sidebar-bottom: #0B4242;
        --hero-top: #092D32;
        --hero-bottom: #126B67;
        --shadow: 0 5px 20px rgba(0,0,0,.24);
        --success-bg: #173B30;
        --success-border: #39A979;
        --success-text: #C7F2DB;
        --warning-bg: #3B321D;
        --warning-border: #D4A64A;
        --warning-text: #FFE7AE;
        --error-bg: #411F20;
        --error-border: #E16A62;
        --error-text: #FFD1CD;
        --info-bg: #1D3839;
        --info-border: #37B5A6;
        --info-text: #D2F2ED;
    }
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {
    background: var(--page-bg) !important;
    color: var(--text-main) !important;
}

[data-testid="stMain"] {
    background: var(--page-bg) !important;
}

[data-testid="stMain"] p,
[data-testid="stMain"] li,
[data-testid="stMain"] label,
[data-testid="stMain"] .stMarkdown,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] {
    color: var(--text-main);
}

[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4 {
    color: var(--text-heading);
}

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: var(--text-muted) !important;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        var(--sidebar-top),
        var(--sidebar-bottom)
    ) !important;
    border-right: 1px solid var(--border);
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 12px;
    border-radius: 10px;
    border: 1px solid transparent;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(255,255,255,.12);
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: rgba(255,255,255,.20);
    border-color: rgba(255,255,255,.55);
    font-weight: 700;
}

section[data-testid="stSidebar"] [data-baseweb="radio"] > div:first-child {
    border-color: #CFEDE8 !important;
}

.hero {
    background: linear-gradient(
        120deg,
        var(--hero-top),
        var(--hero-bottom)
    );
    border-radius: 25px;
    padding: 38px;
    color: #FFFFFF;
    margin-bottom: 22px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 38px;
    font-weight: 800;
    line-height: 1.2;
}

.hero p {
    color: #D7EEEE !important;
    font-size: 16px;
    line-height: 1.7;
}

.eyebrow {
    color: #B7E6DC !important;
    font-size: 12px;
    letter-spacing: 2px;
    font-weight: 800;
}

.section-title {
    color: var(--text-heading) !important;
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 8px;
}

.card {
    background: var(--surface) !important;
    color: var(--text-main) !important;
    border: 1px solid var(--border);
    padding: 22px;
    border-radius: 18px;
    box-shadow: var(--shadow);
    margin-bottom: 15px;
}

.home-step-card {
    height: 155px;
    min-height: 155px;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
}

.card strong {
    color: var(--text-heading) !important;
}

.card p,
.card .muted {
    color: var(--text-muted) !important;
}

.metric {
    color: var(--primary) !important;
    font-size: 28px;
    font-weight: 800;
}

.muted {
    color: var(--text-muted) !important;
    font-size: 14px;
}

div[data-testid="stForm"] {
    background: var(--surface) !important;
    color: var(--text-main) !important;
    padding: 22px;
    border: 1px solid var(--border);
    border-radius: 18px;
}

div[data-testid="stExpander"] {
    background: var(--surface) !important;
    border-radius: 12px;
    border: 1px solid var(--border);
}

div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary * {
    color: var(--text-heading) !important;
}

div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background: var(--surface) !important;
    color: var(--text-main) !important;
}

div[data-testid="stExpander"] p,
div[data-testid="stExpander"] li {
    color: var(--text-main) !important;
}

[data-testid="stMetric"] {
    background: var(--surface) !important;
    padding: 18px;
    border-radius: 16px;
    border: 1px solid var(--border);
}

[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"] * {
    color: var(--text-main) !important;
}

div.stButton > button,
div.stDownloadButton > button,
div[data-testid="stFormSubmitButton"] button {
    border-radius: 12px;
    min-height: 44px;
    font-weight: 700;
}

button[kind="primary"],
button[kind="primaryFormSubmit"],
button[data-testid="stBaseButton-primary"],
button[data-testid="stBaseButton-primaryFormSubmit"] {
    background: var(--primary) !important;
    border: 1px solid var(--primary) !important;
    color: var(--primary-text) !important;
}

button[kind="primary"] *,
button[kind="primaryFormSubmit"] *,
button[data-testid="stBaseButton-primary"] *,
button[data-testid="stBaseButton-primaryFormSubmit"] * {
    color: var(--primary-text) !important;
}

button[kind="primary"]:hover,
button[kind="primaryFormSubmit"]:hover,
button[data-testid="stBaseButton-primary"]:hover,
button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
    background: var(--primary-hover) !important;
    border-color: var(--primary-hover) !important;
}

div.stButton > button:not([kind="primary"]),
div.stDownloadButton > button {
    background: var(--surface) !important;
    color: var(--text-main) !important;
    border: 1px solid var(--border) !important;
}

div.stButton > button:not([kind="primary"]):hover,
div.stDownloadButton > button:hover {
    background: var(--surface-hover) !important;
    border-color: var(--primary) !important;
}

[data-testid="stMain"] [data-baseweb="input"],
[data-testid="stMain"] [data-baseweb="base-input"],
[data-testid="stMain"] [data-baseweb="select"] > div,
[data-testid="stMain"] textarea {
    background: var(--surface) !important;
    border-color: var(--input-border) !important;
}

[data-testid="stMain"] input,
[data-testid="stMain"] textarea {
    color: var(--text-main) !important;
    -webkit-text-fill-color: var(--text-main) !important;
    caret-color: var(--text-main);
}

[data-testid="stMain"] input::placeholder,
[data-testid="stMain"] textarea::placeholder {
    color: var(--text-muted) !important;
    -webkit-text-fill-color: var(--text-muted) !important;
}

[data-testid="stMain"] [data-baseweb="select"] * {
    color: var(--text-main) !important;
}

[data-testid="stMain"] [data-baseweb="select"] svg {
    fill: var(--text-main) !important;
}

[data-testid="stNumberInput"] button {
    background: var(--surface-soft) !important;
    color: var(--text-main) !important;
    border-color: var(--border) !important;
}

[data-testid="stNumberInput"] button svg {
    fill: var(--text-main) !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"] {
    background: var(--surface) !important;
    color: var(--text-main) !important;
}

[role="option"] {
    color: var(--text-main) !important;
}

[role="option"]:hover {
    background: var(--surface-hover) !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: var(--surface) !important;
    border: 1px dashed var(--input-border) !important;
}

[data-testid="stFileUploaderDropzone"] * {
    color: var(--text-main) !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background: var(--primary) !important;
    border-color: var(--primary) !important;
}

[data-testid="stFileUploaderDropzone"] button * {
    color: var(--primary-text) !important;
}

.rbw {
    position: relative;
    margin: 18px 0 4px;
}

.rbar {
    display: flex;
    height: 14px;
    border-radius: 7px;
    overflow: hidden;
    background: var(--surface-hover);
}

.rz {
    display: block;
    height: 100%;
}

.rz-lo {
    background: #F3DDA8;
}

.rz-ok {
    background: #62B98D;
}

.rz-hi {
    background: #F4C7C2;
}

/* The zone the result actually falls in becomes stronger */
.rz-lo.active {
    background: #E7B95C;
}

.rz-hi.active {
    background: #DC2626;
}

.rz-na {
    background: var(--border);
}

.rmk {
    position: absolute;
    top: -7px;
    transform: translateX(-50%);
    width: 5px;
    height: 28px;
    margin-left: 0;
    border-radius: 5px;
    background: #DC2626;
    border: 2px solid #DC2626;
    box-sizing: border-box;
    z-index: 10;
    box-shadow: 0 0 0 4px rgba(220, 38, 38, 0.18);
}

.rlbl {
    display: flex;
    justify-content: space-between;
    color: var(--text-muted);
    font-size: 12px;
    margin-top: 8px;
}

[data-testid="stAlert"] {
    background: var(--info-bg) !important;
    border: 1px solid var(--border) !important;
    border-left: 6px solid var(--info-border) !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] *,
[data-testid="stAlert"] p {
    color: var(--info-text) !important;
}

[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) {
    background: var(--warning-bg) !important;
    border-left-color: var(--warning-border) !important;
}

[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) * {
    color: var(--warning-text) !important;
}

[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) {
    background: var(--error-bg) !important;
    border-left-color: var(--error-border) !important;
}

[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) * {
    color: var(--error-text) !important;
}

[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) {
    background: var(--success-bg) !important;
    border-left-color: var(--success-border) !important;
}

[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) * {
    color: var(--success-text) !important;
}

.notice {
    border-radius: 12px;
    padding: 14px 18px;
    margin: 10px 0 14px;
    border: 1px solid var(--border);
    border-left: 6px solid var(--info-border);
    background: var(--info-bg);
    color: var(--info-text) !important;
    line-height: 1.55;
}

.notice-warning {
    background: var(--warning-bg);
    border-left-color: var(--warning-border);
    color: var(--warning-text) !important;
}

.notice-error {
    background: var(--error-bg);
    border-left-color: var(--error-border);
    color: var(--error-text) !important;
}

.notice-success {
    background: var(--success-bg);
    border-left-color: var(--success-border);
    color: var(--success-text) !important;
}

a[data-testid="stBaseLinkButton-secondary"],
div[data-testid="stLinkButton"] a {
    background: var(--primary) !important;
    border: 1px solid var(--primary) !important;
    border-radius: 12px !important;
    min-height: 44px;
    color: var(--primary-text) !important;
    font-weight: 700;
}

a[data-testid="stBaseLinkButton-secondary"] *,
div[data-testid="stLinkButton"] a * {
    color: var(--primary-text) !important;
}

.emergency {
    background: #FDECEA;
    border: 2px solid #B42318;
    border-radius: 16px;
    padding: 18px 20px;
    margin: 12px 0 10px;
}

.emergency .em-title {
    color: #8A1B12 !important;
    font-size: 20px;
    font-weight: 800;
    margin-bottom: 8px;
}

.emergency ul {
    margin: 0 0 14px 0;
    padding-inline-start: 20px;
}

.emergency li {
    color: #4A1410 !important;
    margin-bottom: 6px;
    line-height: 1.5;
}

.em-nums {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
}

.em-nums > div {
    background: #FFFFFF;
    border: 1px solid #E7B4AE;
    border-radius: 12px;
    padding: 10px 14px;
    display: flex;
    align-items: center;
    gap: 12px;
    flex: 1;
    min-width: 220px;
}

.em-nums .em-num {
    font-size: 30px;
    font-weight: 800;
    color: #B42318 !important;
}

.em-nums .em-label {
    color: #4A1410 !important;
    font-size: 13px;
    line-height: 1.4;
}

hr {
    border-color: var(--border) !important;
}

footer {
    visibility: hidden;
}

.lablens-footer {
    text-align: center;
    color: var(--text-muted);
    font-size: 12px;
    padding: 15px;
}

@media (max-width: 768px) {
    .hero {
        padding: 25px;
        border-radius: 18px;
    }

    .hero h1 {
        font-size: 29px;
    }

    .section-title {
        font-size: 22px;
    }

    .card {
        padding: 17px;
    }

    .em-nums > div {
        min-width: 100%;
    }
}
@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }

    

    [data-testid="stButton"] button,
    [data-testid="stFormSubmitButton"] button {
        min-height: 46px !important;
        width: 100% !important;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stSelectbox"] {
        min-height: 44px !important;
    }

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        max-width: 100% !important;
        overflow-x: auto !important;
    }

    .hero {
        padding: 20px !important;
    }

    .hero h1 {
        font-size: clamp(24px, 7vw, 29px) !important;
    }

 .card {
    padding: 16px !important;
}

/* Keep the Home hero side-by-side on phones */
    [data-testid="stHorizontalBlock"]:has(.hero) {
        flex-wrap: nowrap !important;
        align-items: center !important;
    }

    [data-testid="stHorizontalBlock"]:has(.hero) > [data-testid="stColumn"]:first-child {
        flex: 0 0 27% !important;
        min-width: 0 !important;
    }

    [data-testid="stHorizontalBlock"]:has(.hero) > [data-testid="stColumn"]:last-child {
        flex: 1 1 73% !important;
        min-width: 0 !important;
    }

    [data-testid="stHorizontalBlock"]:has(.hero) .hero {
        padding: 14px !important;
    }

    [data-testid="stHorizontalBlock"]:has(.hero) .hero h1 {
        font-size: clamp(18px, 4vw, 25px) !important;
    }

    [data-testid="stHorizontalBlock"]:has(.hero) .hero p {
        font-size: 12px !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# ARABIC (RIGHT-TO-LEFT) LAYOUT
# =========================================================

if not EN:
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap');

html, body, [class*="css"],
[data-testid="stMain"],
section[data-testid="stSidebar"] {
    font-family: 'Tajawal', 'DM Sans', sans-serif;
}

[data-testid="stMain"],
section[data-testid="stSidebar"] {
    direction: rtl;
    text-align: right;
}

[data-testid="stMain"] input,
[data-testid="stMain"] textarea {
    direction: rtl;
    text-align: right;
}

[data-testid="stMain"] input[type="number"] {
    direction: ltr;
    text-align: left;
}

.rbw {
    direction: ltr;
}

.hero {
    letter-spacing: 0;
}

.eyebrow {
    letter-spacing: 0;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# HELPERS
# =========================================================

def test_name(key):
    data = rules.LAB_TESTS[key]

    if EN:
        return (
            data.get("full_name")
            or data.get("name")
            or key
        )

    return (
        data.get("ar_name")
        or data.get("name_ar")
        or data.get("full_name")
        or data.get("name")
        or key
    )


UNIT_AR = {
    "seconds": "ثانية",
    "ratio": "نسبة",
    "lab scale": "مقياس المختبر",
    "mg/dL or lab scale": "ملغ/ديسيلتر أو مقياس المختبر",
}


def localize_unit(unit):
    unit = str(unit or "")
    return unit if EN else UNIT_AR.get(unit, unit)


def test_unit(key):
    return localize_unit(rules.LAB_TESTS[key].get("unit", ""))


def normalize_status(status):
    value = str(status or "unknown").strip().lower()
    value = value.replace("-", "_").replace(" ", "_")

    aliases = {
        "within": "normal",
        "in_range": "normal",
        "within_range": "normal",
        "normal_range": "normal",
        "within_limits": "normal",
        "below": "low",
        "below_range": "low",
        "below_normal": "low",
        "above": "high",
        "above_range": "high",
        "above_normal": "high",
        "critical": "critical_high",
        "no_range": "unknown",
        "not_available": "unknown",
        "unavailable": "unknown",
        "none": "unknown"
    }

    return aliases.get(value, value)


def status_color(status):
    status = normalize_status(status)

    colors = {
        "normal": "#16845B",
        "low": "#B7791F",
        "high": "#B42318",
        "critical_low": "#B42318",
        "critical_high": "#B42318",
        "unknown": "#64748B"
    }

    return colors.get(status, "#64748B")


def status_name(status):
    status = normalize_status(status)

    labels = {
        "normal": tr("Normal", "طبيعي"),
        "low": tr("Below range", "أقل من الطبيعي"),
        "high": tr("Above range", "أعلى من الطبيعي"),
        "critical_low": tr("CRITICAL LOW", "منخفض بشكل حرج"),
        "critical_high": tr("CRITICAL HIGH", "مرتفع بشكل حرج"),
        "unknown": tr("Needs review", "يحتاج إلى مراجعة")
    }

    return labels.get(status, tr("Needs review", "يحتاج إلى مراجعة"))


def parse_optional_number(raw_value, field_name):
    raw_value = str(raw_value).strip()

    if raw_value == "":
        return None, None

    try:
        number = float(raw_value)

        if not pd.notna(number):
            return None, field_name

        return number, None

    except (TypeError, ValueError):
        return None, field_name


# =========================================================
# RESULT TIERS AND ADVICE
# =========================================================

TIER_COLORS = {
    "ok": "#16845B",
    "mild": "#B7791F",
    "far": "#C2410C",
    "high": "#B42318",
    "urgent": "#B42318",
    "none": "#64748B"
}


# Typical adult reference intervals, used ONLY when the patient has not entered
# a range and lab_rules.py has no default. They are orientation guides, not
# diagnostic cut-offs: laboratories differ, so the lab's own range always wins.
# Format: key -> {"any": (low, high), optional "female"/"male": (low, high)}
# Use None for a missing limit.
GUIDE_RANGES = {
    "Random glucose": {"any": (70, 140)},
    "Estimated average glucose": {"any": (68, 114)},
    "Insulin": {"any": (2, 25)},
    "RBC": {"any": (4.2, 6.1), "female": (4.2, 5.4), "male": (4.7, 6.1)},
    "Ferritin": {"any": (12, 300), "female": (12, 150), "male": (12, 300)},
    "Vitamin B12": {"any": (200, 900)},
    "Serum iron": {"any": (60, 170)},
    "TIBC": {"any": (240, 450)},
    "Vitamin D": {"any": (20, 50)},
    "Vitamin B9 (Folate)": {"any": (2.7, 17)},
    "Magnesium": {"any": (1.7, 2.2)},
    "Creatinine": {"any": (0.6, 1.3), "female": (0.6, 1.1), "male": (0.7, 1.3)},
    "eGFR": {"any": (60, None)},
    "Uric acid": {"any": (2.4, 7.0), "female": (2.4, 6.0), "male": (3.4, 7.0)},
    "LDL": {"any": (None, 100)},
    "HDL": {"any": (40, None), "female": (50, None), "male": (40, None)},
    "Non-HDL cholesterol": {"any": (None, 130)},
    "ALT": {"any": (7, 55), "female": (7, 45), "male": (7, 55)},
    "AST": {"any": (8, 48), "female": (8, 43), "male": (8, 48)},
    "ALP": {"any": (44, 147)},
    "Bilirubin": {"any": (0.1, 1.2)},
    "TSH": {"any": (0.4, 4.0)},
    "Free T4": {"any": (0.8, 1.8)},
    "Free T3": {"any": (2.3, 4.2)},
    "CRP": {"any": (None, 10)},
    "ESR": {"any": (0, 20), "female": (0, 20), "male": (0, 15)},
    "PT": {"any": (11, 13.5)},
    "INR": {"any": (0.8, 1.1)},
    "aPTT": {"any": (25, 35)},
    "Urine specific gravity": {"any": (1.005, 1.030)},
    "Urine pH": {"any": (4.5, 8.0)},
    # Urine protein / glucose: guide applies to values in mg/dL (a normal result
    # is negative to trace, roughly under 15 mg/dL). For dipstick results
    # (negative, trace, 1+ ...) the lab's own scale applies.
    "Urine protein": {"any": (None, 15)},
    "Urine glucose": {"any": (None, 15)},
}


def guide_range(key):
    """Typical adult guide range for a test, or None. Not used for patients under 18."""
    entry = GUIDE_RANGES.get(key)

    if not entry:
        return None

    age = st.session_state.get("patient_age", 0)

    if isinstance(age, (int, float)) and 0 < age < 18:
        return None

    sex = st.session_state.get("patient_sex", "na")

    return entry.get(sex) or entry["any"]

def effective_range(key, analysis, low_in, high_in):
    data = rules.LAB_TESTS.get(key, {})

    def pick(user_value, names):
        if user_value is not None:
            return user_value

        for source in (analysis, data):
            if isinstance(source, dict):
                for name in names:
                    found = source.get(name)

                    if (
                        isinstance(found, (int, float))
                        and not isinstance(found, bool)
                    ):
                        return found

        return None

    return (
        pick(
            low_in,
            ("low", "default_low", "ref_low", "reference_low", "normal_low", "min")
        ),
        pick(
            high_in,
            ("high", "default_high", "ref_high", "reference_high", "normal_high", "max")
        )
    )


def result_tier(item):
    status = normalize_status(item.get("status", "unknown"))

    if item.get("critical") or status.startswith("critical"):
        return "urgent"

    if status == "normal":
        return "ok"

    if status == "high":
        return "high"

    if status == "low":
        lo = item.get("low")
        hi = item.get("high")
        value = item.get("value")

        if (
            isinstance(lo, (int, float))
            and isinstance(value, (int, float))
        ):
            # Far below if the gap is large compared with the width of the
            # range (works for narrow ranges such as sodium)...
            if (
                isinstance(hi, (int, float))
                and hi > lo
                and abs(value - lo) > 0.5 * (hi - lo)
            ):
                return "far"

            # ...or if the result is at least 20% below the lower limit
            # (works for wide ranges and one-sided ranges).
            if lo > 0 and (lo - value) / lo >= 0.20:
                return "far"

        return "mild"
    return "none"


def result_advice(item):
    status = normalize_status(item.get("status", "unknown"))

    advice = {
        "normal": (
            "Your result is within the reference range. Keep following your usual health routine and discuss it with your healthcare professional alongside your other results.",
            "نتيجتك ضمن النطاق المرجعي. استمر في اتباع روتينك الصحي المعتاد وناقشها مع المختص الصحي إلى جانب نتائجك الأخرى."
        ),
        "low": (
            "Your result is below the reference range. This can have several causes. Discuss it with your healthcare professional, who can interpret it alongside your symptoms and medical history.",
            "نتيجتك أقل من النطاق المرجعي. قد يكون لذلك عدة أسباب. ناقش النتيجة مع المختص الصحي ليقيّمها مع الأعراض والتاريخ الصحي."
        ),
        "high": (
            "Your result is above the reference range. This does not automatically mean you have a disease. Discuss it with your healthcare professional and ask whether follow-up testing is needed.",
            "نتيجتك أعلى من النطاق المرجعي. لا يعني ذلك تلقائياً وجود مرض. ناقشها مع المختص الصحي واسأله إن كنت تحتاج إلى فحوصات متابعة."
        ),
        "critical_low": (
            "This result has been flagged as potentially critical. Contact a healthcare professional or urgent medical service promptly.",
            "تم تصنيف النتيجة على أنها قد تكون منخفضة بشكل حرج. تواصل مع مختص صحي أو خدمة طبية عاجلة بسرعة."
        ),
        "critical_high": (
            "This result has been flagged as potentially critical. Contact a healthcare professional or urgent medical service promptly.",
            "تم تصنيف النتيجة على أنها قد تكون مرتفعة بشكل حرج. تواصل مع مختص صحي أو خدمة طبية عاجلة بسرعة."
        ),
        "unknown": (
            "A reference range was not available to classify this result. Compare it with the range on your laboratory report and ask your healthcare professional to review it.",
            "لم يتوفر نطاق مرجعي لتصنيف هذه النتيجة. قارنها بالنطاق الموجود في تقرير المختبر واطلب من المختص الصحي مراجعتها."
        )
    }

    return advice.get(status, advice["unknown"])[0 if EN else 1]


def _is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def range_bar(value, lo, hi, color, status="unknown", guide=False):
    lo_ok = _is_num(lo)
    hi_ok = _is_num(hi)

    # An invalid range (low >= high) is treated as "no range"
    if lo_ok and hi_ok and hi <= lo:
        lo_ok = hi_ok = False

    # ---- No reference range: neutral bar, no marker ----
    if not lo_ok and not hi_ok:
        return "".join([
            '<div class="rbw" dir="ltr">',
            '<div class="rbar"><span class="rz rz-na" style="width:100%"></span></div>',
            '<div class="rlbl" style="justify-content:center;text-align:center;">',
            '<span dir="auto">'
            + tr(
                "No reference range available. Enter the range from your lab report to see where your result falls.",
                "لا يتوفر نطاق مرجعي. أدخل النطاق الموجود في تقرير المختبر لمعرفة موقع نتيجتك."
            )
            + '</span>',
            '</div></div>'
        ])

    # ---- Scale of the bar ----
    if lo_ok and hi_ok:
        width = hi - lo
        minimum = lo - width * 0.6
        maximum = hi + width * 0.6
    elif hi_ok:  # upper limit only
        if hi > 0:
            minimum, maximum = 0.0, hi * 1.6
        else:
            minimum, maximum = hi - 1.0, hi + 1.0
    else:  # lower limit only
        if lo > 0:
            minimum, maximum = 0.0, lo * 2.0
        else:
            minimum, maximum = lo - 1.0, lo + 2.0

    def pos(x):
        return max(
            0.0,
            min(100.0, (x - minimum) / (maximum - minimum) * 100)
        )

    a = pos(lo) if lo_ok else 0.0
    b = pos(hi) if hi_ok else 100.0
    marker = pos(value)

    lo_cls = "rz rz-lo" + (" active" if status.endswith("low") else "")
    hi_cls = "rz rz-hi" + (" active" if status.endswith("high") else "")

    parts = ['<div class="rbw" dir="ltr">', '<div class="rbar">']

    if lo_ok:
        parts.append(f'<span class="{lo_cls}" style="width:{a:.1f}%"></span>')

    parts.append(f'<span class="rz rz-ok" style="width:{b-a:.1f}%"></span>')

    if hi_ok:
        parts.append(f'<span class="{hi_cls}" style="width:{100-b:.1f}%"></span>')

    parts.append('</div>')

    parts.append(
        f'<i class="rmk" style="left:{marker:.2f}%;'
        f'background:{color};border-color:{color};'
        f'box-shadow:0 0 0 4px {color}30;"></i>'
    )

    if lo_ok and hi_ok:
        reference = f"{lo:g}–{hi:g}"
    elif hi_ok:
        reference = f"≤ {hi:g}"
    else:
        reference = f"≥ {lo:g}"

    parts.extend([
        '<div class="rlbl">',
        f'<span>{tr("Low", "منخفض") if lo_ok else ""}</span>',
        f'<span>{tr("Typical guide", "نطاق إرشادي") if guide else tr("Reference", "المرجع")}: {reference}</span>',
        f'<span>{tr("High", "مرتفع") if hi_ok else ""}</span>',
        '</div></div>'
    ])

    return "".join(parts)


def find_low_high(item):
    """Test-specific causes from the LOW_HIGH table, if available."""
    data = rules.LAB_TESTS.get(item.get("key"), {})
    return lookup_low_high(item.get("key"), data)


def personalized_advice(item):
    """Returns (list_of_lines, is_high_or_urgent)."""
    status = normalize_status(item.get("status", "unknown"))
    tier = result_tier(item)
    value = item.get("value")
    lo = item.get("low")
    hi = item.get("high")
    idx = 0 if EN else 1
    lines = []

    # How far outside the range?
    distance = ""
    if isinstance(value, (int, float)):
        if status.endswith("high") and isinstance(hi, (int, float)) and hi:
            pct = (value - hi) / abs(hi) * 100
            distance = tr(
                f"Your result is about {pct:.0f}% above the upper limit ({hi:g}).",
                f"نتيجتك أعلى بحوالي {pct:.0f}% من الحد الأعلى ({hi:g})."
            )
        elif status.endswith("low") and isinstance(lo, (int, float)) and lo:
            pct = (lo - value) / abs(lo) * 100
            distance = tr(
                f"Your result is about {pct:.0f}% below the lower limit ({lo:g}).",
                f"نتيجتك أقل بحوالي {pct:.0f}% من الحد الأدنى ({lo:g})."
            )

    if tier == "urgent":
        lines.append(tr(
            "This result is in a potentially critical range. Contact a healthcare professional or urgent medical service promptly, and do not wait for your next routine visit.",
            "هذه النتيجة ضمن نطاق قد يكون حرجاً. تواصل مع مختص صحي أو خدمة طبية عاجلة بسرعة، ولا تنتظر موعد المراجعة الروتيني."
        ))
    elif tier == "high":
        lines.append(tr(
            "Your result is above the reference range. This does not automatically mean you have a disease, but share it with your healthcare professional soon and ask whether a repeat test or follow-up is needed.",
            "نتيجتك أعلى من النطاق المرجعي. لا يعني ذلك تلقائياً وجود مرض، لكن شاركها مع المختص الصحي قريباً واسأله إن كنت تحتاج إلى إعادة الفحص أو متابعة."
        ))
    elif tier == "far":
        lines.append(tr(
            "Your result is well below the reference range. Book an appointment with your healthcare professional soon rather than waiting for a routine check.",
            "نتيجتك أقل بكثير من النطاق المرجعي. احجز موعداً مع المختص الصحي قريباً ولا تنتظر الفحص الروتيني."
        ))
    elif tier == "mild":
        lines.append(tr(
            "Your result is slightly below the reference range. Mild changes are common, but mention it at your next appointment and ask whether to repeat the test.",
            "نتيجتك أقل قليلاً من النطاق المرجعي. التغيرات البسيطة شائعة، لكن اذكرها في موعدك القادم واسأل إن كان يلزم إعادة الفحص."
        ))
    elif tier == "ok":
        lines.append(tr(
            "Your result is within the reference range. Keep up your usual healthy routine and recheck as your healthcare professional recommends.",
            "نتيجتك ضمن النطاق المرجعي. حافظ على روتينك الصحي وأعد الفحص حسب توصية المختص الصحي."
        ))
    else:
        lines.append(tr(
            "No reference range was available, so this result could not be classified. Compare it with the range printed on your lab report and ask your healthcare professional to review it.",
            "لم يتوفر نطاق مرجعي، لذلك لم يمكن تصنيف النتيجة. قارنها بالنطاق المطبوع في تقرير المختبر واطلب من المختص الصحي مراجعتها."
        ))

    if distance:
        lines.insert(0, distance)

    # Test-specific causes
    both = find_low_high(item)
    if both and status.endswith("high"):
        lines.append(tr("Possible reasons: ", "أسباب محتملة: ") + both["high"][idx])
    elif both and status.endswith("low"):
        lines.append(tr("Possible reasons: ", "أسباب محتملة: ") + both["low"][idx])

    return lines, tier in ("high", "urgent")


KNOWN_STATUSES = {"normal", "low", "high", "critical_low", "critical_high"}


def resolve_status(item):
    """Use the rules engine's status if recognised; otherwise derive it from the range."""
    status = normalize_status(item.get("status", "unknown"))

    if status in KNOWN_STATUSES:
        return status

    lo = item.get("low")
    hi = item.get("high")
    value = item.get("value")

    if _is_num(value):
        if _is_num(hi) and value > hi:
            return "high"

        if _is_num(lo) and value < lo:
            return "low"

        if _is_num(lo) or _is_num(hi):
            return "normal"

    return "unknown"


def result_explanation(key):
    data = rules.LAB_TESTS.get(key, {})

    if EN:
        text = data.get("explanation")
    else:
        text = data.get("ar_explanation") or data.get("explanation")

    return text or tr(
        "This test measures a specific aspect of your health. Your healthcare professional can explain its significance.",
        "يقيس هذا الفحص جانباً معيناً من صحتك. يمكن للمختص الصحي توضيح أهميته."
    )


def render_result(item):
    status = resolve_status(item)
    item["status"] = status

    key = item.get("key")
    known = key in rules.LAB_TESTS

    # Everything below is built in the CURRENT language,
    # so saved results switch language together with the app.
    name = test_name(key) if known else str(item.get("name", ""))
    unit = test_unit(key) if known else str(item.get("unit", ""))
    message = result_explanation(key)

    tier = result_tier(item)
    color = TIER_COLORS[tier]
    label = status_name(status)

    if tier == "far":
        label = (
            tr("Well below range", "أقل بكثير من النطاق")
            if status == "low"
            else tr("Well above range", "أعلى بكثير من النطاق")
        )

    is_guide = item.get("range_source") == "guide"

    bar = range_bar(
        item["value"],
        item.get("low"),
        item.get("high"),
        color,
        status,
        guide=is_guide
    )

    advice_lines, is_red = personalized_advice(item)

    urgent = ""

    if tier == "urgent":
        urgent = (
            '<div style="margin-top:14px;padding:12px;'
            'border-radius:10px;background:#FDECEA;'
            'border:1px solid #B42318;color:#8A1B12;font-weight:700;">'
            + tr(
                "Potentially critical result. Contact a healthcare professional promptly.",
                "نتيجة قد تكون حرجة. تواصل مع مختص صحي بشكل عاجل."
            )
            + '</div>'
        )

    advice_bg = "var(--error-bg)" if is_red else "var(--surface-soft)"
    advice_border = "var(--error-border)" if is_red else "var(--border)"
    advice_text = "color:var(--error-text);" if is_red else ""

    result_html = "".join([
        f'<div class="card" style="border-left:6px solid {color};">',
        '<div style="display:flex;justify-content:space-between;'
        'gap:12px;flex-wrap:wrap;">',
        f'<strong style="font-size:18px;">'
        f'{html.escape(str(name))}</strong>',
        f'<strong style="color:{color};">'
        f'{html.escape(str(label))}</strong></div>',
        '<div style="font-size:28px;font-weight:800;margin-top:12px;">',
        f'{html.escape(str(item["value"]))} ',
        f'<span style="font-size:14px;font-weight:500;">'
        f'{html.escape(str(unit))}</span></div>',
        bar,
        f'<div style="margin-top:14px;padding:12px;'
        f'border-radius:10px;background:{advice_bg};'
        f'border:1px solid {advice_border};{advice_text}">',
        f'<div>{html.escape(str(message))}</div>',
        '<strong style="display:block;margin-top:10px;">'
        + tr("What you can do", "ماذا يمكنك أن تفعل")
        + '</strong>',
        "".join(
            f'<div style="margin-top:6px;">{html.escape(line)}</div>'
            for line in advice_lines
        ),
        '</div>',
        urgent,
        f'<div class="muted" style="margin-top:10px;">'
        f'{html.escape(str(item["date"]))}</div>',
        '</div>'
    ])

    st.markdown(result_html, unsafe_allow_html=True)


# =========================================================
# GEMINI CHATBOT — DR. FERO
# =========================================================

def get_gemini_api_key():
    key = os.environ.get("GEMINI_API_KEY", "").strip()

    if key:
        return key

    try:
        return str(st.secrets.get("GEMINI_API_KEY", "")).strip()
    except Exception:
        return ""



def ask_gemini(user_message):
    api_key = get_gemini_api_key()

    if not api_key:
        raise ValueError("MISSING_API_KEY")

    from google import genai
    from google.genai import types

    # Timeout in milliseconds: if Google does not answer in 25 seconds,
    # raise an error instead of loading forever.
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=25000)
    )

    # Detect the language of the patient's actual question
    has_arabic = bool(re.search(r"[\u0600-\u06FF]", user_message))
    has_latin = bool(re.search(r"[A-Za-z]", user_message))

    # Answer in the language the patient wrote in; if the message has no
    # letters at all (for example only numbers), follow the app language.
    is_arabic = has_arabic or (not has_latin and not EN)

    language_instruction = (
        "Respond in natural, clear Arabic."
        if is_arabic
        else "Respond in clear, natural English."
    )

    system_prompt = f"""
You are Dr. Fero, a friendly bilingual health information assistant
inside FerosLab.

Your role:
- Explain laboratory tests and general health concepts in simple language.
- Help users understand medical terminology.
- Be warm, calm, respectful, and easy to understand.
- {language_instruction}
- Keep answers short and organized: under about 150 words unless the user asks for more detail.
- Explain that laboratory reference ranges vary between people and laboratories.
- Encourage users to discuss abnormal results with qualified healthcare professionals.

Safety:
- You are an educational assistant, not a doctor.
- Never diagnose a disease.
- Never prescribe medicines or recommend changing medication doses.
- Never tell users to ignore abnormal or potentially critical results.
- Do not claim that a single lab result confirms a disease.
- If the user describes severe symptoms such as chest pain, difficulty breathing,
  fainting, severe confusion, or severe weakness, tell them to seek emergency
  medical help immediately.
- If asked about a potentially critical laboratory result, advise prompt
  professional medical review.
- Do not invent reference ranges or pretend to know the user's medical history.
- If information is missing, explain what additional context may be needed.

Introduce yourself as Dr. Fero only when appropriate.
"""

    conversation = []

    # The current question is already in session_state.
    # Do not append it a second time.
    for message in st.session_state.dr_fero_messages[-6:]:
        role = "User" if message["role"] == "user" else "Dr. Fero"
        conversation.append(f"{role}: {message['content']}")

    prompt = system_prompt + "\n\n" + "\n\n".join(conversation)

    last_error = None

    # Fastest models first; the later ones are fallbacks if Google is busy.
    for model_name in (
        "gemini-2.5-flash",
        "gemini-3.5-flash-lite",
        "gemini-3.8-flash",
        "gemini-2.5-flash-lite"
    ):
        started = False

        try:
            if "2.5" in model_name:
                # Turn off the "thinking" phase for a much faster first word
                config = types.GenerateContentConfig(
                    max_output_tokens=800,
                    thinking_config=types.ThinkingConfig(thinking_budget=0)
                )
            else:
                config = types.GenerateContentConfig(max_output_tokens=800)

            # Stream the answer so words appear as soon as they are ready
            for chunk in client.models.generate_content_stream(
                model=model_name,
                contents=prompt,
                config=config
            ):
                text = getattr(chunk, "text", None)

                if text:
                    started = True
                    yield text

            if started:
                return

            last_error = ValueError("EMPTY_RESPONSE")

        except Exception as exc:
            if started:
                # Keep the part of the answer that was already shown
                return

            last_error = exc

    raise last_error

def extract_lab_report(uploaded_file):
    import io
    import re
    import fitz
    import pytesseract
    from PIL import Image
    import os
    import shutil
    
    tesseract_path = shutil.which("tesseract")
    if tesseract_path:
       pytesseract.pytesseract.tesseract_cmd = tesseract_path
   
    file_bytes = uploaded_file.getvalue()
    filename = uploaded_file.name.lower()
    extracted_text = ""


    # Read PDF files
    if filename.endswith(".pdf"):
        pdf = fitz.open(stream=file_bytes, filetype="pdf")

        for page in pdf:
            page_text = page.get_text("text")

            if page_text.strip():
                extracted_text += page_text + "\n"
            else:
                pix = page.get_pixmap(matrix=fitz.Matrix(3, 3))
                image = Image.open(
                    io.BytesIO(pix.tobytes("png"))
                )
                extracted_text += (
                    pytesseract.image_to_string(
                        image,
                        config="--psm 4"
                    ) + "\n"
                )

    # Read image files
    else:
        image = Image.open(io.BytesIO(file_bytes)).convert("RGB")

        image = image.resize(
            (image.width * 2, image.height * 2),
            Image.Resampling.LANCZOS
        )


        ocr_text = pytesseract.image_to_string(
            image,
            lang="eng",
            config="--psm 6"
        )


        extracted_text = ocr_text

    if not extracted_text.strip():
        raise ValueError("NO_TEXT_EXTRACTED")

    tests = rules.LAB_TESTS
    results = []
    notes = []

    # Common alternative names used by laboratories
    aliases = {
        "Hemoglobin": ["haemoglobin", "hgb", "hb"],
        "RBC": ["red blood cells", "red blood cell count", "erythrocytes"],
        "WBC": ["white blood cells", "white blood cell count", "white cells blood", "blood white cells", "leukocytes"],
        "Platelets": ["platelet count", "plt"],
        "MCH": ["mean corpuscular haemoglobin"],
        "MCHC": ["mean corpuscular haemoglobin concentration"],
        "MCV": ["mean corpuscular volume"],
        "ESR": ["sedimentation rate", "erythrocyte sedimentation rate"],
        "PT": ["prothrombin time"],
        "aPTT": ["activated partial thromboplastin time"],
        "ALT": ["alanine aminotransferase"],
        "AST": ["aspartate aminotransferase"],
        "ALP": ["alkaline phosphatase"],
        "CRP": ["c-reactive protein"],
        "TSH": ["thyroid stimulating hormone"],
        "HbA1c": ["glycated haemoglobin", "glycosylated hemoglobin"],
        "Creatinine": ["serum creatinine"],
        "BUN": ["blood urea nitrogen"],
        "Vitamin D": ["25-oh vitamin d", "25 hydroxy vitamin d"],
        "PCV": ["packed cell volume", "hematocrit", "haematocrit", "hct"],
        "Neutrophils": ["neutrophil", "neutrophilia"],
        "Lymphocytes": ["lymphocyte"],
        "Eosinophils": ["eosinophil"],
        "Monocytes": ["monocyte"],
    }

    def contains_alias(line, alias):
        pattern = (
            r"(?<![a-z])"
            + re.escape(alias.lower())
            + r"(?![a-z])"
        )
        return re.search(pattern, line.lower()) is not None

    lines = [
        re.sub(r"\s+", " ", line).strip()
        for line in extracted_text.splitlines()
        if line.strip()
    ]

    number_pattern = r"(?<![A-Za-z0-9])[-+]?\d+(?:[.,]\d+)?(?![A-Za-z0-9/])"
    for line in lines:
        normalized = line.lower()

        matches = []

        for test_key, details in tests.items():
            possible_names = [
                test_key,
                details.get("full_name", ""),
                *aliases.get(test_key, [])
            ]

            if any(
                name and contains_alias(normalized, name)
                for name in possible_names
            ):
                matches.append(test_key)

        # Never assign one line to multiple tests.
        if len(matches) != 1:
            continue

        test_key = matches[0]

        if any(item["key"] == test_key for item in results):
            continue

        # Find explicit numerical reference ranges.
        range_pattern = (
            r"(?<![A-Za-z0-9])"
            r"(\d+(?:[.,]\d+)?)"
            r"\s*[-–—]\s*"
            r"(\d+(?:[.,]\d+)?)"
        )

        ranges = list(re.finditer(range_pattern, line))

        cleaned_line = line

        for match in reversed(ranges):
            cleaned_line = (
                cleaned_line[:match.start()]
                + " "
                + cleaned_line[match.end():]
            )

        numbers = re.findall(number_pattern, cleaned_line)

        # Only accept a result when exactly one candidate remains.
        if len(numbers) != 1:
            notes.append(
                f"Uncertain result for {test_key}; please review manually."
            )
            continue

        try:
            value = float(numbers[0].replace(",", "."))
        except ValueError:
            continue

        if not value == value or abs(value) == float("inf"):
            continue

        details = tests[test_key]

        results.append({
            "key": test_key,
            "value": value,
            "unit": details.get("unit", ""),
            "low": None,
            "high": None,
        })

    if not results:
        notes.append(
            "No laboratory results could be confidently identified. "
            "Please enter or review the values manually."
        )

    return {
        "results": results,
        "notes": notes
    }



def render_dr_fero_chat():
    import time
    from urllib.parse import quote_plus

    image_col, chat_col = st.columns([1, 5], vertical_alignment="center")

    with image_col:
        st.image("dr_lens.png", width=110)

    with chat_col:
        st.markdown(
            "### " + tr("Chat with Dr. Fero", "تحدث مع د. فيرو")
        )

        st.write(
            tr(
                "Your personal health guide. Ask questions, describe symptoms, or find nearby medical care.",
                "مرشدك الصحي الشخصي. اسأل عن صحتك أو صف أعراضك أو ابحث عن الرعاية الطبية القريبة."
            )
        )


    if "dr_fero_messages" not in st.session_state:
        st.session_state.dr_fero_messages = []

    if "dr_fero_mode" not in st.session_state:
        st.session_state.dr_fero_mode = "general"

    if not get_gemini_api_key():
        info_box(
            tr(
                "To activate Dr. Fero, add your Gemini API key as GEMINI_API_KEY in your Streamlit secrets or environment variables.",
                "لتفعيل د. فيرو، أضف مفتاح Gemini API باسم GEMINI_API_KEY في إعدادات Streamlit Secrets أو متغيرات البيئة."
            )
        )

    # Quick actions
    st.markdown(
        "**" + tr("What would you like help with?", "كيف يمكن لد. فيرو مساعدتك؟") + "**"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "🩺 " + tr("Check symptoms", "فحص الأعراض"),
            key="dr_fero_symptoms",
            use_container_width=True
        ):
            st.session_state.dr_fero_mode = "symptoms"

        if st.button(
            "🧪 " + tr("Understand lab results", "فهم نتائج التحاليل"),
            key="dr_fero_labs",
            use_container_width=True
        ):
            st.session_state.dr_fero_mode = "labs"

    with col2:
        if st.button(
            "🏥 " + tr("Find nearby hospitals", "البحث عن مستشفيات قريبة"),
            key="dr_fero_hospitals",
            use_container_width=True
        ):
            st.session_state.dr_fero_mode = "hospitals"

        if st.button(
            "💚 " + tr("Health advice", "نصائح صحية"),
            key="dr_fero_advice",
            use_container_width=True
        ):
            st.session_state.dr_fero_mode = "advice"

    # Selected action
    mode = st.session_state.dr_fero_mode

    if mode == "symptoms":
        info_box(
            tr(
                "Describe your symptoms, when they started, and how severe they are. Dr. Fero will guide you through relevant questions.",
                "صف أعراضك ومتى بدأت ومدى شدتها. سيساعدك د. فيرو من خلال أسئلة مناسبة."
            )
        )

    elif mode == "labs":
        info_box(
            tr(
                "Tell Dr. Fero which laboratory result you want to understand. Include the value and reference range if available.",
                "أخبر د. فيرو بالتحليل الذي تريد فهمه، وأضف النتيجة والمدى المرجعي إن توفر."
            )
        )

    elif mode == "advice":
        info_box(
            tr(
                "Ask about prevention, healthy habits, nutrition, sleep, or general health.",
                "اسأل عن الوقاية والعادات الصحية والتغذية والنوم والمعلومات الصحية العامة."
            )
        )

    elif mode == "hospitals":
        st.markdown(
            "**" + tr("Find medical care near you", "ابحث عن الرعاية الطبية بالقرب منك") + "**"
        )

        patient_location = st.text_input(
            tr("Enter your city or area", "أدخل مدينتك أو منطقتك"),
            placeholder=tr(
                "Example: Makkah, Al Aziziyah",
                "مثال: مكة المكرمة، العزيزية"
            ),
            key="dr_fero_patient_location"
        )

        if patient_location.strip():
            maps_url = (
                "https://www.google.com/maps/search/hospitals+near+"
                + quote_plus(patient_location.strip())
            )

            st.link_button(
                tr("Search nearby hospitals on Google Maps", "البحث عن مستشفيات قريبة عبر خرائط Google"),
                maps_url,
                use_container_width=True
            )

            st.caption(
                tr(
                    "Google Maps will show available nearby hospital listings. Check the facility's emergency services and contact details before travelling.",
                    "ستعرض خرائط Google المستشفيات القريبة المتاحة. تحقق من خدمات الطوارئ وبيانات التواصل قبل التوجه."
                )
            )

    # Display previous messages
    for message in st.session_state.dr_fero_messages:
        avatar = "⚕️" if message["role"] == "assistant" else "👩"

        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

    # Chat input is always available
    prompt = st.chat_input(
        tr(
            "Or simply ask Dr. Fero anything about your health...",
            "أو اكتب سؤالك الصحي إلى د. فيرو..."
        )
    )

    if prompt:
        st.session_state.dr_fero_messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user", avatar="👩"):
            st.markdown(prompt)

        # Emergency warning detection
        emergency_terms = (
            "chest pain",
            "chest pressure",
            "difficulty breathing",
            "can't breathe",
            "cannot breathe",
            "shortness of breath",
            "severe bleeding",
            "uncontrolled bleeding",
            "fainting",
            "unconscious",
            "seizure",
            "face drooping",
            "slurred speech",
            "sudden weakness",
            "severe allergic reaction",
            "swelling of the throat",
            "suicidal",
            "ألم في الصدر",
            "ألم بالصدر",
            "ضغط في الصدر",
            "صعوبة التنفس",
            "ضيق التنفس",
            "لا أستطيع التنفس",
            "نزيف شديد",
            "نزيف لا يتوقف",
            "فقدان الوعي",
            "إغماء",
            "تشنجات",
            "تشنج",
            "تدلي الوجه",
            "صعوبة الكلام",
            "ضعف مفاجئ",
            "حساسية شديدة",
            "تورم الحلق"
        )

        prompt_lower = prompt.lower()

        emergency_detected = any(
            term in prompt_lower
            for term in emergency_terms
        )

        if emergency_detected:
            warning = tr(
                """
                🚨 **Potential emergency warning**

                Your symptoms may require immediate medical attention.

                Please contact emergency services now:
                - 997 – Saudi Red Crescent ambulance
                - 911 – Unified emergency number in the Makkah region

                Do not wait for an online response if you may be experiencing an emergency.
                """,
                """
                🚨 **تنبيه: احتمال وجود حالة طارئة**

                قد تتطلب الأعراض التي وصفتها عناية طبية فورية.

                يرجى التواصل مع خدمات الطوارئ الآن:
                - 997 – هيئة الهلال الأحمر السعودي
                - 911 – الرقم الموحد للطوارئ في منطقة مكة المكرمة

                لا تنتظر الرد عبر الإنترنت إذا كنت تعتقد أنك تواجه حالة طارئة.
                """
            )

            st.warning(warning)

        # Automatically recognize hospital requests
        hospital_terms = (
            "nearest hospital",
            "nearby hospital",
            "closest hospital",
            "find a hospital",
            "find hospital",
            "nearest emergency",
            "nearby emergency room",
            "hospital near me",
            "nearest clinic",
            "أقرب مستشفى",
            "مستشفى قريب",
            "المستشفى الأقرب",
            "ابحث عن مستشفى",
            "أقرب طوارئ",
            "أقرب مركز صحي"
        )

        hospital_requested = any(
            term in prompt_lower
            for term in hospital_terms
        )

        if hospital_requested and not emergency_detected:
            st.session_state.dr_fero_mode = "hospitals"
            st.rerun()

        # Instructions for Dr. Fero
        mode_instructions = {
            "symptoms": tr(
                "The patient selected symptom assessment. Ask relevant follow-up questions about onset, severity, duration, and associated symptoms. Screen for emergency warning signs first. Never diagnose.",
                "اختار المريض تقييم الأعراض. اطرح أسئلة متابعة مناسبة عن وقت البداية والشدة والمدة والأعراض المصاحبة. تحقق أولاً من علامات الطوارئ. لا تقدم تشخيصاً."
            ),
            "labs": tr(
                "The patient selected laboratory result education. Explain results carefully, ask for missing values or reference ranges, and never diagnose from a laboratory result alone.",
                "اختار المريض شرح نتائج التحاليل. اشرح النتائج بحذر واطلب القيم أو المدى المرجعي الناقص، ولا تشخص اعتماداً على نتيجة تحليل واحدة."
            ),
            "advice": tr(
                "The patient selected general health advice. Give practical, evidence-based and safe guidance. Explain when professional medical assessment is needed.",
                "اختار المريض النصائح الصحية العامة. قدم إرشادات عملية وآمنة ومستندة إلى الأدلة، واشرح متى تكون المراجعة الطبية ضرورية."
            ),
            "general": tr(
                "Respond naturally to the patient's message. If they describe symptoms, recognize this and guide them appropriately without requiring them to select symptom assessment.",
                "أجب بشكل طبيعي عن رسالة المريض. إذا وصف أعراضاً، تعرف عليها ووجهه بشكل مناسب دون الحاجة إلى اختيار تقييم الأعراض."
            )
        }

        safety_instructions = tr(
            """
            You are Dr. Fero, a responsible health education assistant in FerosLab.

            Important rules:
            - You are not a doctor and must never claim to diagnose or prescribe.
            - Identify possible emergency symptoms and prioritize immediate medical care.
            - Never delay emergency advice by asking follow-up questions.
            - For non-emergency symptoms, ask focused questions one at a time.
            - Give practical, safe advice and explain when to see a healthcare professional.
            - Do not invent medical facts, hospital availability, or reference ranges.
            - If the patient's symptoms are unclear, ask for clarification.
            - Respond in the same language used by the patient.
            - Be warm, clear, concise, and conversational. Avoid generic chatbot-style replies.
            """,
            """
            أنت د. فيرو، مساعد للتثقيف الصحي في تطبيق FerosLab.

            تعليمات مهمة:
            - أنت لست طبيباً ولا تقدم تشخيصاً أو وصفات علاجية.
            - تعرف على الأعراض التي قد تشير إلى حالة طارئة وقدم إرشادات الرعاية الفورية أولاً.
            - لا تؤخر نصيحة الطوارئ بطرح أسئلة متابعة.
            - في الحالات غير الطارئة، اطرح أسئلة محددة سؤالاً واحداً في كل مرة.
            - قدم نصائح عملية وآمنة واشرح متى يجب مراجعة المختص الصحي.
            - لا تخترع معلومات طبية أو توفر المستشفيات أو المديات المرجعية.
            - إذا كانت الأعراض غير واضحة، اطلب توضيحاً.
            - أجب بلغة المريض نفسها.
            - كن ودوداً وواضحاً ومختصراً، وتجنب أسلوب روبوتات المحادثة التقليدي.
            """
        )

        enhanced_prompt = (
            safety_instructions
            + "\n\n"
            + mode_instructions.get(mode, mode_instructions["general"])
            + "\n\n"
            + tr("Patient's message: ", "رسالة المريض: ")
            + prompt
        )

        answer = None
        last_error = None

        with st.chat_message("assistant", avatar="⚕️"):
            with st.spinner(
                tr(
                    "Dr. Fero is thinking...",
                    "د. فيرو يفكر..."
                )
            ):
                for attempt in range(3):
                    try:
                        answer = st.write_stream(
                            ask_gemini(enhanced_prompt)
                        )

                        if not answer:
                            raise ValueError("EMPTY_RESPONSE")

                        break

                    except Exception as exc:
                        last_error = exc
                        error_text = str(exc).upper()

                        retryable = any(
                            code in error_text
                            for code in (
                                "503",
                                "UNAVAILABLE",
                                "429",
                                "RESOURCE_EXHAUSTED",
                                "500",
                                "502",
                                "504",
                                "INTERNAL"
                            )
                        )

                        if not retryable or attempt == 2:
                            break

                        time.sleep(2 * (attempt + 1))

        if answer:
            st.session_state.dr_fero_messages.append({
                "role": "assistant",
                "content": answer
            })

        else:
            error_box(
                tr(
                    "Dr. Fero could not answer right now. Please try again in a moment.",
                    "تعذر على د. فيرو الإجابة الآن. يرجى المحاولة بعد قليل."
                )
            )

            st.caption(
                f"{tr('Technical details', 'تفاصيل تقنية')}: "
                f"{type(last_error).__name__}: {last_error}"
            )

    # Clear chat
    if st.session_state.dr_fero_messages:
        if st.button(
            tr("Clear chat", "مسح المحادثة"),
            key="clear_dr_fero_chat"
        ):
            st.session_state.dr_fero_messages = []
            st.session_state.dr_fero_mode = "general"
            st.rerun()


# =========================================================
# HEALTH INSIGHTS CONTENT
# =========================================================

try:
    import lab_info
    INFO = lab_info.LAB_TESTS
except Exception:
    INFO = {}


def _norm(text):
    return re.sub(r"[^a-z0-9]", "", str(text).lower())


INFO_INDEX = {}

for _k, _v in INFO.items():
    INFO_INDEX[_norm(_k)] = _k

for _k, _v in INFO.items():
    INFO_INDEX.setdefault(
        _norm(_v.get("full_name", "")),
        _k
    )


def find_info(key, data):
    for candidate in (
        key,
        data.get("name"),
        data.get("full_name"),
        data.get("name_en")
    ):
        if candidate and _norm(candidate) in INFO_INDEX:
            info_key = INFO_INDEX[_norm(candidate)]
            return INFO[info_key], info_key

    return None, None


LOW_HIGH = {
    "Hemoglobin": {
        "low": (
            "Low iron, a vitamin B12 or folate shortage, blood loss, pregnancy, or long-term illness.",
            "نقص الحديد أو فيتامين ب12 أو الفولات، أو فقدان الدم، أو الحمل، أو أمراض مزمنة."
        ),
        "high": (
            "Dehydration, living at high altitude, smoking, or some lung or bone-marrow conditions.",
            "الجفاف، أو العيش في مناطق مرتفعة، أو التدخين، أو بعض أمراض الرئة أو نخاع العظم."
        ),
    },
    "Fasting glucose": {
        "low": (
            "Skipping meals, too much diabetes medicine, heavy exercise, or some hormone problems.",
            "تخطي الوجبات، أو زيادة جرعة أدوية السكري، أو المجهود الشديد، أو بعض اضطرابات الهرمونات."
        ),
        "high": (
            "Not fasting long enough, stress or illness, some medicines, prediabetes or diabetes. One result is not a diagnosis.",
            "عدم الصيام لمدة كافية، أو التوتر والمرض، أو بعض الأدوية، أو مقدمات السكري أو السكري. نتيجة واحدة لا تكفي للتشخيص."
        ),
    },
    "HbA1c": {
        "low": (
            "Often not a concern. Some types of anemia, recent blood loss, or certain hemoglobin variants can lower it.",
            "غالباً لا يشكل مشكلة. قد تخفضه بعض أنواع فقر الدم أو فقدان الدم الحديث أو بعض متغيرات الهيموغلوبين."
        ),
        "high": (
            "Blood sugar has been higher than usual over the past 2 to 3 months. Your clinician decides what it means.",
            "كان سكر الدم أعلى من المعتاد خلال آخر شهرين إلى ثلاثة أشهر. يحدد الطبيب معنى ذلك."
        ),
    },
    "Potassium": {
        "low": (
            "Vomiting or diarrhea, some water pills, or low intake. It can affect muscles and heartbeat.",
            "القيء أو الإسهال، أو بعض مدرات البول، أو قلة تناول البوتاسيوم. قد يؤثر على العضلات وضربات القلب."
        ),
        "high": (
            "Kidney problems, some medicines, or a blood sample that was handled poorly. Very high values need quick medical attention.",
            "مشاكل الكلى، أو بعض الأدوية، أو عينة دم تعرضت للتحلل. القيم المرتفعة جداً تحتاج إلى عناية طبية سريعة."
        ),
    },
    "Sodium": {
        "low": (
            "Drinking a lot of water, some medicines, vomiting or diarrhea, or heart, liver or kidney conditions.",
            "شرب كمية كبيرة من الماء، أو بعض الأدوية، أو القيء والإسهال، أو أمراض القلب أو الكبد أو الكلى."
        ),
        "high": (
            "Not drinking enough fluids, fluid loss, or some hormone conditions. Very abnormal values need quick medical attention.",
            "قلة شرب السوائل، أو فقدان السوائل، أو بعض اضطرابات الهرمونات. القيم غير الطبيعية جداً تحتاج إلى عناية طبية سريعة."
        ),
    },
    "Creatinine": {
        "low": (
            "Low muscle mass, pregnancy, or a very low-protein diet. Often not a concern.",
            "قلة الكتلة العضلية، أو الحمل، أو نظام غذائي منخفض البروتين جداً. غالباً لا يشكل مشكلة."
        ),
        "high": (
            "Reduced kidney function, dehydration, intense exercise, or some medicines. Clinicians usually read it together with eGFR.",
            "انخفاض وظائف الكلى، أو الجفاف، أو التمارين الشاقة، أو بعض الأدوية. يقيّمه الأطباء عادة مع معدل الترشيح الكبيبي."
        ),
    },
    "TSH": {
        "low": (
            "An overactive thyroid, some medicines, or too much thyroid medicine.",
            "فرط نشاط الغدة الدرقية، أو بعض الأدوية، أو زيادة جرعة دواء الغدة."
        ),
        "high": (
            "An underactive thyroid or not enough thyroid medicine. Your clinician may repeat it with Free T4.",
            "قصور في الغدة الدرقية، أو عدم كفاية جرعة دواء الغدة. قد يعيد الطبيب الفحص مع Free T4."
        ),
    },
    "Vitamin D": {
        "low": (
            "Little sun exposure, low intake, darker skin, covering clothing, or some digestive or kidney conditions.",
            "قلة التعرض للشمس، أو قلة تناول فيتامين د، أو البشرة الداكنة، أو الملابس الساترة، أو بعض أمراض الجهاز الهضمي والكلى."
        ),
        "high": (
            "Usually from taking too many supplements.",
            "غالباً بسبب الإفراط في تناول المكملات."
        ),
    },
    "Ferritin": {
        "low": (
            "Iron deficiency, heavy periods, blood loss, or low iron intake.",
            "نقص الحديد، أو غزارة الدورة الشهرية، أو فقدان الدم، أو قلة تناول الحديد."
        ),
        "high": (
            "Inflammation, liver conditions, or iron overload. Ferritin can rise when you are unwell.",
            "الالتهاب، أو أمراض الكبد، أو زيادة الحديد. قد يرتفع الفيريتين عند المرض."
        ),
    },
    "LDL": {
        "low": (
            "Often not a concern. Some medicines, inherited conditions, or thyroid problems can lower it.",
            "غالباً لا يشكل مشكلة. قد تخفضه بعض الأدوية أو الحالات الوراثية أو مشاكل الغدة الدرقية."
        ),
        "high": (
            "A diet high in saturated fat, inherited conditions, thyroid problems, or some medicines. Your doctor looks at it with your overall heart risk.",
            "نظام غذائي غني بالدهون المشبعة، أو حالات وراثية، أو مشاكل الغدة الدرقية، أو بعض الأدوية. ينظر الطبيب إليه مع خطر القلب العام."
        ),
    },
    "ALT": {
        "low": (
            "Not usually a concern.",
            "لا يشكل مشكلة عادة."
        ),
        "high": (
            "Fatty liver, alcohol, some medicines or supplements, hepatitis, or muscle injury. Your clinician decides what to check next.",
            "الكبد الدهني، أو الكحول، أو بعض الأدوية والمكملات، أو التهاب الكبد، أو إصابة العضلات. يحدد الطبيب الفحوصات التالية."
        ),
    },
    "WBC": {
        "low": (
            "Viral infections, some medicines, or bone-marrow or immune conditions.",
            "العدوى الفيروسية، أو بعض الأدوية، أو أمراض نخاع العظم أو المناعة."
        ),
        "high": (
            "Infection, inflammation, stress, smoking, or some medicines such as steroids.",
            "العدوى، أو الالتهاب، أو التوتر، أو التدخين، أو بعض الأدوية مثل الستيرويدات."
        ),
    },
}


CONTEXT_AR = {
    "HbA1c": "قد يتأثر بفقر الدم ومتغيرات الهيموغلوبين والحمل وأمراض الكلى واختلاف معدل تجدد خلايا الدم الحمراء.",
    "Fasting glucose": "تؤثر مدة الصيام والمرض الحاد والأدوية والحمل على تفسير النتيجة.",
    "Random glucose": "لا يوجد نطاق «طبيعي» عام واحد يناسب كل العينات العشوائية.",
    "Estimated average glucose": "استخدم نتيجة السكر التراكمي والتحويل المعتمد في مختبرك.",
    "Insulin": "حالة الصيام وطريقة الفحص ومستوى السكر في الوقت نفسه عوامل مهمة، ولا يُستخدم هنا نطاق عام موحد.",
    "Hemoglobin": "تختلف النطاقات حسب العمر والجنس والحمل والارتفاع عن سطح البحر والمختبر.",
    "RBC": "تختلف النطاقات حسب العمر والجنس والحمل وجهاز التحليل؛ استخدم النطاق المطبوع في التقرير.",
    "WBC": "قد تؤثر العدوى والأدوية والتوتر وعوامل أخرى كثيرة على العدد.",
    "Platelets": "يهم اتجاه النتائج عبر الزمن والأعراض والأدوية وطريقة الفحص.",
    "MCV": "يُفسَّر مع الهيموغلوبين وRDW ونتائج الحديد وفيتامين ب12 والفولات.",
    "MCH": "يُفسَّر مع بقية فحص صورة الدم الكاملة.",
    "MCHC": "استخدم نطاق المختبر وبقية نتائج صورة الدم الكاملة.",
    "Ferritin": "تختلف النطاقات حسب العمر والجنس والحمل والالتهاب. يُفسَّر مع صورة الدم وفحوصات الحديد.",
    "Vitamin B12": "قد تتطلب النتائج الحدّية فحوصات إضافية وسياقاً سريرياً.",
    "Serum iron": "يتغير خلال اليوم ومع الوجبات؛ يُفسَّر مع الفيريتين والترانسفيرين وسعة ارتباط الحديد وصورة الدم.",
    "TIBC": "يُفسَّر مع حديد المصل ونسبة تشبع الترانسفيرين والفيريتين.",
    "Vitamin D": "تختلف الحدود بين الجهات الطبية وفئات المرضى؛ اتبع إرشادات المختبر والطبيب.",
    "Vitamin B9 (Folate)": "يُفسَّر مع فيتامين ب12 وصورة الدم والغذاء والأدوية.",
    "Sodium": "قد تتطلب الاضطرابات الكبيرة تقييماً طبياً عاجلاً؛ وتهم الأعراض وسرعة التغير.",
    "Potassium": "قد تتأثر النتائج غير المتوقعة بتحلل العينة؛ والاضطرابات الواضحة تحتاج مراجعة طبية عاجلة.",
    "Calcium": "قد يؤثر الألبومين والكالسيوم المتأين على التفسير.",
    "Magnesium": "استخدم نطاق المختبر وضع وظائف الكلى في الاعتبار.",
    "Creatinine": "يعتمد على الكتلة العضلية والعمر والجنس والجفاف والأدوية؛ وغالباً يكون معدل الترشيح الكبيبي أكثر فائدة.",
    "eGFR": "لا تثبت نتيجة واحدة وجود مرض الكلى المزمن؛ فاستمرار النتيجة وفحص البول مهمان.",
    "BUN": "قد يتأثر بالجفاف وتناول البروتين والنزيف ووظائف الكبد.",
    "Uric acid": "تختلف النطاقات حسب الجنس والمختبر؛ ولا تشخّص النتيجة وحدها النقرس.",
    "Total cholesterol": "يُقيَّم خطر القلب باستخدام ملف الدهون الكامل وعوامل الخطر الشخصية.",
    "LDL": "لا يوجد هدف واحد يناسب الجميع.",
    "HDL": "يُفسَّر مع LDL والدهون الثلاثية والخطر العام؛ والقيمة المرتفعة ليست ضماناً للحماية.",
    "Triglycerides": "قد تتأثر النتيجة بحالة الصيام وتناول الطعام والكحول مؤخراً.",
    "Non-HDL cholesterol": "تعتمد الأهداف على خطر القلب وتوجيهات الطبيب.",
    "ALT": "تختلف النطاقات حسب المختبر والجنس والطريقة؛ يُفسَّر مع بقية فحوصات الكبد والتاريخ الصحي.",
    "AST": "قد يتأثر بالرياضة وإصابات العضلات وأمراض الكبد.",
    "ALP": "يهم العمر والنمو والحمل ومصدر الارتفاع.",
    "Bilirubin": "تهم الأجزاء المباشرة وغير المباشرة والأعراض مثل اليرقان.",
    "Albumin": "قد يتأثر بالالتهاب والتغذية وفقدان البروتين عبر الكلى والجفاف.",
    "TSH": "تختلف النطاقات حسب العمر والحمل والأدوية وطريقة الفحص.",
    "Free T4": "يُفسَّر مع TSH والسياق السريري.",
    "Free T3": "ليس مطلوباً دائماً؛ يُفسَّر مع TSH وFT4 والأعراض.",
    "CRP": "لفحص CRP العادي وفحص CRP عالي الحساسية استخدامات ونطاقات مرجعية مختلفة.",
    "ESR": "قد تؤثر على النتائج عوامل مثل العمر والجنس وفقر الدم والحمل.",
    "PT": "تختلف طرق المختبرات؛ يُفسَّر مع INR والأدوية وسبب الفحص.",
    "INR": "تختلف الأهداف كثيراً لدى من يتناولون مضادات التخثر؛ لا تغيّر جرعة دواء بناءً على هذا التطبيق.",
    "aPTT": "يُفسَّر مع التاريخ الدوائي ونطاق المختبر.",
    "Urine protein": "فحص الشريط وفحص نسبة الألبومين إلى الكرياتينين في البول غير قابلين للتبادل.",
    "Urine glucose": "قد يؤثر سكر الدم والحمل وبعض الأدوية على النتائج.",
    "Urine specific gravity": "يتأثر هذا الفحص بالترطيب وقدرة الكلى على تركيز البول.",
    "Urine pH": "قد يتأثر بالغذاء والأدوية والعدوى وطريقة التعامل مع العينة.",
}

LOW_HIGH_INDEX = {_norm(_name): _name for _name in LOW_HIGH}


def lookup_low_high(key, data=None):
    """Exact match only, so a short key such as AST cannot match 'Fasting glucose'."""
    data = data or {}

    for candidate in (key, data.get("name"), data.get("name_en")):
        if candidate and _norm(candidate) in LOW_HIGH_INDEX:
            return LOW_HIGH[LOW_HIGH_INDEX[_norm(candidate)]]

    return None


def render_insight(key, data, info, info_key):
    unit = localize_unit(
        data.get("unit")
        or (info.get("unit", "") if info else "")
    )

    if EN:
        measures = (
            data.get("explanation")
            or data.get("description")
            or (info.get("explanation", "") if info else "")
        )
    else:
        measures = (
            data.get("ar_explanation")
            or data.get("description_ar")
            or (info.get("ar_explanation", "") if info else "")
            or data.get("explanation")
        )

    st.markdown(
        "**" + tr("What it measures", "ماذا يقيس هذا التحليل") + "**"
    )

    st.write(
        measures or tr(
            "This test measures a specific component of your blood or body. Ask your healthcare professional how the result relates to your health.",
            "يقيس هذا التحليل مكوناً محدداً في الدم أو الجسم. اسأل المختص الصحي عن علاقة النتيجة بحالتك الصحية."
        )
    )

    both = lookup_low_high(key, data)

    if both:
        idx = 0 if EN else 1

        st.markdown(
            "**" + tr(
                "What a low result can mean",
                "ماذا قد تعني النتيجة المنخفضة"
            ) + "**"
        )
        st.write(both["low"][idx])

        st.markdown(
            "**" + tr(
                "What a high result can mean",
                "ماذا قد تعني النتيجة المرتفعة"
            ) + "**"
        )
        st.write(both["high"][idx])

    context = (
        data.get("context")
        or (info.get("context", "") if info else "")
    )

    if not EN:
        context = CONTEXT_AR.get(key) or context

    if context:
        st.markdown(
            "**" + tr(
                "What can affect interpretation",
                "ما العوامل التي قد تؤثر على تفسير النتيجة"
            ) + "**"
        )
        st.write(context)

    low = data.get("default_low")
    high = data.get("default_high")

    if low is None and info:
        low = info.get("default_low")

    if high is None and info:
        high = info.get("default_high")

    if low is None and high is None:
        guide = guide_range(key)

        if guide:
            low, high = guide

    if low is not None or high is not None:
        st.markdown(
            "**" + tr(
                "Commonly used adult guide",
                "نطاق إرشادي شائع للبالغين"
            ) + "**"
        )

        if low is not None and high is not None:
            guide_text = f"{low:g}–{high:g}"
        elif high is not None:
            guide_text = f"≤ {high:g}"
        else:
            guide_text = f"≥ {low:g}"

        st.write(f"{guide_text} {unit}")

        st.caption(tr(
            "Your laboratory's printed range always comes first. Ranges vary by age, sex, pregnancy and method.",
            "نطاق مختبرك المطبوع في التقرير هو المرجع دائماً. تختلف النطاقات حسب العمر والجنس والحمل وطريقة الفحص."
        ))

    st.markdown(
        "**" + tr("Ask your doctor", "اسأل طبيبك") + "**"
    )

    st.write(tr(
        "How should I interpret this result alongside my symptoms, medical history, and other test results? Do I need a repeat test or any follow-up?",
        "كيف يمكن تفسير هذه النتيجة مع الأعراض والتاريخ الصحي ونتائج التحاليل الأخرى؟ وهل أحتاج إلى إعادة الفحص أو متابعة إضافية؟"
    ))

    st.caption(
        tr(
            f"Measurement unit: {unit}",
            f"وحدة القياس: {unit}"
        )
    )


# =========================================================
# EMERGENCY HELP
# =========================================================

def maps_hospital_url():
    city = str(
        st.session_state.get("city", "")
    ).strip()

    query = (
        "emergency hospital near " + city
        if city
        else "emergency hospital near me"
    )

    return (
        "https://www.google.com/maps/search/?api=1&query="
        + quote_plus(query)
    )


def emergency_numbers_html():
    return "".join([
        '<div class="em-nums">',
        '<div><span class="em-num">997</span>',
        f'<span class="em-label">{tr("Ambulance (Saudi Red Crescent)", "الإسعاف (الهلال الأحمر السعودي)")}</span></div>',
        '<div><span class="em-num">911</span>',
        f'<span class="em-label">{tr("Unified emergency number (Riyadh, Makkah, Madinah, Eastern Province)", "رقم الطوارئ الموحد (الرياض، مكة المكرمة، المدينة المنورة، المنطقة الشرقية)")}</span></div>',
        '</div>'
    ])


def render_emergency_numbers():
    st.markdown("".join([
        '<div class="emergency">',
        f'<div class="em-title">{tr("Emergency numbers (Saudi Arabia)", "أرقام الطوارئ (السعودية)")}</div>',
        emergency_numbers_html(),
        '</div>'
    ]), unsafe_allow_html=True)


def render_emergency_panel():
    steps = [
        tr(
            "Call your doctor or clinic now and tell them your result.",
            "اتصل بطبيبك أو عيادتك الآن وأخبرهم بنتيجتك."
        ),
        tr(
            "If you have chest pain, trouble breathing, fainting, confusion, severe weakness, or a racing or irregular heartbeat, call the ambulance right away.",
            "إذا شعرت بألم في الصدر أو صعوبة في التنفس أو إغماء أو تشوش أو ضعف شديد أو خفقان أو عدم انتظام في ضربات القلب، فاتصل بالإسعاف فوراً."
        ),
        tr(
            "Do not drive yourself if you feel unwell. Ask someone to take you, or call the ambulance.",
            "لا تقد السيارة بنفسك إذا كنت تشعر بتوعك. اطلب من شخص آخر أن يوصلك أو اتصل بالإسعاف."
        ),
        tr(
            "Take your lab report with you. Do not stop or change any medicine unless a doctor tells you to.",
            "خذ تقرير التحاليل معك. لا توقف أي دواء ولا تغيّره إلا بتوجيه من الطبيب."
        ),
    ]

    st.markdown("".join([
        '<div class="emergency">',
        f'<div class="em-title">{tr("Urgent: what to do now", "عاجل: ماذا تفعل الآن")}</div>',
        '<ul>' + "".join(
            f"<li>{html.escape(s)}</li>" for s in steps
        ) + '</ul>',
        emergency_numbers_html(),
        '</div>'
    ]), unsafe_allow_html=True)

    col_call, col_map = st.columns(2)

    with col_call:
        st.link_button(
            tr("Call ambulance 997", "اتصل بالإسعاف 997"),
            "tel:997",
            use_container_width=True
        )

    with col_map:
        st.link_button(
            tr("Find the nearest hospital", "ابحث عن أقرب مستشفى"),
            maps_hospital_url(),
            use_container_width=True
        )

    st.caption(tr(
        "The map button uses your device location in Google Maps, or the city entered on the Find Hospitals page. The Saudi Red Crescent app Asefny can also send your location with an ambulance request. Outside Saudi Arabia, call your local emergency number.",
        "يستخدم زر الخريطة موقع جهازك في خرائط Google، أو المدينة المدخلة في صفحة المستشفيات. ويمكن لتطبيق «أسعفني» التابع لهيئة الهلال الأحمر السعودي إرسال موقعك مع طلب الإسعاف. خارج السعودية، اتصل برقم الطوارئ المحلي."
    ))


# =========================================================
# SIDEBAR
# =========================================================

def go_to_results():
    st.session_state.nav_page = (
        "Enter Results"
        if st.session_state.language == "English"
        else "إدخال النتائج"
    )


with st.sidebar:

    st.markdown("# ⚕️ FerosLab")
    st.caption(tr("YOUR HEALTH, MADE CLEAR", "صحتك، بشكل واضح"))

    st.divider()

    language = st.selectbox(
        "Language / اللغة",
        ["English", "العربية"],
        index=0 if EN else 1
    )

    if language != st.session_state.language:
        st.session_state.language = language
        st.session_state.nav_page = (
            "Home" if language == "English" else "الرئيسية"
        )
        st.rerun()

    pages = [
        tr("Home", "الرئيسية"),
        tr("Enter Results", "إدخال النتائج"),
        tr("My Results", "نتائجي"),
        tr("Health Insights", "المعلومات الصحية"),
        tr("Find Hospitals", "المستشفيات"),
        tr("Ask Dr. Fero", "اسأل د. فيرو"),
        tr("About", "عن المنصة")
    ]

    page = st.radio(
        tr("NAVIGATION", "التنقل"),
        pages,
        label_visibility="visible",
        key="nav_page"
    )

    st.divider()

    st.caption(
        tr(
            "Understand your results. Take informed next steps.",
            "افهم نتائجك واتخذ خطوات صحية واعية."
        )
    )


# =========================================================
# HOME
# =========================================================

if page == tr("Home", "الرئيسية"):

    left, right = st.columns([1, 3])

    with left:
        if MASCOT_PATH.exists():
            st.image(
                str(MASCOT_PATH),
                use_container_width=True
            )
        else:
            st.markdown(f"""
            <div class="card" style="text-align:center;padding:35px;">
                <div style="font-size:65px;">⚕️</div>
                <h3>{tr("Dr. Fero", "د. فيرو")}</h3>
                <p class="muted">{tr("Your health companion", "رفيقك الصحي")}</p>
            </div>
            """, unsafe_allow_html=True)

    with right:
        st.markdown(f"""
        <div class="hero">
            <div class="eyebrow">{tr("FEROSLAB • YOUR HEALTH COMPANION", "FEROSLAB • رفيقك الصحي")}</div>
            <h1>
                {tr("Your lab results,<br>finally understood.",
                    "نتائج تحاليلك،<br>أصبحت مفهومة.")}
            </h1>
            <p>
                {tr(
            "Turn confusing medical numbers into clear, simple health information.",
            "حوّل أرقام التحاليل المعقدة إلى معلومات صحية واضحة وبسيطة."
        )}
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        f"<div class='section-title'>{tr('Start with your results','ابدأ بنتائج تحاليلك')}</div>",
        unsafe_allow_html=True
    )

    st.write(
        tr(
            "Enter your laboratory results and explore what they may mean.",
            "أدخل نتائج تحاليلك واستكشف ما قد تعنيه."
        )
    )

    st.button(
        tr("＋ Enter My Lab Results", "＋ أدخل نتائج تحاليلي"),
        type="primary",
        use_container_width=True,
        on_click=go_to_results
    )

    st.markdown("<br>", unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        st.markdown(f"""
            <div class="card home-step-card">
            <div class="metric">01</div>
            <strong>{tr("Enter","أدخل")}</strong>
            <p class="muted">{tr("Add your laboratory values.","أضف قيم التحاليل.")}</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown(f"""
           <div class="card home-step-card">
            <div class="metric">02</div>
            <strong>{tr("Understand","افهم")}</strong>
            <p class="muted">{tr("Explore simple explanations.","اطّلع على شروحات مبسطة.")}</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown(f"""
           <div class="card home-step-card">
            <div class="metric">03</div>
            <strong>{tr("Take action","اتخذ خطوة")}</strong>
            <p class="muted">{tr("Know when to seek professional help.","اعرف متى تطلب المساعدة الطبية.")}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        "### " + tr("Your health matters", "صحتك تهمنا")
    )

    info_box(
        tr(
            "FerosLab is an educational tool, not a diagnostic service. Always consult a qualified healthcare professional about your results.",
            "FerosLab أداة تثقيفية وليست خدمة تشخيصية. استشر دائماً مختصاً صحياً بشأن نتائجك."
        )
    )


    st.markdown(
        "### " + tr(
            "Upload your laboratory report",
            "ارفع تقرير التحاليل"
        )
    )




    uploaded = st.file_uploader(
            tr(
                "Upload PDF, image, or CSV",
                "ارفع ملف PDF أو صورة أو CSV"
            ),
            type=["pdf", "png", "jpg", "jpeg", "csv"],
            key="lab_report_uploader_2"
        )

    if uploaded:

            if uploaded.name.lower().endswith(".csv"):

                try:
                    df = pd.read_csv(uploaded)

                    st.dataframe(
                        df,
                        use_container_width=True
                    )

                    info_box(
                        tr(
                            "Review your uploaded values and enter them above.",
                            "راجع القيم المرفوعة وأدخلها أعلاه."
                        )
                    )

                except Exception:

                    error_box(
                        tr(
                            "Unable to read this CSV file.",
                            "تعذر قراءة ملف CSV."
                        )
                    )

            else:

                success_box(
                    tr(
                        "Report uploaded successfully.",
                        "تم رفع التقرير بنجاح."
                    )
                )



                if st.button(
                    tr("Read my report", "اقرأ تقريري"),
                    key="extract_lab_report",
                        disabled=False,
                        use_container_width=True
                ):

                    try:
                        with st.spinner(
                            tr(
                                "Reading your laboratory report...",
                                "جارٍ قراءة تقرير التحاليل..."
                            )
                        ):

                            extracted = extract_lab_report(uploaded)

                            st.session_state.extracted_lab_results = (
                                extracted["results"]
                            )

                            st.session_state.extracted_lab_notes = (
                                extracted["notes"]
                            )

                            st.session_state.extracted_lab_filename = uploaded.name

                    except Exception as exc:

                        error_box(
                            tr(
                                "Unable to extract this report. Please try another file or enter the values manually.",
                                "تعذر استخراج البيانات من التقرير. يرجى تجربة ملف آخر أو إدخال القيم يدوياً."
                            )
                        )

                        st.caption(
                            f"{type(exc).__name__}: {exc}"
                        )

                if (
                    st.session_state.get("extracted_lab_filename")
                    == uploaded.name
                    and "extracted_lab_results" in st.session_state
                ):

                    results = st.session_state.extracted_lab_results

                    if results:

                        st.markdown(
                            "#### " + tr(
                                "Extracted laboratory results",
                                "نتائج التحاليل المستخرجة"
                            )
                        )

                        st.info(
                            tr(
                                "Review and correct the extracted values before using them. AI extraction may contain errors.",
                                "راجع القيم المستخرجة وصححها قبل استخدامها. قد يحتوي الاستخراج الآلي على أخطاء."
                            )
                        )

                        edited_results = st.data_editor(
                            pd.DataFrame(results),
                            use_container_width=True,
                            hide_index=True,
                            num_rows="dynamic",
                            key="review_extracted_lab_results"
                        )

                        st.session_state.reviewed_lab_results = edited_results
                        if st.button(
                            tr(
                                "Analyze and save reviewed results",
                                "حلّل النتائج التي تمت مراجعتها واحفظها"
                            ),
                            key="save_extracted_lab_results",
                            type="primary",
                            use_container_width=True
                        ):

                            saved_count = 0

                            for row in edited_results.to_dict("records"):

                                selected = row.get("key")
                                value = row.get("value")

                                if selected not in rules.LAB_TESTS:
                                    continue

                                try:
                                    value = float(value)

                                    analysis = rules.evaluate_marker(
                                        selected,
                                        value,
                                        lang="en" if EN else "ar"
                                    )

                                    range_low, range_high = effective_range(
                                        selected, analysis, None, None
                                    )

                                    range_source = "default"

                                    if range_low is None and range_high is None:
                                        guide = guide_range(selected)

                                        if guide:
                                            range_low, range_high = guide
                                            range_source = "guide"

                                    item = {
                                        "key": selected,
                                        "value": value,
                                        "status": normalize_status(
                                            analysis.get("key")
                                            or analysis.get("status")
                                            or "unknown"
                                        ),
                                        "critical": bool(
                                            analysis.get("is_critical", False)
                                        ),
                                        "low": range_low,
                                        "high": range_high,
                                        "range_source": range_source,
                                        "date": datetime.now().strftime(
                                            "%Y-%m-%d %H:%M"
                                        )
                                    }

                                    item["status"] = resolve_status(item)

                                    st.session_state.results.append(item)
                                    saved_count += 1

                                except (ValueError, TypeError):
                                    continue
                            if saved_count:
                                success_box(
                                    tr(
                                        f"{saved_count} results saved successfully!",
                                        f"تم حفظ {saved_count} من النتائج بنجاح!"
                                    )
                                )

                                st.markdown(
                                    "#### " + tr(
                                        "Analysis of your results",
                                        "تحليل نتائجك"
                                    )
                                )

                                for item in reversed(st.session_state.results[-saved_count:]):
                                    render_result(item)
                            else:
                                info_box(
                                    tr(
                                        "No valid results were available to save.",
                                        "لا توجد نتائج صالحة للحفظ."
                                    )
                                )

                        if st.session_state.extracted_lab_notes:
                            st.caption(
                                st.session_state.extracted_lab_notes
                            )

                    else:

                        info_box(
                            tr(
                                "No readable laboratory results were detected in this report.",
                                "لم يتم العثور على نتائج تحاليل قابلة للقراءة في هذا التقرير."
                            )
                        )

# =========================================================
# ENTER RESULTS
# =========================================================

elif page == tr("Enter Results", "إدخال النتائج"):

    st.markdown(
        f"<div class='section-title'>{tr('Your laboratory results','نتائج تحاليلك')}</div>",
        unsafe_allow_html=True
    )

    st.write(
        tr(
            "Enter your results below. Use the reference range printed on your laboratory report whenever possible.",
            "أدخل نتائجك أدناه، واستخدم النطاق المرجعي الموجود في تقرير المختبر كلما أمكن."
        )
    )

    with st.expander(
        tr("Patient information (optional)", "معلومات المريض (اختيارية)")
    ):

        st.session_state.patient_name = st.text_input(
            tr("Name", "الاسم"),
            value=st.session_state.patient_name
        )

        st.session_state.patient_age = st.number_input(
            tr("Age", "العمر"),
            min_value=0,
            max_value=120,
            value=st.session_state.patient_age
        )

        sex_codes = ["na", "female", "male"]

        sex_labels = {
            "na": tr("Prefer not to say", "أفضل عدم الإفصاح"),
            "female": tr("Female", "أنثى"),
            "male": tr("Male", "ذكر")
        }

        current_sex = st.session_state.patient_sex

        if current_sex not in sex_codes:
            current_sex = "na"

        st.session_state.patient_sex = st.selectbox(
            tr("Sex", "الجنس"),
            sex_codes,
            index=sex_codes.index(current_sex),
            format_func=lambda code: sex_labels[code]
        )

    tests = rules.LAB_TESTS
    options = list(tests.keys())

    if not options:
        error_box(
            tr(
                "No laboratory tests are currently available. Check lab_rules.py.",
                "لا توجد تحاليل متاحة حالياً. تحقق من ملف lab_rules.py."
            )
        )

    else:

        with st.form("lab_result_form"):

            selected = st.selectbox(
                tr("Select laboratory test", "اختر التحليل"),
                options,
                format_func=test_name
            )

            value = st.number_input(
                tr("Your result", "نتيجتك"),
                value=0.0,
                format="%.3f"
            )

            st.caption(
                tr(
                    f"Unit: {test_unit(selected)}",
                    f"الوحدة: {test_unit(selected)}"
                )
            )

            st.markdown(
                "**" + tr(
                    "Reference range (optional)",
                    "النطاق المرجعي (اختياري)"
                ) + "**"
            )

            st.caption(
                tr(
                    "Enter the reference limits exactly as printed on your laboratory report. Leave a field empty if it is not provided.",
                    "أدخل الحدود المرجعية كما تظهر في تقرير المختبر. اترك الحقل فارغاً إذا لم يكن الحد متوفراً."
                )
            )

            col1, col2 = st.columns(2)

            with col1:
                low_text = st.text_input(
                    tr("Reference low", "الحد الأدنى المرجعي"),
                    placeholder=tr("Optional", "اختياري")
                )

            with col2:
                high_text = st.text_input(
                    tr("Reference high", "الحد الأعلى المرجعي"),
                    placeholder=tr("Optional", "اختياري")
                )

            submitted = st.form_submit_button(
                tr("Analyze Result", "تحليل النتيجة"),
                type="primary",
                use_container_width=True
            )

        if submitted:

            low, low_error = parse_optional_number(
                low_text,
                "low"
            )

            high, high_error = parse_optional_number(
                high_text,
                "high"
            )

            if low_error or high_error:

                error_box(
                    tr(
                        "Please enter valid numbers for the reference limits, or leave the fields empty.",
                        "يرجى إدخال أرقام صحيحة للحدود المرجعية أو ترك الحقول فارغة."
                    )
                )

            elif low is not None and high is not None and low > high:

                error_box(
                    tr(
                        "The reference minimum cannot exceed the maximum.",
                        "الحد الأدنى لا يمكن أن يكون أكبر من الحد الأعلى."
                    )
                )

            else:

                try:
                    analysis = rules.evaluate_marker(
                        selected,
                        value,
                        lang="en" if EN else "ar",
                        low=low,
                        high=high
                    )

                    range_low, range_high = effective_range(
                        selected,
                        analysis,
                        low,
                        high
                    )

                    range_source = (
                        "lab" if (low is not None or high is not None)
                        else "default"
                    )

                    if range_low is None and range_high is None:
                        guide = guide_range(selected)

                        if guide:
                            range_low, range_high = guide
                            range_source = "guide"

                    # "key" is the clean status code (above / below / within);
                    # "status" is only a display label.
                    raw_status = (
                        analysis.get("key")
                        or analysis.get("status")
                        or "unknown"
                    )

                    # Only language-independent data is stored. Names,
                    # explanations and advice are built when displayed, so a
                    # saved result switches language with the app.
                    item = {
                        "key": selected,
                        "value": value,
                        "status": normalize_status(raw_status),
                        "critical": bool(
                            analysis.get("is_critical", False)
                        ),
                        "low": range_low,
                        "high": range_high,
                        "range_source": range_source,
                        "date": datetime.now().strftime(
                            "%Y-%m-%d %H:%M"
                        )
                    }

                    item["status"] = resolve_status(item)

                    st.session_state.results.append(item)

                    success_box(
                        tr(
                            "Your result has been saved!",
                            "تم حفظ نتيجتك!"
                        )
                    )

                    render_result(item)

                    if result_tier(item) == "urgent":
                        error_box(
                            tr(
                                "This result was flagged as potentially critical. Contact a healthcare professional or urgent medical service promptly. Do not rely on this website alone.",
                                "تم تمييز هذه النتيجة على أنها قد تكون حرجة. تواصل سريعاً مع مختص صحي أو خدمة طبية عاجلة. لا تعتمد على الموقع وحده."
                            )
                        )

                        render_emergency_panel()

                except Exception as exc:

                    error_box(
                        tr(
                            "The result could not be analyzed. Please check your test selection and lab_rules.py.",
                            "تعذر تحليل النتيجة. يرجى التحقق من التحليل المحدد وملف lab_rules.py."
                        )
                    )

                    st.caption(f"{tr('Technical details', 'تفاصيل تقنية')}: {exc}")

    st.divider()

    # =========================================================
# MY RESULTS
# =========================================================

elif page == tr("My Results", "نتائجي"):

    st.markdown(
        f"<div class='section-title'>{tr('My Results','نتائجي')}</div>",
        unsafe_allow_html=True
    )

    results = st.session_state.results

    if not results:

        info_box(
            tr(
                "No results saved yet. Start by entering your laboratory values.",
                "لا توجد نتائج محفوظة بعد. ابدأ بإدخال قيم تحاليلك."
            )
        )

    else:

        critical_count = sum(
            1 for r in results
            if r.get("critical", False)
            or normalize_status(r.get("status", "")).startswith("critical")
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                tr("Total saved results", "إجمالي النتائج"),
                len(results)
            )

        with col2:
            st.metric(
                tr("Potentially critical", "نتائج تحتاج مراجعة عاجلة"),
                critical_count
            )

        if critical_count:

            error_box(
                tr(
                    "Some results were flagged as potentially critical. Please seek prompt professional review.",
                    "تم تمييز بعض النتائج على أنها قد تكون حرجة. يرجى طلب مراجعة طبية سريعة."
                )
            )

            render_emergency_panel()

        for item in reversed(results):
            render_result(item)

        export_rows = []

        for r in results:
            k = r.get("key")
            known = k in rules.LAB_TESTS

            export_rows.append({
                tr("Test", "التحليل"): test_name(k) if known else "",
                tr("Result", "النتيجة"): r.get("value"),
                tr("Unit", "الوحدة"): test_unit(k) if known else "",
                tr("Status", "الحالة"): status_name(r.get("status")),
                tr("Reference low", "الحد الأدنى المرجعي"): r.get("low"),
                tr("Reference high", "الحد الأعلى المرجعي"): r.get("high"),
                tr("Date", "التاريخ"): r.get("date")
            })

        df = pd.DataFrame(export_rows)

        st.download_button(
            tr(
                "Download results as CSV",
                "تنزيل النتائج كملف CSV"
            ),
            df.to_csv(index=False).encode("utf-8-sig"),
            file_name="feroslab_results.csv",
            mime="text/csv"
        )

        if st.button(
            tr("Clear all results", "حذف جميع النتائج")
        ):
            st.session_state.results = []
            st.rerun()


# =========================================================
# HEALTH INSIGHTS
# =========================================================

elif page == tr("Health Insights", "المعلومات الصحية"):

    st.markdown(
        f"<div class='section-title'>{tr('Health Insights','المعلومات الصحية')}</div>",
        unsafe_allow_html=True
    )

    st.write(
        tr(
            "Explore the laboratory tests available in FerosLab.",
            "استكشف التحاليل المخبرية المتاحة في FerosLab."
        )
    )

    search = st.text_input(
        tr("Search for a test", "ابحث عن تحليل")
    )

    needle = search.strip().lower()
    shown = 0

    for key, data in rules.LAB_TESTS.items():

        name = test_name(key)
        info, info_key = find_info(key, data)

        haystack = " ".join([
            name,
            key,
            str(data.get("full_name", "")),
            str(data.get("ar_name", "")),
            str(info.get("full_name", "")) if info else "",
            str(info.get("ar_name", "")) if info else ""
        ]).lower()

        if needle and needle not in haystack:
            continue

        shown += 1

        with st.expander(name):
            render_insight(
                key,
                data,
                info,
                info_key
            )

    if shown == 0:

        info_box(
            tr(
                "No test matches your search.",
                "لا يوجد تحليل مطابق لبحثك."
            )
        )


# =========================================================
# FIND HOSPITALS
# =========================================================

elif page == tr("Find Hospitals", "المستشفيات"):

    st.markdown(
        f"<div class='section-title'>{tr('Find Hospitals','ابحث عن المستشفيات')}</div>",
        unsafe_allow_html=True
    )

    st.write(
        tr(
            "Enter your city or area to find hospitals using Google Maps.",
            "أدخل مدينتك أو منطقتك للبحث عن المستشفيات عبر خرائط Google."
        )
    )

    city = st.text_input(
        tr("City or area", "المدينة أو المنطقة"),
        value=st.session_state.city
    )

    st.session_state.city = city

    if city:

        maps_url = (
            "https://www.google.com/maps/search/"
            + quote_plus("hospitals near " + city)
        )

        st.link_button(
            tr(
                "Find hospitals on Google Maps",
                "ابحث عن المستشفيات في خرائط Google"
            ),
            maps_url,
            use_container_width=True
        )

    warning_box(
        tr(
            "For severe symptoms or a medical emergency, contact local emergency services immediately. Do not wait for an online result.",
            "في حالة الأعراض الشديدة أو الطوارئ الطبية، اتصل بخدمات الطوارئ فوراً ولا تنتظر نتيجة الموقع."
        )
    )

    render_emergency_numbers()


# =========================================================
# DR. FERO
# =========================================================

elif page == tr("Ask Dr. Fero", "اسأل د. فيرو"):

    st.markdown(
        f"<div class='section-title'>{tr('Meet Dr. Fero','تعرّف على د. فيرو')}</div>",
        unsafe_allow_html=True
    )

    import base64
    mascot_html = "<span style='font-size:48px;'>⚕️</span>"
    if MASCOT_PATH.exists():
        b64 = base64.b64encode(MASCOT_PATH.read_bytes()).decode()
        mascot_html = f"<img src='data:image/png;base64,{b64}' style='width:105px; height:auto; flex-shrink:0;'>"

    st.markdown(
        f"""
        <div style="display:flex; align-items:center; gap:16px; margin-bottom:16px;">
            {mascot_html}
            <div>
                <h3 style="margin:0 0 6px 0;">{tr("Your friendly health information companion", "رفيقك الودود للمعلومات الصحية")}</h3>
                <p style="margin:0; opacity:0.85;">{tr("Dr. Fero helps you understand laboratory terminology and health concepts in simple language.", "يساعدك د. فيرو على فهم مصطلحات التحاليل والمفاهيم الصحية بلغة بسيطة.")}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    render_dr_fero_chat()


# =========================================================
# ABOUT
# =========================================================

elif page == tr("About", "عن المنصة"):

    st.markdown(
        f"<div class='section-title'>{tr('About FerosLab','عن FerosLab')}</div>",
        unsafe_allow_html=True
    )

    st.write(
        tr(
            "FerosLab is a bilingual health-literacy platform designed to make laboratory information easier to understand.",
            "FerosLab منصة ثنائية اللغة للتثقيف الصحي، تهدف إلى تسهيل فهم معلومات التحاليل المخبرية."
        )
    )

    st.markdown(
        "### " + tr("Our purpose", "هدفنا")
    )

    st.write(
        tr(
            "We aim to help people become more informed about their health information and communicate more confidently with healthcare professionals.",
            "نسعى إلى مساعدة الأفراد على فهم معلوماتهم الصحية والتواصل بثقة أكبر مع المختصين الصحيين."
        )
    )

    st.markdown(
        "### " + tr("Medical disclaimer", "إخلاء المسؤولية الطبية")
    )

    warning_box(
        tr(
            "FerosLab is an educational tool. It does not diagnose diseases, prescribe treatment, or replace professional medical advice. Laboratory reference ranges vary by individual and laboratory. Abnormal results do not automatically indicate an emergency. Always seek professional advice, and seek urgent care for severe symptoms.",
            "FerosLab أداة تثقيفية ولا تقوم بتشخيص الأمراض أو وصف العلاج أو استبدال الاستشارة الطبية. تختلف النطاقات المرجعية حسب الفرد والمختبر. النتائج غير الطبيعية لا تعني تلقائياً وجود حالة طارئة. اطلب المشورة الطبية دائماً، والرعاية العاجلة عند وجود أعراض شديدة."
        )
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown(f"""
<hr>
<div class="lablens-footer">
    FerosLab • {tr("Understand your health, one result at a time", "افهم صحتك، نتيجة بعد نتيجة")} ⚕️<br>
    {tr("Created by Farah Almasri", "من إعداد فرح المصري")}
</div>
""", unsafe_allow_html=True)
