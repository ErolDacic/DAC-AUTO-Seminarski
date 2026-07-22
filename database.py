import sqlite3

from config import DATABASE_PATH, ensure_project_directories


def get_connection():
    ensure_project_directories()

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def create_tables():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS vozila (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                marka TEXT NOT NULL,
                model TEXT NOT NULL,
                godiste INTEGER NOT NULL,
                kilometraza INTEGER NOT NULL,
                nabavna_cijena REAL NOT NULL,
                prodajna_cijena REAL NOT NULL,
                status TEXT NOT NULL
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS troskovi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vehicle_id INTEGER NOT NULL,
                naziv_troska TEXT NOT NULL,
                iznos REAL NOT NULL,
                datum TEXT NOT NULL,
                napomena TEXT,
                FOREIGN KEY (vehicle_id)
                    REFERENCES vozila(id)
                    ON DELETE CASCADE
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS prodaje (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vehicle_id INTEGER NOT NULL UNIQUE,
                datum_prodaje TEXT NOT NULL,
                prodajna_cijena REAL NOT NULL,
                ime_kupca TEXT,
                kontakt_kupca TEXT,
                napomena TEXT,
                FOREIGN KEY (vehicle_id)
                    REFERENCES vozila(id)
                    ON DELETE CASCADE
            )
            """
        )

        connection.commit()


def add_vehicle(
    marka,
    model,
    godiste,
    kilometraza,
    nabavna_cijena,
    prodajna_cijena,
    status,
):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO vozila (
                marka,
                model,
                godiste,
                kilometraza,
                nabavna_cijena,
                prodajna_cijena,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                marka,
                model,
                godiste,
                kilometraza,
                nabavna_cijena,
                prodajna_cijena,
                status,
            ),
        )

        connection.commit()


def get_all_vehicles():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                id,
                marka,
                model,
                godiste,
                kilometraza,
                nabavna_cijena,
                prodajna_cijena,
                status
            FROM vozila
            ORDER BY id DESC
            """
        )

        return cursor.fetchall()


def get_vehicle_by_id(vehicle_id):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                id,
                marka,
                model,
                godiste,
                kilometraza,
                nabavna_cijena,
                prodajna_cijena,
                status
            FROM vozila
            WHERE id = ?
            """,
            (vehicle_id,),
        )

        return cursor.fetchone()


def update_vehicle(
    vehicle_id,
    marka,
    model,
    godiste,
    kilometraza,
    nabavna_cijena,
    prodajna_cijena,
    status,
):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE vozila
            SET
                marka = ?,
                model = ?,
                godiste = ?,
                kilometraza = ?,
                nabavna_cijena = ?,
                prodajna_cijena = ?,
                status = ?
            WHERE id = ?
            """,
            (
                marka,
                model,
                godiste,
                kilometraza,
                nabavna_cijena,
                prodajna_cijena,
                status,
                vehicle_id,
            ),
        )

        connection.commit()


def delete_vehicle(vehicle_id):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM vozila
            WHERE id = ?
            """,
            (vehicle_id,),
        )

        connection.commit()


def get_dashboard_statistics():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                COUNT(*) AS broj_vozila,
                COALESCE(
                    SUM(nabavna_cijena),
                    0
                ) AS ukupno_ulaganje,
                COALESCE(
                    SUM(prodajna_cijena),
                    0
                ) AS ukupna_prodajna_vrijednost,
                COALESCE(
                    SUM(prodajna_cijena - nabavna_cijena),
                    0
                ) AS ocekivana_zarada
            FROM vozila
            WHERE status != 'Prodato'
            """
        )

        return cursor.fetchone()


def add_cost(
    vehicle_id,
    naziv_troska,
    iznos,
    datum,
    napomena,
):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO troskovi (
                vehicle_id,
                naziv_troska,
                iznos,
                datum,
                napomena
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                vehicle_id,
                naziv_troska,
                iznos,
                datum,
                napomena,
            ),
        )

        connection.commit()


def get_costs_by_vehicle(vehicle_id):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                id,
                vehicle_id,
                naziv_troska,
                iznos,
                datum,
                napomena
            FROM troskovi
            WHERE vehicle_id = ?
            ORDER BY datum DESC, id DESC
            """,
            (vehicle_id,),
        )

        return cursor.fetchall()


def delete_cost(cost_id):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM troskovi
            WHERE id = ?
            """,
            (cost_id,),
        )

        connection.commit()


def get_financial_statistics():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                COUNT(v.id) AS broj_vozila,

                COALESCE(
                    SUM(v.nabavna_cijena),
                    0
                ) AS ukupna_nabavna_vrijednost,

                COALESCE(
                    SUM(v.prodajna_cijena),
                    0
                ) AS ukupna_prodajna_vrijednost,

                COALESCE(
                    (
                        SELECT SUM(t.iznos)
                        FROM troskovi t
                        INNER JOIN vozila vt
                            ON t.vehicle_id = vt.id
                        WHERE vt.status != 'Prodato'
                    ),
                    0
                ) AS ukupni_dodatni_troskovi

            FROM vozila v
            WHERE v.status != 'Prodato'
            """
        )

        return cursor.fetchone()
    
def get_available_vehicles_for_sale():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                id,
                marka,
                model,
                godiste,
                kilometraza,
                nabavna_cijena,
                prodajna_cijena,
                status
            FROM vozila
            WHERE status != 'Prodato'
            ORDER BY marka, model
            """
        )

        return cursor.fetchall()


def add_sale(
    vehicle_id,
    datum_prodaje,
    prodajna_cijena,
    ime_kupca,
    kontakt_kupca,
    napomena,
):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO prodaje (
                vehicle_id,
                datum_prodaje,
                prodajna_cijena,
                ime_kupca,
                kontakt_kupca,
                napomena
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                vehicle_id,
                datum_prodaje,
                prodajna_cijena,
                ime_kupca,
                kontakt_kupca,
                napomena,
            ),
        )

        cursor.execute(
            """
            UPDATE vozila
            SET
                status = 'Prodato',
                prodajna_cijena = ?
            WHERE id = ?
            """,
            (
                prodajna_cijena,
                vehicle_id,
            ),
        )

        connection.commit()


def get_all_sales():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                p.id,
                p.vehicle_id,
                v.marka,
                v.model,
                v.godiste,
                p.datum_prodaje,
                p.prodajna_cijena,
                p.ime_kupca,
                p.kontakt_kupca,
                p.napomena,
                v.nabavna_cijena,
                COALESCE(SUM(t.iznos), 0) AS dodatni_troskovi,
                (
                    p.prodajna_cijena
                    - v.nabavna_cijena
                    - COALESCE(SUM(t.iznos), 0)
                ) AS ostvarena_zarada
            FROM prodaje p
            INNER JOIN vozila v
                ON p.vehicle_id = v.id
            LEFT JOIN troskovi t
                ON v.id = t.vehicle_id
            GROUP BY
                p.id,
                p.vehicle_id,
                v.marka,
                v.model,
                v.godiste,
                p.datum_prodaje,
                p.prodajna_cijena,
                p.ime_kupca,
                p.kontakt_kupca,
                p.napomena,
                v.nabavna_cijena
            ORDER BY p.datum_prodaje DESC, p.id DESC
            """
        )

        return cursor.fetchall()
    
def delete_sale(sale_id):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT vehicle_id
            FROM prodaje
            WHERE id = ?
            """,
            (sale_id,),
        )

        prodaja = cursor.fetchone()

        if prodaja is None:
            return False

        vehicle_id = prodaja["vehicle_id"]

        cursor.execute(
            """
            DELETE FROM prodaje
            WHERE id = ?
            """,
            (sale_id,),
        )

        cursor.execute(
            """
            UPDATE vozila
            SET status = 'Dostupno'
            WHERE id = ?
            """,
            (vehicle_id,),
        )

        connection.commit()

        return True