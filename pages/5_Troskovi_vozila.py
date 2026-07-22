import pandas as pd
import streamlit as st
from ui import apply_custom_style, render_sidebar_brand

from database import (
    add_cost,
    create_tables,
    delete_cost,
    get_all_vehicles,
    get_costs_by_vehicle,
)

apply_custom_style()
render_sidebar_brand()

st.set_page_config(
    page_title="Troškovi vozila | DAC AUTO",
    page_icon="💶",
    layout="wide",
)

create_tables()

st.title("Evidencija troškova vozila")
st.caption("Dodavanje i pregled dodatnih troškova za svako vozilo.")

vozila = get_all_vehicles()

if not vozila:
    st.info("Prvo morate unijeti najmanje jedno vozilo.")
    st.stop()


opcije_vozila = {
    (
        f"{vozilo['id']} - {vozilo['marka']} {vozilo['model']} "
        f"({vozilo['godiste']})"
    ): vozilo["id"]
    for vozilo in vozila
}

izabrano_vozilo = st.selectbox(
    "Izaberite vozilo",
    options=list(opcije_vozila.keys()),
)

vehicle_id = opcije_vozila[izabrano_vozilo]

st.subheader("Dodavanje troška")

with st.form("forma_za_unos_troska", clear_on_submit=True):
    col1, col2 = st.columns(2)

    with col1:
        naziv_troska = st.selectbox(
            "Vrsta troška",
            options=[
                "Servis",
                "Registracija",
                "Gume",
                "Prevoz",
                "Carina",
                "Popravka",
                "Pranje i priprema",
                "Ostalo",
            ],
        )

        iznos = st.number_input(
            "Iznos troška (€)",
            min_value=0.0,
            value=0.0,
            step=10.0,
            format="%.2f",
        )

    with col2:
        datum = st.date_input("Datum troška")

        napomena = st.text_area(
            "Napomena",
            placeholder="Dodatni opis troška",
        )

    sacuvaj_trosak = st.form_submit_button(
        "Sačuvaj trošak",
        width="stretch",
    )


if sacuvaj_trosak:
    if iznos <= 0:
        st.error("Iznos troška mora biti veći od nule.")

    else:
        add_cost(
            vehicle_id=vehicle_id,
            naziv_troska=naziv_troska,
            iznos=float(iznos),
            datum=datum.isoformat(),
            napomena=napomena.strip(),
        )

        st.success("Trošak je uspješno dodat.")

        st.rerun()


st.divider()
st.subheader("Pregled troškova")

troskovi = get_costs_by_vehicle(vehicle_id)

if not troskovi:
    st.info("Za izabrano vozilo trenutno nema evidentiranih troškova.")

else:
    podaci = [dict(trosak) for trosak in troskovi]
    tabela = pd.DataFrame(podaci)

    ukupan_trosak = tabela["iznos"].sum()

    st.metric(
        label="Ukupni dodatni troškovi",
        value=f"{ukupan_trosak:,.2f} €",
    )

    prikaz = tabela.rename(
        columns={
            "id": "ID",
            "vehicle_id": "ID vozila",
            "naziv_troska": "Vrsta troška",
            "iznos": "Iznos (€)",
            "datum": "Datum",
            "napomena": "Napomena",
        }
    )

    st.dataframe(
        prikaz,
        width="stretch",
        hide_index=True,
    )

    st.divider()
    st.subheader("Brisanje troška")

    opcije_troskova = {
        (
            f"{trosak['id']} - {trosak['naziv_troska']} "
            f"({trosak['iznos']:.2f} €)"
        ): trosak["id"]
        for trosak in troskovi
    }

    izabrani_trosak = st.selectbox(
        "Izaberite trošak za brisanje",
        options=list(opcije_troskova.keys()),
    )

    potvrda_brisanja = st.checkbox(
        "Potvrđujem brisanje izabranog troška."
    )

    obrisi_trosak = st.button(
        "Obriši trošak",
        type="primary",
        width="stretch",
    )

    if obrisi_trosak:
        if not potvrda_brisanja:
            st.error("Morate potvrditi brisanje troška.")

        else:
            cost_id = opcije_troskova[izabrani_trosak]

            delete_cost(cost_id)

            st.success("Trošak je uspješno obrisan.")

            st.rerun()