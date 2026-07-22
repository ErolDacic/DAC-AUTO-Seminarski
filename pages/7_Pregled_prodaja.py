import pandas as pd
import streamlit as st
from ui import apply_custom_style, render_sidebar_brand

from database import (
    create_tables,
    delete_sale,
    get_all_sales,
)

apply_custom_style()
render_sidebar_brand()

st.set_page_config(
    page_title="Pregled prodaja",
    page_icon="📊",
    layout="wide",
)

create_tables()

st.title("Pregled prodaja")
st.write(
    "Pregled svih prodatih vozila i ostvarene zarade."
)

prodaje = get_all_sales()

if not prodaje:
    st.info("Još uvijek nema evidentiranih prodaja.")
    st.stop()


podaci = []

for prodaja in prodaje:
    podaci.append(
        {
            "ID prodaje": prodaja["id"],
            "Vozilo": (
                f"{prodaja['marka']} "
                f"{prodaja['model']}"
            ),
            "Godište": prodaja["godiste"],
            "Datum prodaje": prodaja["datum_prodaje"],
            "Nabavna cijena": prodaja["nabavna_cijena"],
            "Dodatni troškovi": prodaja["dodatni_troskovi"],
            "Prodajna cijena": prodaja["prodajna_cijena"],
            "Ostvarena zarada": prodaja["ostvarena_zarada"],
            "Kupac": prodaja["ime_kupca"],
            "Kontakt": prodaja["kontakt_kupca"],
            "Napomena": prodaja["napomena"],
        }
    )


df_prodaje = pd.DataFrame(podaci)


ukupan_broj_prodaja = len(df_prodaje)

ukupan_promet = df_prodaje[
    "Prodajna cijena"
].sum()

ukupni_troskovi = (
    df_prodaje["Nabavna cijena"].sum()
    + df_prodaje["Dodatni troškovi"].sum()
)

ukupna_zarada = df_prodaje[
    "Ostvarena zarada"
].sum()


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Broj prodatih vozila",
        ukupan_broj_prodaja,
    )

with col2:
    st.metric(
        "Ukupan promet",
        f"{ukupan_promet:,.2f} €",
    )

with col3:
    st.metric(
        "Ukupni troškovi",
        f"{ukupni_troskovi:,.2f} €",
    )

with col4:
    st.metric(
        "Ukupna zarada",
        f"{ukupna_zarada:,.2f} €",
    )


st.divider()

st.subheader("Tabela prodatih vozila")

st.dataframe(
    df_prodaje,
    width="stretch",
    hide_index=True,
    column_config={
        "Nabavna cijena": st.column_config.NumberColumn(
            format="%.2f €"
        ),
        "Dodatni troškovi": st.column_config.NumberColumn(
            format="%.2f €"
        ),
        "Prodajna cijena": st.column_config.NumberColumn(
            format="%.2f €"
        ),
        "Ostvarena zarada": st.column_config.NumberColumn(
            format="%.2f €"
        ),
    },
)


st.divider()

st.subheader("Zarada po vozilu")

grafik_podaci = df_prodaje[
    [
        "Vozilo",
        "Ostvarena zarada",
    ]
].copy()

grafik_podaci = grafik_podaci.set_index(
    "Vozilo"
)

st.bar_chart(
    grafik_podaci
)

st.divider()

st.subheader("Poništavanje prodaje")

opcije_prodaja = {
    (
        f"Prodaja #{prodaja['id']} - "
        f"{prodaja['marka']} {prodaja['model']} "
        f"({prodaja['datum_prodaje']})"
    ): prodaja["id"]
    for prodaja in prodaje
}

izabrana_prodaja = st.selectbox(
    "Izaberite prodaju koju želite poništiti",
    options=list(opcije_prodaja.keys()),
)

potvrda_brisanja = st.checkbox(
    "Potvrđujem poništavanje izabrane prodaje."
)

ponisti_prodaju = st.button(
    "Poništi prodaju",
    type="primary",
    width="stretch",
)

if ponisti_prodaju:
    if not potvrda_brisanja:
        st.error(
            "Morate potvrditi poništavanje prodaje."
        )

    else:
        sale_id = opcije_prodaja[izabrana_prodaja]

        uspjesno = delete_sale(sale_id)

        if uspjesno:
            st.success(
                "Prodaja je poništena, a vozilo je vraćeno na stanje."
            )

            st.rerun()

        else:
            st.error(
                "Prodaja nije pronađena."
            )