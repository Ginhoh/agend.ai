from dotenv import load_dotenv
import os
from supabase import create_client, Client

load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_SECRET_KEY")

supabase: Client = create_client(url, key)

if __name__ == "__main__":
    try: 
        response = supabase.table('clientes').select('*').execute()
        print(response.data)
    except Exception as e:
        print(e)

