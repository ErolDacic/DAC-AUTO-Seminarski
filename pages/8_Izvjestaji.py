import pandas as pd
import streamlit as st
from ui import apply_custom_style, render_sidebar_brand

from database import (
    create_tables,
    get_all_sales,
    get_all_vehicles,
)
apply_custom_style()
render_sidebar_brand()

st.set_page_config(
    page_title="Izvještaji",
    page_icon="📄",
    layout="wide",
)

create_tables()

st.title("Izvještaji")
st.write(
    "Pregled poslovnih podataka i preuzimanje izvještaja."
)


vozila = get_all_vehicles()
prodaje = get_all_sales()


# =========================================================
# IZVJEŠTAJ O SVIM VOZILIMA
# =========================================================

st.subheader("Izvještaj o vozilima")

podaci_vozila = []

for vozilo in vozila:
    podaci_vozila.append(
        {
            "ID": vozilo["id"],
            "Marka": vozilo["marka"],
            "Model": vozilo["model"],
            "Godište": vozilo["godiste"],
            "Kilometraža": vozilo["kilometraza"],
            "Nabavna cijena": vozilo["nabavna_cijena"],
            "Prodajna cijena": vozilo["prodajna_cijena"],
            "Status": vozilo["status"],
        }
    )


df_vozila = pd.DataFrame(podaci_vozila)

if df_vozila.empty:
    st.info("Nema unesenih vozila.")

else:
    st.dataframe(
        df_vozila,
        width="stretch",
        hide_index=True,
        column_config={
            "Kilometraža": st.column_config.NumberColumn(
                format="%d km"
            ),
            "Nabavna cijena": st.column_config.NumberColumn(
                format="%.2f €"
            ),
            "Prodajna cijena": st.column_config.NumberColumn(
                format="%.2f €"
            ),
        },
    )

    csv_vozila = df_vozila.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="Preuzmi izvještaj o vozilima",
        data=csv_vozila,
        file_name="dac_auto_vozila.csv",
        mime="text/csv",
        width="stretch",
    )


st.divider()


# =========================================================
# IZVJEŠTAJ O PRODAJAMA
# =========================================================

st.subheader("Izvještaj o prodajama")

podaci_prodaja = []

for prodaja in prodaje:
    podaci_prodaja.append(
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


df_prodaje = pd.DataFrame(podaci_prodaja)

if df_prodaje.empty:
    st.info("Nema evidentiranih prodaja.")

else:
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

    csv_prodaje = df_prodaje.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="Preuzmi izvještaj o prodajama",
        data=csv_prodaje,
        file_name="dac_auto_prodaje.csv",
        mime="text/csv",
        width="stretch",
    )


st.divider()


# =========================================================
# ZBIRNA STATISTIKA
# =========================================================

st.subheader("Zbirna statistika")

broj_svih_vozila = len(df_vozila)

if df_vozila.empty:
    broj_dostupnih = 0
    broj_prodatih = 0
else:
    broj_dostupnih = len(
        df_vozila[
            df_vozila["Status"] != "Prodato"
        ]
    )

    broj_prodatih = len(
        df_vozila[
            df_vozila["Status"] == "Prodato"
        ]
    )


if df_prodaje.empty:
    ukupan_promet = 0
    ukupna_zarada = 0
else:
    ukupan_promet = df_prodaje[
        "Prodajna cijena"
    ].sum()

    ukupna_zarada = df_prodaje[
        "Ostvarena zarada"
    ].sum()


col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "Ukupno vozila",
        broj_svih_vozila,
    )

with col2:
    st.metric(
        "Vozila na stanju",
        broj_dostupnih,
    )

with col3:
    st.metric(
        "Prodata vozila",
        broj_prodatih,
    )

with col4:
    st.metric(
        "Ukupan promet",
        f"{ukupan_promet:,.2f} €",
    )

with col5:
    st.metric(
        "Ukupna zarada",
        f"{ukupna_zarada:,.2f} €",
    )