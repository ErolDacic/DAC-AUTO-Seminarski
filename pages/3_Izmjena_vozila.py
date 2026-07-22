import streamlit as st
from ui import apply_custom_style, render_sidebar_brand

from database import (
    create_tables,
    get_all_vehicles,
    get_vehicle_by_id,
    update_vehicle,
)

apply_custom_style()
render_sidebar_brand()

st.set_page_config(
    page_title="Izmjena vozila | DAC AUTO",
    page_icon="🚗",
    layout="wide",
)

create_tables()

st.title("Izmjena podataka o vozilu")
st.caption("Izaberite vozilo, izmijenite podatke i sačuvajte promjene.")

vozila = get_all_vehicles()

if not vozila:
    st.info("Trenutno nema vozila koja se mogu izmijeniti.")
    st.stop()


opcije_vozila = {
    f"{vozilo['id']} - {vozilo['marka']} {vozilo['model']}": vozilo["id"]
    for vozilo in vozila
}

izabrano_vozilo = st.selectbox(
    "Izaberite vozilo",
    options=list(opcije_vozila.keys()),
)

vehicle_id = opcije_vozila[izabrano_vozilo]
vozilo = get_vehicle_by_id(vehicle_id)

statusi = [
    "Na stanju",
    "Rezervisano",
    "Prodato",
]

status_index = statusi.index(vozilo["status"])

with st.form("forma_za_izmjenu_vozila"):
    col1, col2 = st.columns(2)

    with col1:
        marka = st.text_input(
            "Marka vozila",
            value=vozilo["marka"],
        )

        model = st.text_input(
            "Model vozila",
            value=vozilo["model"],
        )

        godiste = st.number_input(
            "Godište",
            min_value=1980,
            max_value=2030,
            value=int(vozilo["godiste"]),
            step=1,
        )

        kilometraza = st.number_input(
            "Kilometraža",
            min_value=0,
            max_value=2_000_000,
            value=int(vozilo["kilometraza"]),
            step=1_000,
        )

    with col2:
        nabavna_cijena = st.number_input(
            "Nabavna cijena (€)",
            min_value=0.0,
            value=float(vozilo["nabavna_cijena"]),
            step=100.0,
            format="%.2f",
        )

        prodajna_cijena = st.number_input(
            "Planirana prodajna cijena (€)",
            min_value=0.0,
            value=float(vozilo["prodajna_cijena"]),
            step=100.0,
            format="%.2f",
        )

        status = st.selectbox(
            "Status vozila",
            options=statusi,
            index=status_index,
        )

    sacuvaj_izmjene = st.form_submit_button(
        "Sačuvaj izmjene",
        width="stretch",
    )


if sacuvaj_izmjene:
    marka = marka.strip()
    model = model.strip()

    if not marka:
        st.error("Morate unijeti marku vozila.")

    elif not model:
        st.error("Morate unijeti model vozila.")

    elif nabavna_cijena <= 0:
        st.error("Nabavna cijena mora biti veća od nule.")

    elif prodajna_cijena <= 0:
        st.error("Prodajna cijena mora biti veća od nule.")

    else:
        update_vehicle(
            vehicle_id=vehicle_id,
            marka=marka,
            model=model,
            godiste=int(godiste),
            kilometraza=int(kilometraza),
            nabavna_cijena=float(nabavna_cijena),
            prodajna_cijena=float(prodajna_cijena),
            status=status,
        )

        st.success(
            f"Podaci za vozilo {marka} {model} uspješno su izmijenjeni."
        )