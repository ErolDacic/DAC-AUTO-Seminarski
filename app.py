import streamlit as st

from config import APP_TITLE, ensure_project_directories
from database import create_tables, get_financial_statistics
from ui import apply_custom_style, render_sidebar_brand


# ---------------------------------------------------------
# PODEŠAVANJE STRANICE
# ---------------------------------------------------------

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🚗",
    layout="wide",
)

apply_custom_style()
render_sidebar_brand()


# ---------------------------------------------------------
# INICIJALIZACIJA PROJEKTA I BAZE
# ---------------------------------------------------------

ensure_project_directories()
create_tables()


# ---------------------------------------------------------
# POMOĆNE FUNKCIJE
# ---------------------------------------------------------

def formatiraj_novac(iznos):
    """
    Pretvara broj u format pogodan za prikaz novčanih vrijednosti.
    """
    return f"{float(iznos or 0):,.2f} €"


def prikazi_funkcionalnost(ikona, naslov, opis):
    """
    Prikazuje jednu karticu sa opisom funkcionalnosti sistema.
    """
    st.markdown(
        f"""
        <div class="dac-feature-card">
            <div class="dac-feature-icon">{ikona}</div>
            <div class="dac-feature-title">{naslov}</div>
            <div class="dac-feature-description">{opis}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# UČITAVANJE FINANSIJSKE STATISTIKE
# ---------------------------------------------------------

statistika = get_financial_statistics()

broj_vozila = int(statistika["broj_vozila"] or 0)

ukupna_nabavna_vrijednost = float(
    statistika["ukupna_nabavna_vrijednost"] or 0
)

ukupna_prodajna_vrijednost = float(
    statistika["ukupna_prodajna_vrijednost"] or 0
)

ukupni_dodatni_troskovi = float(
    statistika["ukupni_dodatni_troskovi"] or 0
)

ukupno_ulaganje = (
    ukupna_nabavna_vrijednost
    + ukupni_dodatni_troskovi
)

ocekivana_zarada = (
    ukupna_prodajna_vrijednost
    - ukupno_ulaganje
)


# ---------------------------------------------------------
# NASLOVNA SEKCIJA
# ---------------------------------------------------------

st.markdown(
    """
    <div class="dac-hero-section">
        <div class="dac-hero-badge">SISTEM ZA UPRAVLJANJE PRODAJOM VOZILA</div>
        <h1 class="dac-hero-title">Dobro došli u DAC AUTO</h1>
        <p class="dac-hero-description">
            Centralizovana aplikacija za upravljanje vozilima, troškovima,
            prodajom i finansijskim rezultatima auto-placa.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# KLJUČNI FINANSIJSKI POKAZATELJI
# ---------------------------------------------------------

st.subheader("Trenutno stanje sistema")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="Vozila na stanju",
        value=broj_vozila,
        help="Broj vozila koja trenutno nijesu označena kao prodata.",
    )

with col2:
    st.metric(
        label="Nabavna vrijednost",
        value=formatiraj_novac(ukupna_nabavna_vrijednost),
        help="Ukupna nabavna vrijednost vozila koja se trenutno nalaze na stanju.",
    )

with col3:
    st.metric(
        label="Dodatni troškovi",
        value=formatiraj_novac(ukupni_dodatni_troskovi),
        help="Ukupan iznos dodatnih ulaganja u vozila na stanju.",
    )

with col4:
    st.metric(
        label="Prodajna vrijednost",
        value=formatiraj_novac(ukupna_prodajna_vrijednost),
        help="Ukupna planirana prodajna vrijednost vozila na stanju.",
    )

with col5:
    st.metric(
        label="Očekivana zarada",
        value=formatiraj_novac(ocekivana_zarada),
        delta=formatiraj_novac(ocekivana_zarada),
        delta_color="normal" if ocekivana_zarada >= 0 else "inverse",
        help=(
            "Razlika između planirane prodajne vrijednosti i ukupnog ulaganja."
        ),
    )


# ---------------------------------------------------------
# DODATNI FINANSIJSKI PREGLED
# ---------------------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

col_ulaganje, col_marza = st.columns(2)

with col_ulaganje:
    st.markdown(
        f"""
        <div class="dac-summary-card">
            <div class="dac-summary-label">UKUPNO ULAGANJE</div>
            <div class="dac-summary-value">
                {formatiraj_novac(ukupno_ulaganje)}
            </div>
            <div class="dac-summary-text">
                Nabavna vrijednost vozila zajedno sa svim evidentiranim
                dodatnim troškovima.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_marza:
    if ukupna_prodajna_vrijednost > 0:
        procenat_ocekivane_marze = (
            ocekivana_zarada
            / ukupna_prodajna_vrijednost
        ) * 100
    else:
        procenat_ocekivane_marze = 0

    st.markdown(
        f"""
        <div class="dac-summary-card">
            <div class="dac-summary-label">OČEKIVANA MARŽA</div>
            <div class="dac-summary-value">
                {procenat_ocekivane_marze:,.2f} %
            </div>
            <div class="dac-summary-text">
                Procijenjeni udio zarade u ukupnoj planiranoj
                prodajnoj vrijednosti vozila.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# GLAVNE FUNKCIONALNOSTI
# ---------------------------------------------------------

st.divider()
st.subheader("Glavne funkcionalnosti")

red1_col1, red1_col2, red1_col3, red1_col4 = st.columns(4)

with red1_col1:
    prikazi_funkcionalnost(
        "🚗",
        "Upravljanje vozilima",
        (
            "Unos, pregled, pretraga, filtriranje, izmjena i brisanje "
            "podataka o vozilima."
        ),
    )

with red1_col2:
    prikazi_funkcionalnost(
        "💶",
        "Evidencija troškova",
        (
            "Praćenje servisa, registracije, transporta i drugih "
            "ulaganja za svako vozilo."
        ),
    )

with red1_col3:
    prikazi_funkcionalnost(
        "🤝",
        "Upravljanje prodajom",
        (
            "Evidentiranje prodaje vozila i čuvanje podataka "
            "o ostvarenim transakcijama."
        ),
    )

with red1_col4:
    prikazi_funkcionalnost(
        "📊",
        "Izvještaji i analiza",
        (
            "Automatski obračun ulaganja, prihoda, zarade "
            "i drugih finansijskih pokazatelja."
        ),
    )

st.markdown("<br>", unsafe_allow_html=True)

red2_col1, red2_col2, red2_col3 = st.columns(3)

with red2_col1:
    prikazi_funkcionalnost(
        "🔎",
        "Pretraga i filtriranje",
        (
            "Brzo pronalaženje vozila prema marki, statusu, "
            "godištu i drugim kriterijumima."
        ),
    )

with red2_col2:
    prikazi_funkcionalnost(
        "📁",
        "Izvoz podataka",
        (
            "Izvoz relevantnih podataka u CSV format radi "
            "dalje analize ili arhiviranja."
        ),
    )

with red2_col3:
    prikazi_funkcionalnost(
        "🗄️",
        "Pouzdano čuvanje",
        (
            "Podaci se trajno čuvaju u SQLite bazi i ostaju "
            "dostupni nakon ponovnog pokretanja aplikacije."
        ),
    )


# ---------------------------------------------------------
# STATUS SISTEMA
# ---------------------------------------------------------

st.divider()

if broj_vozila > 0:
    st.success(
        (
            f"Sistem trenutno evidentira {broj_vozila} "
            "vozilo/a dostupnih na stanju."
        )
    )
else:
    st.info(
        (
            "U sistemu trenutno nema vozila na stanju. "
            "Novo vozilo možete dodati kroz stranicu „Unos vozila“."
        )
    )

st.caption(
    (
        "Finansijski pokazatelji na početnoj stranici odnose se samo "
        "na vozila koja nijesu označena statusom „Prodato“."
    )
)