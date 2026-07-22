import streamlit as st
from ui import apply_custom_style, render_sidebar_brand

from database import (
    create_tables,
    delete_vehicle,
    get_all_vehicles,
)

apply_custom_style()
render_sidebar_brand()

st.set_page_config(
    page_title="Brisanje vozila | DAC AUTO",
    page_icon="🚗",
    layout="wide",
)

create_tables()

st.title("Brisanje vozila")
st.caption("Izaberite vozilo koje želite trajno ukloniti iz baze.")

vozila = get_all_vehicles()

if not vozila:
    st.info("Trenutno nema vozila koja se mogu obrisati.")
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

st.warning(
    "Brisanje je trajno. Obrisano vozilo neće se moći vratiti."
)

potvrda = st.checkbox(
    "Potvrđujem da želim obrisati izabrano vozilo."
)

obrisi = st.button(
    "Obriši vozilo",
    type="primary",
    width="stretch",
)

if obrisi:
    if not potvrda:
        st.error("Morate potvrditi brisanje vozila.")

    else:
        delete_vehicle(vehicle_id)

        st.success("Vozilo je uspješno obrisano iz baze.")

        st.rerun()