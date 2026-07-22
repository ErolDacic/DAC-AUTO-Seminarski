import sqlite3

import database


def napravi_testnu_konekciju():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def test_dodavanje_vozila(monkeypatch):
    connection = napravi_testnu_konekciju()

    monkeypatch.setattr(
        database,
        "get_connection",
        lambda: connection,
    )

    database.create_tables()

    database.add_vehicle(
        marka="BMW",
        model="530d",
        godiste=2014,
        kilometraza=270000,
        nabavna_cijena=12000,
        prodajna_cijena=16000,
        status="Dostupno",
    )

    vozila = database.get_all_vehicles()

    assert len(vozila) == 1
    assert vozila[0]["marka"] == "BMW"
    assert vozila[0]["model"] == "530d"
    assert vozila[0]["status"] == "Dostupno"


def test_izmjena_vozila(monkeypatch):
    connection = napravi_testnu_konekciju()

    monkeypatch.setattr(
        database,
        "get_connection",
        lambda: connection,
    )

    database.create_tables()

    database.add_vehicle(
        marka="Audi",
        model="Q5",
        godiste=2010,
        kilometraza=257000,
        nabavna_cijena=9000,
        prodajna_cijena=12500,
        status="Dostupno",
    )

    vozilo = database.get_all_vehicles()[0]

    database.update_vehicle(
        vehicle_id=vozilo["id"],
        marka="Audi",
        model="Q5",
        godiste=2010,
        kilometraza=258000,
        nabavna_cijena=9000,
        prodajna_cijena=13000,
        status="Rezervisano",
    )

    izmijenjeno_vozilo = database.get_vehicle_by_id(
        vozilo["id"]
    )

    assert izmijenjeno_vozilo["kilometraza"] == 258000
    assert izmijenjeno_vozilo["prodajna_cijena"] == 13000
    assert izmijenjeno_vozilo["status"] == "Rezervisano"


def test_dodavanje_troska(monkeypatch):
    connection = napravi_testnu_konekciju()

    monkeypatch.setattr(
        database,
        "get_connection",
        lambda: connection,
    )

    database.create_tables()

    database.add_vehicle(
        marka="Mercedes",
        model="E350",
        godiste=2013,
        kilometraza=220000,
        nabavna_cijena=11000,
        prodajna_cijena=14500,
        status="Dostupno",
    )

    vozilo = database.get_all_vehicles()[0]

    database.add_cost(
        vehicle_id=vozilo["id"],
        naziv_troska="Mali servis",
        iznos=250,
        datum="2026-07-21",
        napomena="Ulje i filteri",
    )

    troskovi = database.get_costs_by_vehicle(
        vozilo["id"]
    )

    assert len(troskovi) == 1
    assert troskovi[0]["naziv_troska"] == "Mali servis"
    assert troskovi[0]["iznos"] == 250


def test_prodaja_vozila(monkeypatch):
    connection = napravi_testnu_konekciju()

    monkeypatch.setattr(
        database,
        "get_connection",
        lambda: connection,
    )

    database.create_tables()

    database.add_vehicle(
        marka="Volkswagen",
        model="Golf 7",
        godiste=2016,
        kilometraza=180000,
        nabavna_cijena=10000,
        prodajna_cijena=13000,
        status="Dostupno",
    )

    vozilo = database.get_all_vehicles()[0]

    database.add_sale(
        vehicle_id=vozilo["id"],
        datum_prodaje="2026-07-21",
        prodajna_cijena=12800,
        ime_kupca="Test Kupac",
        kontakt_kupca="067000000",
        napomena="Testna prodaja",
    )

    prodaje = database.get_all_sales()
    prodato_vozilo = database.get_vehicle_by_id(
        vozilo["id"]
    )

    assert len(prodaje) == 1
    assert prodaje[0]["prodajna_cijena"] == 12800
    assert prodato_vozilo["status"] == "Prodato"