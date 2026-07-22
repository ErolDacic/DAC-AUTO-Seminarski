from datetime import date
from ui import apply_custom_style, render_sidebar_brand

import streamlit as st

from database import (
    add_sale,
    create_tables,
    get_available_vehicles_for_sale,
)

apply_custom_style()
render_sidebar_brand()

st.set_page_config(
    page_title="Prodaja vozila",
    page_icon="💰",
    layout="wide",
)

create_tables()

st.title("Prodaja vozila")
st.write(
    "Evidentirajte prodaju vozila i unesite podatke o kupcu."
)

vozila = get_available_vehicles_for_sale()

if not vozila:
    st.info(
        "Trenutno nema dostupnih vozila za prodaju."
    )
    st.stop()


opcije_vozila = {
    (
        f"{vozilo['id']} - "
        f"{vozilo['marka']} {vozilo['model']} "
        f"({vozilo['godiste']})"
    ): vozilo
    for vozilo in vozila
}


izabrano_vozilo_naziv = st.selectbox(
    "Izaberite vozilo",
    options=list(opcije_vozila.keys()),
)

izabrano_vozilo = opcije_vozila[
    izabrano_vozilo_naziv
]


st.divider()

st.subheader("Podaci o izabranom vozilu")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Marka i model",
        f"{izabrano_vozilo['marka']} "
        f"{izabrano_vozilo['model']}",
    )

with col2:
    st.metric(
        "Godište",
        izabrano_vozilo["godiste"],
    )

with col3:
    st.metric(
        "Nabavna cijena",
        f"{izabrano_vozilo['nabavna_cijena']:,.2f} €",
    )

with col4:
    st.metric(
        "Planirana prodajna cijena",
        f"{izabrano_vozilo['prodajna_cijena']:,.2f} €",
    )


st.divider()

st.subheader("Podaci o prodaji")

with st.form("forma_prodaje"):
    datum_prodaje = st.date_input(
        "Datum prodaje",
        value=date.today(),
    )

    prodajna_cijena = st.number_input(
        "Stvarna prodajna cijena",
        min_value=0.0,
        value=float(
            izabrano_vozilo["prodajna_cijena"]
        ),
        step=100.0,
        format="%.2f",
    )

    ime_kupca = st.text_input(
        "Ime i prezime kupca"
    )

    kontakt_kupca = st.text_input(
        "Kontakt kupca"
    )

    napomena = st.text_area(
        "Napomena",
        placeholder=(
            "Način plaćanja, posebni dogovori "
            "ili druge informacije..."
        ),
    )

    potvrda = st.checkbox(
        "Potvrđujem da je vozilo prodato."
    )

    sacuvaj_prodaju = st.form_submit_button(
        "Evidentiraj prodaju",
        type="primary",
        width="stretch",
    )


if sacuvaj_prodaju:
    if prodajna_cijena <= 0:
        st.error(
            "Prodajna cijena mora biti veća od nule."
        )

    elif not potvrda:
        st.error(
            "Morate potvrditi da je vozilo prodato."
        )

    else:
        add_sale(
            vehicle_id=izabrano_vozilo["id"],
            datum_prodaje=datum_prodaje.isoformat(),
            prodajna_cijena=prodajna_cijena,
            ime_kupca=ime_kupca.strip(),
            kontakt_kupca=kontakt_kupca.strip(),
            napomena=napomena.strip(),
        )

        st.success(
            "Prodaja vozila je uspješno evidentirana."
        )

        st.rerun()