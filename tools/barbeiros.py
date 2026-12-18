from database import supabase
from loggs.decorators import log_tool
def barbeiros_function(mcp):
    
    @mcp.tool()
    @log_tool
    def listar_barbeiros():
        """Essa função retorna todos os dados da parte de barbeiros"""
        try:
            data = supabase.table('barbeiros').select('id', 'nome', 'ativo').execute().data
        except Exception as e:
            return f"ERRO: {e}"

        finally:
            return data if data else "Nenhum barbeiro encontrado!"

    @mcp.tool()
    @log_tool
    def adicionar_barbeiro(nome: str) -> str:
        """Adicionar um novo barbeiro"""
        try:
            supabase.table('barbeiros').insert({'nome': nome.title()}).execute()

        except Exception as e:
                    return f"ERRO: {e}"

        finally:
            return "Barbeiro inserido com sucesso!"

    @mcp.tool()
    @log_tool
    def buscar_barbeiro_pelo_id(id: int):
        """Pesquisar por um barbeiro pelo seu id"""
        try:
            data = supabase.table('barbeiros').select('id', 'nome', 'ativo').eq('id', id).execute().data
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum barbeiro encontrado!"

    @mcp.tool()
    @log_tool
    def buscar_barbeiro_pelo_nome(nome: str):
        """Essa função busca um barbeiro pelo nome"""
        try:
            data = supabase.table('barbeiros').select('id', 'nome', 'ativo').eq('nome', nome.title()).execute().data
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum barbeiro encontrado!"


    @mcp.tool()
    @log_tool
    def desativar_barbeiro(id: int) -> str:
        """Desativar um barbeiro pelo seu id"""
        try:
            supabase.table('barbeiros').update({'ativo': False}).eq('id', id).execute()
            output = f'Barbeiro com id {id} desativado com sucesso!'

        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def ativar_barbeiro(id: int) -> str:
        """Essa função sativa um barbeiro pelo seu id"""
        try:
            supabase.table('barbeiros').update({'ativo': True}).eq('id', id).execute()
            output = f'Barbeiro com id {id} ativado com sucesso!'

        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def remover_barbeiro(id: int) -> str:
        """Essa função exclui um barbeiro pelo id"""
        try:
            supabase.table('barbeiros').delete().eq('id', id).execute()
            output = "Barbeiro excluido com sucesso!"
        except Exception as e:
            return (f"ERRO: {e}")
        finally:
            return output

    @mcp.tool()
    @log_tool
    def alterar_nome_barbeiro_pelo_id(id: int, name:str)->str:
        """Altera o nome do barbeiro pelo id"""
        output = "Não foi possível alterar o nome do barbeiro"
        try:
            supabase.table('barbeiros').update({'nome': name.title()}).eq('id', id).execute()
            output = "Nome do barbeiro alterado!"
            
        except Exception as e:
            return f"ERRO: {e}"
        finally:
         
            return output