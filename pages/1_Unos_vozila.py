import streamlit as st

from ui import apply_custom_style, render_sidebar_brand
from database import add_vehicle, create_tables


st.set_page_config(
    page_title="Unos vozila | DAC AUTO",
    page_icon="🚗",
    layout="wide",
)

apply_custom_style()
render_sidebar_brand()


create_tables()

st.title("Unos novog vozila")
st.caption("Popunite podatke o vozilu koje se dodaje na stanje.")

with st.form("forma_za_unos_vozila", clear_on_submit=True):
    col1, col2 = st.columns(2)

    with col1:
        marka = st.text_input(
            "Marka vozila",
            placeholder="Na primjer: BMW",
        )

        model = st.text_input(
            "Model vozila",
            placeholder="Na primjer: 530d xDrive",
        )

        godiste = st.number_input(
            "Godište",
            min_value=1980,
            max_value=2030,
            value=2015,
            step=1,
        )

        kilometraza = st.number_input(
            "Kilometraža",
            min_value=0,
            max_value=2_000_000,
            value=0,
            step=1_000,
        )

    with col2:
        nabavna_cijena = st.number_input(
            "Nabavna cijena (€)",
            min_value=0.0,
            value=0.0,
            step=100.0,
            format="%.2f",
        )

        prodajna_cijena = st.number_input(
            "Planirana prodajna cijena (€)",
            min_value=0.0,
            value=0.0,
            step=100.0,
            format="%.2f",
        )

        status = st.selectbox(
            "Status vozila",
            options=[
                "Na stanju",
                "Rezervisano",
                "Prodato",
            ],
        )

    sacuvaj = st.form_submit_button(
        "Sačuvaj vozilo",
        width="stretch",
    )

if sacuvaj:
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

    elif prodajna_cijena < nabavna_cijena:
        st.warning(
            "Planirana prodajna cijena je manja od nabavne cijene."
        )

    else:
        add_vehicle(
            marka=marka,
            model=model,
            godiste=int(godiste),
            kilometraza=int(kilometraza),
            nabavna_cijena=float(nabavna_cijena),
            prodajna_cijena=float(prodajna_cijena),
            status=status,
        )

        st.success(
            f"Vozilo {marka} {model} uspješno je dodato u bazu."
        )