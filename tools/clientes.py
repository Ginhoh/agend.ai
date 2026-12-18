from loggs.decorators import log_tool
from database import supabase

def clientes_functions(mcp):
    @mcp.tool()
    @log_tool
    def buscar_cliente_pelo_id(id: int):
        """Buscar um cliente pelo seu id"""
        try:
            data = supabase.table('clientes').select('nome', 'email', 'telefone', 'ativo').eq('id', id).execute().data
        except Exception as e:
                    return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum cliente encontrado!"
        
    @mcp.tool()
    @log_tool
    def buscar_cliente_pelo_nome(nome: str):
        """Busca um cliente pelo seu nome"""
        try:
            data = supabase.table('clientes').select('nome', 'email', 'telefone', 'ativo').eq('nome', nome.title()).execute().data
        except Exception as e:
                    return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum cliente encontrado!"

    @mcp.tool()
    @log_tool
    def buscar_cliente_pelo_email(email: str):
        """Essa ferramenta busca por um cadastro através de um email"""
        try:
            data = supabase.table('clientes').select('nome', 'email', 'telefone', 'ativo').eq('email', email.lower()).execute().data
        except Exception as e:
                    return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum cliente encontrado!"

    @mcp.tool()
    @log_tool
    def listar_clientes():
        """Listar todos os clientes cadastrados"""
        try:
            data = supabase.table('clientes').select('id', 'nome', 'email', 'telefone', 'ativo').execute().data
        except Exception as e:
            return f"ERRO: {e}"

        finally:
            return data if data else "Nenhum cliente encontrado!"


    @mcp.tool()
    @log_tool
    def adicionar_cliente(nome: str, email: str, telefone:str, data_nascimento:str) -> str:
        """"
        Cadastrar um novo cliete
        """
        try:
            supabase.table('clientes').insert({'nome':nome.title(), 'email':email.lower(), 'telefone':telefone, 'data_nascimento':data_nascimento}).execute()

        except Exception as e:
            return f"ERRO: {e}"

        finally:
  
            return "Dado inserido com sucesso!"

    @mcp.tool()
    @log_tool
    def remover_cliente_pelo_id(id:int)->str:
        """Remove cliente pelo id"""
        output = "Não foi possível remover o cliente!"
        try:
            supabase.table('clientes').delete().eq('id', id).execute()
            output = "Cliente removido com sucesso!"
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def alterar_nome_cliente_pelo_id(id: int, nome:str)->str:
        """Altera o nome do cliente pelo id"""
        output = "Não foi possível alterar o nome do cliente"
        try:
            supabase.table('clientes').update({'nome': nome.title()}).eq('id', id).execute()
            output = "Nome do cliente alterado!"
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def alterar_email_cliente_pelo_id(id: int, email:str)->str:
        """Altera o email do cliente pelo id"""
        output = "Não foi possível alterar o email do cliente"
        try:
            supabase.table('clientes').update({'email': email.lower()}).eq('id', id).execute()
            output = "Email do cliente alterado!" 
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def alterar_numero_cliente_pelo_id(id: int, telefone:str)->str:
        """Altera o phone do cliente pelo id"""
        output = "Não foi possível alterar o telefone do cliente"
        try:
            supabase.table('clientes').update({'telefone': telefone}).eq('id', id).execute()
            output = "Telefone do cliente alterado!"
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def alterar_aniversario_pelo_id_(id: int, data:str)->str:
        """Altera o nome do cliente pelo id"""
        
        output = "Não foi possível alterar a data de nascimento do cliente"
        try:
            supabase.table('clientes').update({'data_nascimento': data}).eq('id', id).execute()
            output = "Data de nascimento do cliente alterado!"

        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def inativar_cliente_pelo_id_(id: int)->str:
        """Inativa o cliente pelo id"""
        
        output = "Não foi possível inativar esse cliente"
        try:
            supabase.table('clientes').update({'ativo': False}).eq('id', id).execute()
            output = "Cliente Inativado!"
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output