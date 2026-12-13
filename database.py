import psycopg2
from getpass import getpass



def get_connection():
    conn = psycopg2.connect (
    host = "localhost",
    user = "postgres",
    database = "PyBank_db",
    password = getpass("Enter postgreSQL password: "),
    port = 5432
)
    return conn


