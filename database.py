from dotenv import load_dotenv
import os
from supabase import create_client, Client
from datetime import datetime

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_SECRET_KEY")


supabase: Client = create_client(url, key)

if __name__ == "__main__":
    # try: 
    #     response = supabase.table('clientes').select('*').execute()
    #     print(response.data)
    # except Exception as e:
    #     print(e)

  
    try:
        dados_agendamentos = supabase.table('agendamentos').select('*').like('data_hora_inicio', f'22/12/2026%').eq('barbeiro_id', 1).execute().data
        agendamentos = {}
        for info in dados_agendamentos:
            agendamentos[info['id']] = {'Id do Barbeiro': info['barbeiro_id'],'Id do Cliente': info['id_cliente'],'Serviço': info['servico_id'],'Data': datetime.strptime(info['data_hora_inicio'], "%d/%m/%Y %H:%M"),'Fim': datetime.strptime(info['data_hora_fim'], "%d/%m/%Y %H:%M"),'Status': info['status']}        
        

        print(agendamentos)
    except Exception as e:
        print(f"ERRO: {e}")


