import streamlit as st

# Neutral, professional palette (works on light and dark Streamlit themes)
LIGHT = "#2563EB"
DARK = "#1D4ED8"
BORDER = "rgba(128, 128, 128, 0.28)"
SURFACE = "rgba(128, 128, 128, 0.07)"


def apply_theme():

    st.markdown(
        f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
.stApp {{ font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; }}
.block-container {{ 
padding-top: 2rem;
padding-bottom: 3rem;
max-width: 1400px;
}}
h1, h2, h3 {{ 
letter-spacing: -0.015em; 
font-weight: 700;
}}
hr {{
border-color: {BORDER}!important; margin: 1.5rem 0 !important; }}
footer {{ visibility: hidden; }}
[data-testid="stSidebar"] {{ border-right: 1px solid {BORDER}; }}
[data-testid="stBaseButton-primary"], button[kind="primary"] {{
    background: {LIGHT}; border: none; color: #ffffff; font-weight: 600;
    border-radius: 8px; padding: 0.55rem 1rem;
    transition: background 0.15s ease, box-shadow 0.15s ease;
}}
[data-testid="stBaseButton-primary"]:hover, button[kind="primary"]:hover {{
    background: {DARK}; color: #ffffff; box-shadow: 0 4px 14px rgba(37, 99, 235, 0.35);
}}
span[data-baseweb="tag"] {{ background-color: {LIGHT} !important; color: #ffffff !important; border-radius: 6px; }}
button[data-baseweb="tab"][aria-selected="true"] {{ color: {LIGHT}; }}
[data-baseweb="tab-highlight"] {{ background-color: {LIGHT}; }}
[data-testid="stMetric"] {{
    background: {SURFACE}; border: 1px solid {BORDER};
    border-top: 3px solid {LIGHT}; border-radius: 10px; padding: 14px 18px;
}}
[data-testid="stMetricLabel"] {{ opacity: 0.75; font-weight: 500; }}
[data-testid="stMetricValue"] {{ font-weight: 700; }}
[data-testid="stExpander"] {{ border: 1px solid {BORDER}; border-radius: 10px; }}
[data-testid="stAlert"] {{ border-radius: 10px; }}
[data-testid="stDataFrame"] {{ border: 1px solid {BORDER}; border-radius: 10px; }}
[data-testid="stPlotlyChart"] {{ border: 1px solid {BORDER}; border-radius: 12px; padding: 8px; }}
</style>""",
        unsafe_allow_html=True,
    )


def heroStyle(title: str, subtitle: str = ""):
    return (
        f'<div style="padding:28px 32px;border-radius:14px;margin-bottom:8px;'
        f'background:{SURFACE};border:1px solid {BORDER};border-left:5px solid {LIGHT};">'
        f'<div style="font-size:2rem;font-weight:800;line-height:1.2;letter-spacing:-0.02em;">{title}</div>'
        f'<div style="margin-top:8px;font-size:1.02rem;opacity:0.75;">{subtitle}</div>'
        "</div>"
    )


def headerStyle(header: str):
    return (
        f'<div style="display:flex;align-items:center;gap:12px;margin:28px 0 16px 0;'
        f'padding-bottom:10px;border-bottom:1px solid {BORDER};">'
        f'<div style="width:4px;height:24px;border-radius:2px;background:{LIGHT};"></div>'
        f'<span style="font-size:1.4rem;font-weight:700;letter-spacing:-0.01em;">{header}</span>'
        "</div>"
    )


def kpiStyle(label: str, value):
    return (
        f'<div style="padding:16px 18px;margin:8px 0 16px 0;border-radius:10px;'
        f'background:{SURFACE};border:1px solid {BORDER};border-top:3px solid {LIGHT};">'
        f'<div style="font-size:0.72rem;text-transform:uppercase;letter-spacing:0.08em;'
        f'font-weight:600;opacity:0.65;">{label}</div>'
        f'<div style="font-size:1.7rem;font-weight:700;margin-top:6px;letter-spacing:-0.01em;">{value}</div>'
        "</div>"
    )