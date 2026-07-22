import streamlit as st


def apply_custom_style():
    """Primjenjuje zajednički tamni izgled aplikacije."""

    st.markdown(
        """
        <style>
            /* GLAVNA POZADINA */
            html,
            body,
            .stApp,
            [data-testid="stApp"],
            [data-testid="stAppViewContainer"],
            [data-testid="stMain"] {
                background-color: #2B3138 !important;
            }

            [data-testid="stMainBlockContainer"] {
                background-color: transparent !important;
            }

            /* GORNJA TRAKA */
            [data-testid="stHeader"] {
                background-color: rgba(43, 49, 56, 0.96) !important;
            }

            [data-testid="stToolbar"] {
                background-color: transparent !important;
            }

            /* SIDEBAR */
            [data-testid="stSidebar"] {
                background-color: #20262D !important;
                border-right: 1px solid #3A434D;
            }

            [data-testid="stSidebarContent"] {
    background-color: #20262D !important;
}

[data-testid="stSidebarContent"] {
    position: relative;
    background-color: #20262D !important;
}

/* DAC AUTO kartica na vrhu sidebara */
[data-testid="stSidebarUserContent"] {
    position: absolute !important;
    top: 16px;
    left: 20px;
    right: 20px;
    z-index: 10;
    padding: 0 !important;
}

/* Spuštanje navigacije ispod DAC AUTO kartice */
[data-testid="stSidebarNav"] {
    padding-top: 125px !important;
}
            [data-testid="stSidebarNav"] a:hover {
                background-color: rgba(59, 130, 246, 0.18);
            }

            [data-testid="stSidebarNav"] a[aria-current="page"] {
                background-color: rgba(59, 130, 246, 0.28);
                color: #FFFFFF !important;
                font-weight: 700;
            }

            /* GLAVNI SADRŽAJ */
            .block-container {
                max-width: 1400px;
                padding-top: 2rem;
                padding-bottom: 3rem;
                background-color: transparent !important;
            }

            /* NASLOVI */
            h1 {
                color: #FFFFFF !important;
                font-weight: 750;
                letter-spacing: -0.7px;
                line-height: 1.15;
            }

            h2,
            h3 {
                color: #F1F5F9 !important;
                font-weight: 650;
            }

            /* OBIČNI TEKST */
            p,
            li,
            label,
            [data-testid="stMarkdownContainer"],
            [data-testid="stCaptionContainer"] {
                color: #D2DAE3;
            }

            [data-testid="stCaptionContainer"] {
                color: #AEB9C5 !important;
            }

            /* METRIC KARTICE */
            div[data-testid="stMetric"] {
    min-height: 118px;
    background-color: #F8FAFC;
    border: 1px solid #D7DEE6;
    border-radius: 15px;
    padding: 18px;
    box-shadow: 0 5px 16px rgba(0, 0, 0, 0.22);
    transition: transform 0.2s ease, box-shadow 0.2s ease;

    color: #0F172A !important;
}

            div[data-testid="stMetric"]:hover {
                transform: translateY(-2px);
                box-shadow: 0 8px 22px rgba(0, 0, 0, 0.30);
            }

            div[data-testid="stMetricLabel"] {
                color: #526171 !important;
                font-weight: 650;
            }

            div[data-testid="stMetricValue"],
div[data-testid="stMetric"] label + div,
div[data-testid="stMetric"] p {
    color: #0F172A !important;
    font-weight: 800 !important;
}

            /* TABELE */
            div[data-testid="stDataFrame"] {
                background-color: #FFFFFF;
                border: 1px solid #D7DEE6;
                border-radius: 14px;
                overflow: hidden;
                box-shadow: 0 5px 16px rgba(0, 0, 0, 0.22);
            }

            /* INPUT POLJA */
            div[data-baseweb="input"] > div,
            div[data-baseweb="select"] > div,
            div[data-baseweb="textarea"] > div,
            textarea {
                background-color: #F8FAFC !important;
                color: #1F2937 !important;
                border-radius: 10px !important;
            }

            input,
            textarea {
                color: #1F2937 !important;
            }

            div[data-baseweb="select"] span {
                color: #1F2937 !important;
            }

            /* NUMBER INPUT DUGMAD */
            div[data-testid="stNumberInput"] button {
                background-color: #E8EDF2 !important;
                color: #1F2937 !important;
            }

            /* DUGMAD */
            .stButton > button,
            .stDownloadButton > button,
            .stFormSubmitButton > button {
                min-height: 42px;
                border-radius: 10px;
                font-weight: 650;
                transition: transform 0.15s ease, box-shadow 0.15s ease;
            }

            .stButton > button:hover,
            .stDownloadButton > button:hover,
            .stFormSubmitButton > button:hover {
                transform: translateY(-1px);
                box-shadow: 0 5px 12px rgba(59, 130, 246, 0.28);
            }

            /* INFO, WARNING I SUCCESS PORUKE */
            div[data-testid="stAlert"] {
                border-radius: 12px;
            }

            /* LINIJE */
            hr {
                border-color: #4A5561 !important;
            }

            /* EXPANDER */
            details {
                background-color: #353D46 !important;
                border: 1px solid #4A5561 !important;
                border-radius: 12px !important;
            }

            details summary {
                color: #F1F5F9 !important;
            }

            /* TABOVI */
            button[data-baseweb="tab"] {
                color: #C9D3DD !important;
            }

            button[data-baseweb="tab"][aria-selected="true"] {
                color: #60A5FA !important;
            }

            /* DAC AUTO LOGO KARTICA */
            .dac-sidebar-brand {
    background: linear-gradient(
        135deg,
        #111820 0%,
        #2563EB 100%
    );
    border: 1px solid #405369;
    border-radius: 14px;
    padding: 17px 15px;
    margin: 0;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.30);
}

            .dac-sidebar-title {
                color: #FFFFFF !important;
                font-size: 22px;
                font-weight: 800;
                letter-spacing: 1px;
                margin: 0;
            }

            .dac-sidebar-subtitle {
                color: #D9E7FF !important;
                font-size: 12px;
                margin-top: 3px;
                margin-bottom: 0;
            }

            /* ------------------------------------------------------ */
/* POČETNA STRANICA – HERO SEKCIJA                        */
/* ------------------------------------------------------ */

.dac-hero-section {
    padding: 1.8rem 2rem;
    margin-bottom: 1.5rem;
    border: 1px solid rgba(62, 139, 255, 0.24);
    border-radius: 18px;
    background:
        linear-gradient(
            135deg,
            rgba(31, 41, 55, 0.96),
            rgba(17, 24, 39, 0.96)
        );
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.20);
}

.dac-hero-badge {
    display: inline-block;
    padding: 0.38rem 0.7rem;
    margin-bottom: 0.75rem;
    border: 1px solid rgba(96, 165, 250, 0.35);
    border-radius: 999px;
    background: rgba(59, 130, 246, 0.12);
    color: #93C5FD;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.08rem;
}

.dac-hero-title {
    margin: 0;
    color: #F8FAFC;
    font-size: 2.2rem;
    font-weight: 800;
    line-height: 1.2;
}

.dac-hero-description {
    max-width: 760px;
    margin: 0.75rem 0 0 0;
    color: #CBD5E1;
    font-size: 1rem;
    line-height: 1.65;
}


/* ------------------------------------------------------ */
/* KARTICE GLAVNIH FUNKCIONALNOSTI                        */
/* ------------------------------------------------------ */

.dac-feature-card {
    min-height: 220px;
    height: 100%;
    padding: 1.4rem;
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 16px;
    background: #F8FAFC;
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.14);
    transition:
        transform 0.18s ease,
        box-shadow 0.18s ease,
        border-color 0.18s ease;
}

.dac-feature-card:hover {
    transform: translateY(-4px);
    border-color: rgba(59, 130, 246, 0.45);
    box-shadow: 0 14px 30px rgba(0, 0, 0, 0.20);
}

.dac-feature-icon {
    margin-bottom: 0.8rem;
    font-size: 2rem;
    line-height: 1;
}

.dac-feature-title {
    margin-bottom: 0.55rem;
    color: #111827;
    font-size: 1.05rem;
    font-weight: 750;
}

.dac-feature-description {
    color: #4B5563;
    font-size: 0.9rem;
    line-height: 1.55;
}


/* ------------------------------------------------------ */
/* FINANSIJSKE SAŽETE KARTICE                             */
/* ------------------------------------------------------ */

.dac-summary-card {
    min-height: 165px;
    padding: 1.4rem 1.5rem;
    border: 1px solid rgba(59, 130, 246, 0.20);
    border-radius: 16px;
    background:
        linear-gradient(
            145deg,
            rgba(248, 250, 252, 1),
            rgba(239, 246, 255, 1)
        );
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.13);
}

.dac-summary-label {
    margin-bottom: 0.5rem;
    color: #64748B;
    font-size: 0.74rem;
    font-weight: 800;
    letter-spacing: 0.08rem;
}

.dac-summary-value {
    margin-bottom: 0.6rem;
    color: #0F172A;
    font-size: 1.8rem;
    font-weight: 800;
    line-height: 1.2;
}

.dac-summary-text {
    color: #475569;
    font-size: 0.88rem;
    line-height: 1.55;
}


/* ------------------------------------------------------ */
/* PRILAGOĐAVANJE MANJIM EKRANIMA                         */
/* ------------------------------------------------------ */

@media (max-width: 900px) {
    .dac-hero-section {
        padding: 1.4rem;
    }

    .dac-hero-title {
        font-size: 1.75rem;
    }

    .dac-feature-card {
        min-height: auto;
    }
}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar_brand():
    """Prikazuje naziv aplikacije na vrhu sidebara."""

    st.sidebar.markdown(
        """
        <div class="dac-sidebar-brand">
            <p class="dac-sidebar-title">DAC AUTO</p>
            <p class="dac-sidebar-subtitle">
                Upravljanje prodajom vozila
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )