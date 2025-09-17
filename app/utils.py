from django.db import connection
import pandas as pd
from sqids import Sqids
from django.conf import settings

def read_sql(query, params=None):
    try:
        with connection.cursor() as cursor:
            if params is None:
                cursor.execute(query)
            else:
                cursor.execute(query, params)
            # Fetch column names and values separately
            columns = [col[0] for col in cursor.description]
            raw = []
            for row in cursor.fetchall():
                # Create a dictionary for each row with proper encoding
                row_dict = {}
                for i, value in enumerate(row):
                    # Handle string values that might contain non-UTF-8 characters
                    if isinstance(value, str):
                        try:
                            # Try to encode as UTF-8 and then decode to ensure valid UTF-8
                            value = value.encode('utf-8', errors='replace').decode('utf-8')
                        except Exception as e:
                            print(f"Encoding error for value: {value}, error: {e}")
                            # Replace problematic characters with a replacement character
                            value = value.encode('ascii', errors='replace').decode('ascii')
                    row_dict[columns[i]] = value
                raw.append(row_dict)
            result = pd.DataFrame(raw)
    except Exception as e:
        print(e)
        result = pd.DataFrame()
    return result

def date_format(x):
    if pd.isnull(x):
        return ""
    else:
        try:
            return x.strftime('%Y-%m-%d')
        except:
            return x
    
def get_sqids():
    return Sqids(alphabet=settings.SQIDS_ALPHABET, min_length=settings.SQIDS_MIN_LENGTH)

def encode_user_id(user_id):
    sqids = get_sqids()
    return sqids.encode([user_id])

def decode_user_id(user_id):
    sqids = get_sqids()
    decoded = sqids.decode(encoded_id)
    return decoded[0] if decoded else None