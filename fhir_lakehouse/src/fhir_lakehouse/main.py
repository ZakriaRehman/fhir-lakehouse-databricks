from fhir_lakehouse.ingestion.fhir_client import test_connection


def main():
    print("FHIR Lakehouse Pipeline Started")
    test_connection()