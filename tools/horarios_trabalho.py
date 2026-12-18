from loggs.decorators import log_tool
from database import supabase

def horarios_trabalho_function(mcp):
    """
    ATENÇÃO: é recomendável que não faça alteraçoes do barbeiro_id, caso precise fazer uma alteração, crie um novo dado e exclua o anterior.
    """

    @mcp.tool()
    @log_tool
    def adicionar_horario_trabalho(barbeiro_id: int,dia_semana:str, hora_inicio : str, hora_fim: str)->str:
        """Cria um novo horário de trabalho"""
        output = "Não foi possível criar o horário de trabalho, tente novamente!"
        try:
            supabase.table('horarios_trabalho').insert({'barbeiro_id':barbeiro_id, 'dia_semana': dia_semana.title(), 'hora_inicio': hora_inicio, 'hora_fim': hora_fim}).execute()
            output = "Horário adicionado!"
          
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def remover_horario_trabalho_pelo_id(id)->str:
        """Remove horário de trabalho pelo id do horário"""
        output = 'Não foi possível remover.'
        try:
            supabase.table('horarios_trabalho').delete().eq('id', id).execute()
            output = "Horário de Trabalho removido com sucesso!"
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def listar_horarios_trabalho():
        """Exibe todos horários de trabalho"""
        try:
            data = supabase.table('horarios_trabalho').select('id', 'barbeiro_id', 'dia_semana', 'hora_inicio', 'hora_fim').execute().data

        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum horário de trabalho encontrado!"

    @mcp.tool()
    @log_tool
    def listar_horarios_trabalho_pelo_barbeiro_id(barbeiro_id: int):
        """Exibe todos horários de trabalho"""
        try:
            response = supabase.table('horarios_trabalho').select('id', 'barbeiro_id', 'dia_semana', 'hora_inicio', 'hora_fim').eq('barbeiro_id', barbeiro_id).execute()
            data = response.data

        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data if data else "Nenhum horário de trabalho encontrado!"


    @mcp.tool()
    @log_tool
    def alterar_hora_inicio_pelo_id(id: int, hora_inicio:str)->str:
        """Altera hora de início do barbeiro pelo id do horário"""
        output = "Não foi possível alterar o horário inicial"
        try:
            supabase.table('horarios_trabalho').update({'hora_inicio': hora_inicio}).eq('id', id).execute()
            output = "Horário de início alterado!"

        except Exception as e:
            return f"ERRO: {e}"
        finally:

            return output

    @mcp.tool()
    @log_tool
    def alterar_hora_final_pelo_id(id: int, hora_final:str)->str:
            """Altera hora de término do barbeiro pelo id do horário"""
            output = "Não foi possível alterar o horário final"
            try:
                supabase.table('horarios_trabalho').update({'hora_fim' : hora_final}).eq('id', id).execute()
                output = "Horário de término alterado!"
            except Exception as e:
                return f"ERRO: {e}"
            finally:
                return output

   