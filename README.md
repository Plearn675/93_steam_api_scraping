# 🎮 Steam Data Fetcher & Analyzer

This project serves as a practical introduction to working with external APIs, using the publicly available Steam Web API. It fetches structured data for popular games (price, release date, developers) and organizes the results into a clean CSV file using the Pandas library.

## Features

- **API Integration:** Connects to the Steam API's `appdetails` endpoint using the `requests` library.
- **Data Structuring:** Parses the JSON response and extracts key fields (name, release date, price).
- **Data Persistence:** Exports the collected information into a structured CSV file using Pandas.

## Setup and Installation

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/steam-api-scraper.git](https://github.com/YOUR_USERNAME/steam-api-scraper.git)
    cd steam-api-scraper
    ```
2.  **Create a Virtual Environment:**
    ```bash
    python -m venv venv
    # Activate on Windows: .\venv\Scripts\activate
    # Activate on macOS/Linux: source venv/bin/activate
    ```
3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the main script from the root directory:

```bash
python main.py