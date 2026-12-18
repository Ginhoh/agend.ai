from database import supabase
from loggs.decorators import log_tool

def bloqueios_functions(mcp):
    @mcp.tool()
    @log_tool
    def buscar_bloqueio_pelo_id(id: int):
        """Buscar um bloqueio pelo seu id"""
        try:
            data = supabase.table('bloqueios').select('nome', 'barbeiro_id', 'data_hora_inicio', 'data_hora_fim').eq('id', id).execute().data
        except Exception as e:
                    return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum bloqueio encontrado!"
        
    @mcp.tool()
    @log_tool
    def buscar_bloqueio_pelo_nome(nome: str):
        """Busca um bloqueio pelo seu nome"""
        try:
            data = supabase.table('bloqueios').select('nome', 'barbeiro_id', 'data_hora_inicio', 'data_hora_fim').eq('nome', nome.title()).execute().data
        except Exception as e:
                    return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum bloqueio encontrado!"

    @mcp.tool()
    @log_tool
    def buscar_bloqueio_pelo_barbeiro_id(barbeiro_id: int):
        """Essa ferramenta busca por um bloqueio através do id do barbeiro"""
        try:
            data = supabase.table('bloqueios').select('nome', 'barbeiro_id', 'data_hora_inicio', 'data_hora_fim').eq('barbeiro_id', barbeiro_id).execute().data
        except Exception as e:
                    return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum bloqueio encontrado!"

    @mcp.tool()
    @log_tool
    def buscar_bloqueio_pelo_data_hora_inicio(data_hora_inicio: str):
        """Essa ferramenta busca por um bloqueio através da data e hora de início"""
        try:
            data = supabase.table('bloqueios').select('nome', 'barbeiro_id', 'data_hora_inicio', 'data_hora_fim').eq('data_hora_inicio', data_hora_inicio).execute().data
        except Exception as e:
                    return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum bloqueio encontrado!"

    @mcp.tool()
    @log_tool
    def listar_bloqueios():
        """Listar todos os bloqueios cadastrados"""
        try:
            data = supabase.table('bloqueios').select('nome', 'barbeiro_id', 'data_hora_inicio', 'data_hora_fim').execute().data
        except Exception as e:
                    return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum bloqueio encontrado!"



    @mcp.tool()
    @log_tool
    def adicionar_bloqueio(nome: str, barbeiro_id: int, data_hora_inicio:str, data_hora_fim:str) -> str:
        """"
        Cadastrar um novo bloqueio
        """
        try:
            data = supabase.table('bloqueios').insert({'nome': nome.title(), 'barbeiro_id': barbeiro_id, 'data_hora_inicio': data_hora_inicio, 'data_hora_fim': data_hora_fim}).execute().data
        except Exception as e:
                    return f"ERRO: {e}"
    
          

    @mcp.tool()
    @log_tool
    def remover_bloqueio_pelo_id(id:int)->str:

        """Remove bloqueio pelo seu id"""
        output = "Não foi possível remover o bloqueio!"
        try:
            data = supabase.table('bloqueios').delete().eq('id', id).execute().data
            output = "Bloqueio removido com sucesso!"
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def alterar_nome_bloqueio_pelo_id(id: int, nome:str)->str:
        """Altera o nome do bloqueio pelo id"""
        output = "Não foi possível alterar o nome do bloqueio"
        try:
            data = supabase.table('bloqueios').update({'nome': nome.title()}).eq('id', id).execute().data
            output = "Nome do bloqueio alterado!"
        except Exception as e:
            return f"ERRO: {e}"
        finally:                    
            return output

    @mcp.tool()
    @log_tool
    def alterar_horario_bloqueio_pelo_id(id: int, data_hora_inicio:str, data_hora_fim)->str:
        """Altera o horário do bloqueio pelo id"""
        output = "Não foi possível alterar o bloqueio do barbeiro"
        try:
            data = supabase.table('bloqueios').update({'data_hora_inicio': data_hora_inicio, 'data_hora_fim': data_hora_fim}).eq('id', id).execute().data
            output = "Bloqueio do barbeiro alterado!"
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

   