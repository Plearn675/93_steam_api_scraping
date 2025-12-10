# src/api_client.py
import requests
import json

BASE_URL = "https://store.steampowered.com/api/appdetails"


def get_app_details(app_id: int) -> dict | None:
    """
    Fetches detailed information for a single Steam application ID.

    Args:
        app_id: The Steam Application ID (e.g., 730 for CS2).

    Returns:
        A dictionary containing the game details, or None if the request fails.
    """
    params = {
        'appids': app_id,
        'cc': 'us',  # Country code (US)
        'l': 'en'  # Language (English)
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes (4xx or 5xx)

        data = response.json()

        # The API returns a dictionary where the key is the app_id
        if data and data.get(str(app_id), {}).get('success'):
            return data[str(app_id)]['data']
        else:
            # print(f"API call successful, but no data returned for ID {app_id}.")
            return None

    except requests.exceptions.RequestException as e:
        # print(f"Error fetching data for App ID {app_id}: {e}")
        return None


if __name__ == '__main__':
    # Example usage for testing this module independently
    test_id = 730
    details = get_app_details(test_id)
    if details:
        print(f"Test successful: {details.get('name')}")
    else:
        print("Test failed.")