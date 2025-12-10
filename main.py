# main.py
import pandas as pd
from src.api_client import get_app_details


def fetch_and_process_data():
    """
    Main function to orchestrate the fetching and processing of Steam data.
    """
    print("Starting Steam API data fetch...")

    # ------------------------------------------------------------------------
    # STEP 1: DEFINE APP IDs
    # We will use some popular App IDs to start:
    # 730: Counter-Strike 2, 570: Dota 2, 292030: The Witcher 3
    # ------------------------------------------------------------------------
    app_ids = [730, 570, 292030]

    all_game_data = []

    for app_id in app_ids:
        details = get_app_details(app_id)
        if details:
            # 1. Check if the game is free
            is_free = details.get('is_free', False)

            # 2. Determine price based on 'is_free' flag
            if is_free:
                price_display = "Free"
            else:
                # If not free, try to get the formatted price. If price_overview doesn't exist, use 'N/A'.
                price_overview = details.get('price_overview', {})
                price_display = price_overview.get('initial_formatted', 'N/A')

            extracted_data = {
                'app_id': app_id,
                'name': details.get('name'),
                'release_date': details.get('release_date', {}).get('date'),
                'developers': ", ".join(details.get('developers', [])),
                'price_usd': price_display,  # <-- CORRECTED LINE
            }
            all_game_data.append(extracted_data)
            print(f"Successfully fetched data for App ID: {app_id}")
        else:
            print(f"Could not fetch details for App ID: {app_id}")

    # ------------------------------------------------------------------------
    # STEP 2: CREATE AND SAVE CSV
    # ------------------------------------------------------------------------
    if all_game_data:
        df = pd.DataFrame(all_game_data)
        output_file = "steam_games_data.csv"
        df.to_csv(output_file, index=False)
        print(f"\n✅ Data processing complete. Saved {len(df)} records to {output_file}")
    else:
        print("\n❌ No data was successfully fetched to create a CSV.")


if __name__ == "__main__":
    fetch_and_process_data()