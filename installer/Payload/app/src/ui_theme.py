"""
============================================================
Reflecta
UI Theme System

Stable CSS Loader
No external dependencies
============================================================
"""

import streamlit as st



# ============================================================
# Theme Definitions
# ============================================================


THEMES = {

    "Midnight": {

        "background":
        "linear-gradient(135deg,#0b1020,#111827)",

        "accent":
        "linear-gradient(90deg,#60a5fa,#a78bfa)",

        "user":
        "linear-gradient(135deg,#2563eb,#1d4ed8)",

        "ai":
        "linear-gradient(135deg,#1f2937,#111827)",

        "card":
        "#111827",

        "border":
        "#374151",

        "tag":
        "#312e81",

        "text":
        "#f9fafb",

        "muted":
        "#9ca3af"
    },


    "Forest": {

        "background":
        "linear-gradient(135deg,#052e16,#064e3b)",

        "accent":
        "linear-gradient(90deg,#34d399,#a3e635)",

        "user":
        "linear-gradient(135deg,#059669,#047857)",

        "ai":
        "linear-gradient(135deg,#14532d,#052e16)",

        "card":
        "#064e3b",

        "border":
        "#166534",

        "tag":
        "#14532d",

        "text":
        "#ecfdf5",

        "muted":
        "#86efac"
    },


    "Ocean": {

        "background":
        "linear-gradient(135deg,#082f49,#0c4a6e)",

        "accent":
        "linear-gradient(90deg,#38bdf8,#818cf8)",

        "user":
        "linear-gradient(135deg,#0284c7,#0369a1)",

        "ai":
        "linear-gradient(135deg,#0f172a,#082f49)",

        "card":
        "#082f49",

        "border":
        "#075985",

        "tag":
        "#1e40af",

        "text":
        "#f0f9ff",

        "muted":
        "#7dd3fc"
    },


    "Sunset": {

        "background":
        "linear-gradient(135deg,#431407,#1c1917)",

        "accent":
        "linear-gradient(90deg,#fb923c,#f472b6)",

        "user":
        "linear-gradient(135deg,#ea580c,#c2410c)",

        "ai":
        "linear-gradient(135deg,#451a03,#1c0a02)",

        "card":
        "#431407",

        "border":
        "#7c2d12",

        "tag":
        "#9a3412",

        "text":
        "#fff7ed",

        "muted":
        "#fdba74"
    }

}




# ============================================================
# CSS Loader
# ============================================================


def load_theme(theme_name="Midnight"):


    theme = THEMES.get(

        theme_name,

        THEMES["Midnight"]

    )


    st.markdown(

        f"""

<style>


/* Application Background */


.stApp {{

    background:
    {theme["background"]};

    color:
    {theme["text"]};

}}




/* Hide Streamlit Default */


header {{

    visibility:hidden;

}}


footer {{

    visibility:hidden;

}}



/* Main Title */


.mm-title {{

    font-size:46px;

    font-weight:900;

    letter-spacing:-1px;


    background:
    {theme["accent"]};


    -webkit-background-clip:text;

    color:transparent;

}}




/* Subtitle */


.mm-sub {{

    color:
    {theme["muted"]};


    font-size:17px;

}}




/* User Message */


.user-box {{

    background:
    {theme["user"]};


    padding:18px;


    border-radius:20px;


    margin:15px 0;


    color:white;

}}




/* AI Response */


.ai-box {{

    background:
    {theme["ai"]};


    border:

    1px solid
    {theme["border"]};


    padding:22px;


    border-radius:20px;


    margin:15px 0;

}}




/* Cards */


.mm-card {{

    background:
    {theme["card"]};


    border:

    1px solid
    {theme["border"]};


    padding:18px;


    border-radius:18px;


    margin-top:10px;


}}




/* Tags */


.tag {{

    display:inline-block;


    background:
    {theme["tag"]};


    padding:6px 14px;


    border-radius:30px;


    font-size:13px;


    font-weight:600;


}}




/* Footer */


.mm-footer {{

    text-align:center;


    margin-top:40px;


    color:
    {theme["muted"]};


    font-size:13px;

}}




/* Streamlit Buttons */


.stButton button {{

    border-radius:12px;

    border:none;

    padding:8px 18px;

}}




/* Expanders */


.streamlit-expanderHeader {{

    border-radius:12px;

}}



</style>

        """,

        unsafe_allow_html=True

    )



# ============================================================
# Default Export
# ============================================================


__all__ = [

    "load_theme",

    "THEMES"

]