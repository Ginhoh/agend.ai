from database import supabase
from loggs.decorators import log_tool

def servicos_function(mcp):
    """Caso deseje alterar o nome, adicione um novo serviço"""
    @mcp.tool()
    @log_tool
    def adicionar_servico(nome: str, duracao_minutos: int, preco: float )-> str:
        """Adiciona um novo serviço"""
        try:
            supabase.table('servicos').insert({'nome': nome.title(), 'duracao_minutos': duracao_minutos, 'preco': preco}).execute()
            return "Serviço inserido com sucesso!"
        except Exception as e:
            return f'ERRO: {e}'
        

    @mcp.tool()
    @log_tool
    def buscar_servico_pelo_nome(nome: str):
        """Busca o serviço pelo seu nome"""
        try:
            data = supabase.table('servicos').select('nome', 'duracao_minutos', 'preco').eq('nome', nome.title()).execute().data
        except Exception as e:
                    return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum serviço encontrado!"
            

    @mcp.tool()
    @log_tool
    def buscar_servico_pelo_id(id: str):
            """Essa função retorna um dado da query"""
            try:
                data = supabase.table('servicos').select('nome', 'duracao_minutos', 'preco').eq('id', id).execute().data
            except Exception as e:
                        return f"ERRO: {e}"
            finally:
                return data if data else "Nenhum serviço encontrado!"
                       

    @mcp.tool()
    @log_tool
    def alterar_preco_servico_pelo_id(preco: float, id:int)->str:
        """Alterar o preço do serviço pesquisando pelo seu nome"""
        try:
            supabase.table('servicos').update({'preco': preco}).eq('id', id).execute()
            output = f"Preço alterado para R${preco:.2f}"
        except Exception as e:
            return (f"ERRO: {e}")
        finally:
            return output

    @mcp.tool()
    @log_tool
    def alterar_duracao_servico(duracao: int, id:int)->str:
        """Essa função altera a duração do servico"""
        try:
            supabase.table('servicos').update({'duracao_minutos': duracao}).eq('id', id).execute()
            output = f"Duração alterada para {duracao} min"
        except Exception as e:
            return (f"ERRO: {e}")
        finally:
            return output

    @mcp.tool()
    @log_tool
    def listar_servicos():
        """Essa função retorna todos os serviços cadastrados"""
        try:
            data = supabase.table('servicos').select('id', 'nome', 'duracao_minutos', 'preco').execute().data
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum serviço encontrado!"

    @mcp.tool()
    @log_tool
    def remover_servico_pelo_id(id:int)->str:
        """Essa função deleta um serviço pelo id"""
        
        try:
            supabase.table('servicos').delete().eq('id', id).execute()
            output = "Serviço removido com sucesso!"
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output
