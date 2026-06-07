import requests


FHIR_BASE_URL = "https://hapi.fhir.org/baseR4"


def test_connection():
    response = requests.get(
        f"{FHIR_BASE_URL}/Patient?_count=1",
        timeout=30
    )

    print(f"Status Code: {response.status_code}")