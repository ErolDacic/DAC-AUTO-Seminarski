import pandas as pd
import streamlit as st
from ui import apply_custom_style, render_sidebar_brand

from database import create_tables, get_all_vehicles

apply_custom_style()
render_sidebar_brand()

st.set_page_config(
    page_title="Pregled vozila | DAC AUTO",
    page_icon="🚗",
    layout="wide",
)

create_tables()

st.title("Pregled vozila")
st.caption("Pretraga, filtriranje i pregled svih vozila iz baze.")

vozila = get_all_vehicles()

if not vozila:
    st.info("Trenutno nema unesenih vozila.")
    st.stop()


podaci = [dict(vozilo) for vozilo in vozila]
tabela = pd.DataFrame(podaci)

st.subheader("Filteri")

col1, col2, col3 = st.columns(3)

with col1:
    pretraga = st.text_input(
        "Pretraga po marki ili modelu",
        placeholder="Na primjer: BMW ili 530d",
    )

with col2:
    statusi = ["Svi"] + sorted(tabela["status"].unique().tolist())

    izabrani_status = st.selectbox(
        "Status",
        options=statusi,
    )

with col3:
    marke = ["Sve"] + sorted(tabela["marka"].unique().tolist())

    izabrana_marka = st.selectbox(
        "Marka",
        options=marke,
    )


minimalno_godiste = int(tabela["godiste"].min())
maksimalno_godiste = int(tabela["godiste"].max())

if minimalno_godiste == maksimalno_godiste:
    raspon_godista = (
        minimalno_godiste,
        maksimalno_godiste,
    )

    st.info(f"Sva vozila su godište {minimalno_godiste}.")

else:
    raspon_godista = st.slider(
        "Raspon godišta",
        min_value=minimalno_godiste,
        max_value=maksimalno_godiste,
        value=(
            minimalno_godiste,
            maksimalno_godiste,
        ),
    )


filtrirana_tabela = tabela.copy()

if pretraga:
    tekst = pretraga.strip().lower()

    filtrirana_tabela = filtrirana_tabela[
        filtrirana_tabela["marka"].str.lower().str.contains(
            tekst,
            na=False,
        )
        |
        filtrirana_tabela["model"].str.lower().str.contains(
            tekst,
            na=False,
        )
    ]

if izabrani_status != "Svi":
    filtrirana_tabela = filtrirana_tabela[
        filtrirana_tabela["status"] == izabrani_status
    ]

if izabrana_marka != "Sve":
    filtrirana_tabela = filtrirana_tabela[
        filtrirana_tabela["marka"] == izabrana_marka
    ]

filtrirana_tabela = filtrirana_tabela[
    filtrirana_tabela["godiste"].between(
        raspon_godista[0],
        raspon_godista[1],
    )
]


st.divider()

st.write(
    f"Pronađeno vozila: **{len(filtrirana_tabela)}**"
)

if filtrirana_tabela.empty:
    st.warning("Nijedno vozilo ne odgovara izabranim filterima.")

else:
    prikaz = filtrirana_tabela.rename(
        columns={
            "id": "ID",
            "marka": "Marka",
            "model": "Model",
            "godiste": "Godište",
            "kilometraza": "Kilometraža",
            "nabavna_cijena": "Nabavna cijena (€)",
            "prodajna_cijena": "Prodajna cijena (€)",
            "status": "Status",
        }
    )

    st.dataframe(
        prikaz,
        width="stretch",
        hide_index=True,
    )