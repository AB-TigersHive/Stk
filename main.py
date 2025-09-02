import os
from dotenv import load_dotenv
import schwab_api
import google_sheets

load_dotenv()

def process_raw_data(transactions):
    """Converts a list of transaction dictionaries to a list of lists."""
    if not transactions:
        return []

    headers = list(transactions[0].keys())
    data = [headers]
    for transaction in transactions:
        row = [str(transaction.get(h, '')) for h in headers]
        data.append(row)
    return data

def filter_trades(transactions, trade_type, symbol=None):
    """
    Filters trades based on type (BUY/SELL) and symbol.
    Description format is assumed to be like 'BUY +1 SPY 100 22 JUL 24 450 CALL'
    """
    filtered_transactions = []
    for t in transactions:
        desc = t.get('description', '')

        is_call = 'CALL' in desc.upper()
        is_put = 'PUT' in desc.upper()

        # For this project, we only care about calls
        if not is_call:
            continue

        if trade_type == 'long' and 'BUY' in desc.upper().split()[0]:
             if symbol:
                if symbol in desc.upper():
                    filtered_transactions.append(t)
             else:
                filtered_transactions.append(t)
        elif trade_type == 'short' and 'SELL' in desc.upper().split()[0]:
            if symbol:
                if symbol in desc.upper():
                    filtered_transactions.append(t)
            else:
                filtered_transactions.append(t)

    return filtered_transactions


def filter_symbol_trades(transactions, symbol):
    """Filters trades for a specific symbol (SPX or SPY)."""
    return [t for t in transactions if symbol in t.get('description', '').upper()]


def main():
    """Main function to fetch data and write to Google Sheets."""
    # --- Schwab API ---
    # In a real application, you would uncomment the following lines
    # schwab_api_key = os.getenv("SCHWAB_API_KEY")
    # schwab_app_secret = os.getenv("SCHWAB_APP_SECRET")
    # schwab_callback_url = os.getenv("SCHWAB_CALLBACK_URL")
    # schwab_token_path = "schwab_token.json"
    # schwab_client = schwab_api.authenticate(schwab_api_key, schwab_app_secret, schwab_callback_url, schwab_token_path)
    # if not schwab_client:
    #     return
    # transactions = schwab_api.get_transactions_data(schwab_client)

    # Using mock data for development
    transactions = schwab_api.get_mock_transactions_data()

    if not transactions:
        print("No transactions found.")
        return

    # --- Process Data ---
    raw_data_for_sheet = process_raw_data(transactions)
    long_calls = filter_trades(transactions, 'long')
    short_calls = filter_trades(transactions, 'short')
    spx_trades = filter_symbol_trades(transactions, 'SPX')
    spy_trades = filter_symbol_trades(transactions, 'SPY')

    long_calls_for_sheet = process_raw_data(long_calls)
    short_calls_for_sheet = process_raw_data(short_calls)
    spx_trades_for_sheet = process_raw_data(spx_trades)
    spy_trades_for_sheet = process_raw_data(spy_trades)


    # --- Google Sheets API ---
    google_credentials_path = os.getenv("GOOGLE_CREDENTIALS_PATH")

    # The following is a simulation of what would happen.
    # In a real run, this would require user interaction for OAuth.
    print("--- Simulating Google Sheets Operations ---")
    print("\n1. Authenticating with Google...")
    # service = google_sheets.authenticate(google_credentials_path)
    # if not service:
    #     return
    print("   Authentication successful (simulated).")

    print("\n2. Creating workbook...")
    # spreadsheet_id = google_sheets.create_workbook(service, "Schwab Trading Data")
    # if not spreadsheet_id:
    #     return
    spreadsheet_id = "mock_spreadsheet_id"
    print(f"   Workbook created with ID: {spreadsheet_id} (simulated).")

    print("\n3. Creating sheets...")
    # google_sheets.delete_sheet(service, spreadsheet_id, 0) # Delete default sheet
    # google_sheets.add_sheet(service, spreadsheet_id, "Raw Data")
    # google_sheets.add_sheet(service, spreadsheet_id, "Call Trades")
    # google_sheets.add_sheet(service, spreadsheet_id, "SPX & SPY Trades")
    print("   Sheets 'Raw Data', 'Call Trades', 'SPX & SPY Trades' created (simulated).")

    print("\n4. Writing data to sheets...")
    print("\n--- Raw Data ---")
    for row in raw_data_for_sheet:
        print(row)
    # google_sheets.write_data(service, spreadsheet_id, "Raw Data!A1", raw_data_for_sheet)

    print("\n--- Long Call Trades ---")
    for row in long_calls_for_sheet:
        print(row)
    # google_sheets.write_data(service, spreadsheet_id, "Call Trades!A1", long_calls_for_sheet)

    print("\n--- Short Call Trades ---")
    # Adding a separator row
    # separator = [["--- Short Calls ---"]]
    # google_sheets.write_data(service, spreadsheet_id, "Call Trades!A10", separator) # Adjust row as needed
    for row in short_calls_for_sheet:
        print(row)
    # google_sheets.write_data(service, spreadsheet_id, "Call Trades!A11", short_calls_for_sheet) # Adjust row as needed

    print("\n--- SPX Trades ---")
    for row in spx_trades_for_sheet:
        print(row)
    # google_sheets.write_data(service, spreadsheet_id, "'SPX & SPY Trades'!A1", spx_trades_for_sheet)

    print("\n--- SPY Trades ---")
    # separator = [["--- SPY Trades ---"]]
    # google_sheets.write_data(service, spreadsheet_id, "'SPX & SPY Trades'!A10", separator) # Adjust row as needed
    for row in spy_trades_for_sheet:
        print(row)
    # google_sheets.write_data(service, spreadsheet_id, "'SPX & SPY Trades'!A11", spy_trades_for_sheet) # Adjust row as needed
    print("\n--- Simulation Complete ---")

if __name__ == "__main__":
    main()
