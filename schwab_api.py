import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
from schwab.auth import easy_client

load_dotenv()

def authenticate(api_key, app_secret, callback_url, token_path):
    """
    Authenticate with the Schwab API and return a client object.
    """
    try:
        client = easy_client(
            api_key=api_key,
            app_secret=app_secret,
            callback_url=callback_url,
            token_path=token_path,
        )
        return client
    except Exception as e:
        print(f"Authentication failed: {e}")
        return None

def get_transactions_data(client, start_date=None, end_date=None):
    """
    Fetch trading data for a given date range.
    """
    if end_date is None:
        end_date = datetime.now()
    if start_date is None:
        start_date = end_date - timedelta(days=30)

    try:
        # First, get account numbers and hashes
        response = client.get_account_numbers()
        if response.status_code != 200:
            print(f"Error getting account numbers: {response.text}")
            return None

        account_numbers = response.json()
        if not account_numbers:
            print("No accounts found.")
            return None

        # For simplicity, we'll use the first account
        account_hash = account_numbers[0]['hashValue']

        # Now, get transactions for that account
        response = client.get_transactions(
            account_hash,
            start_date=start_date,
            end_date=end_date,
            transaction_types='TRADE'
        )

        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error getting transactions: {response.text}")
            return None
    except Exception as e:
        print(f"An error occurred while fetching transactions: {e}")
        return None

def get_mock_transactions_data(start_date=None, end_date=None):
    """
    Return mock trading data for development and testing.
    """
    return [
        {
            'transactionDate': '2024-07-22T10:30:00.000Z',
            'transactionId': 1,
            'type': 'TRADE',
            'description': 'BUY +1 SPY 100 22 JUL 24 450 CALL',
            'fees': {'fee': 0.65},
            'netAmount': -150.65,
        },
        {
            'transactionDate': '2024-07-22T11:00:00.000Z',
            'transactionId': 2,
            'type': 'TRADE',
            'description': 'SELL -1 SPY 100 22 JUL 24 455 CALL',
            'fees': {'fee': 0.65},
            'netAmount': 200.00,
        },
        {
            'transactionDate': '2024-07-23T12:00:00.000Z',
            'transactionId': 3,
            'type': 'TRADE',
            'description': 'BUY +10 SPX 100 23 JUL 24 4500 CALL',
            'fees': {'fee': 6.50},
            'netAmount': -1506.50,
        },
        {
            'transactionDate': '2024-07-23T14:00:00.000Z',
            'transactionId': 4,
            'type': 'TRADE',
            'description': 'SELL -10 SPX 100 23 JUL 24 4510 CALL',
            'fees': {'fee': 6.50},
            'netAmount': 2000.00,
        },
        {
            'transactionDate': '2024-07-24T09:30:00.000Z',
            'transactionId': 5,
            'type': 'TRADE',
            'description': 'BUY +5 AAPL 100 24 JUL 24 190 CALL',
            'fees': {'fee': 3.25},
            'netAmount': -503.25,
        }
    ]
