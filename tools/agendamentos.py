from sqlite3 import Cursor, Connection
from database import supabase
from datetime import date, datetime, timedelta

from loggs.decorators import log_tool

def dia_semana_data(data:str)->str:
        # Cria uma data (ano, mês, dia) TEM QUE SER DO TIPO INTEIRO
        dia = int(data[:2])
        mes = int(data[3:5])
        ano = int(data[6:])
        d = date(ano, mes, dia)
        # Retorna um número de 0 (segunda) a 6 (domingo)
        numero_dia = d.weekday()
        match numero_dia:
            case 0: return "Segunda"
            case 1: return "Terca"
            case 2: return "Quarta"
            case 3: return "Quinta"
            case 4: return "Sexta"
            case 5: return "Sabado"
            case 6: return "Domingo"


def agendamentos_function(mcp):
    # Não pode mudar o horário pelo id do cliente, pode ter conflito com outros agendamentos

    # Configurar padrões do agente para os status
    @mcp.tool() # Arrumar serviços
    @log_tool
    def agendar_servico(id_cliente: int, barbeiro_id:int, servico:int, data_hora_inicio:str, data_hora_fim: str)->str:
        """Adiciona um agendamento de serviço na tabela"""

        output = "Não foi possível inserir um novo agendamento"
        try:
            supabase.table('agendamentos').insert({
                "id_cliente": id_cliente,
                "barbeiro_id": barbeiro_id,
                "servico_id": servico,
                "data_hora_inicio": data_hora_inicio,
                "data_hora_fim": data_hora_fim
            }).execute()
            output = "Agendamento inserido com sucesso!"

        except Exception as e:
            return f'ERRO {e}'
        finally:
            return output

    @mcp.tool() 
    @log_tool
    def cancelar_agendamento(id:int)->str:
        """Remove um agendamento de serviço na tabela"""

        output = "Não foi possível cancelar o agendamento"
        try:
            supabase.table('agendamentos').delete().eq('id', id).execute()
            output = "Agendamento cancelado com sucesso!"

        except Exception as e:
            return f'ERRO {e}'
        finally:

            return output

    @mcp.tool() 
    @log_tool
    def alterar_data_agendamento_pelo_id(id:int, data_hora_inicio: str, data_hora_fim: str)->str:
        """Atualiza o horário de um agendamento pelo id"""

        output = "Não foi possível alterar data do agendamento"
        try:
            supabase.table('agendamentos').update({
                "data_hora_inicio": data_hora_inicio,
                "data_hora_fim": data_hora_fim
            }).eq('id', id).execute()
            output = "Data do agendamento alterada com sucesso!"

        except Exception as e:
            return f'ERRO {e}'
        finally:

            return output

    @mcp.tool()
    @log_tool
    def consultar_agendamento(id: int) -> str:
        """Busca os detalhes de um agendamento específico"""
        output = "Não foi possível consultar o agendamento"
        try:
            data =supabase.table('agendamentos').select("id_cliente", "barbeiro_id", "servico_id", "data_hora_inicio", "data_hora_fim", "status").eq('id', id).execute().data
                     
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data if data else output

    @mcp.tool()
    @log_tool
    def listar_agendamento_cliente(id_cliente: int) -> dict:
        """Lista agendamentos de um cliente (histórico/futuro)"""
        output = {}
        try:
            data = supabase.table('agendamentos').select("id_cliente", "barbeiro_id", "servico_id", "data_hora_inicio", "data_hora_fim", "status").eq('id_cliente', id_cliente).execute().data
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data if data else output

    @mcp.tool()
    @log_tool
    def ultimo_agendamento_cliente(id_cliente: int):
        """Lista agendamentos de um cliente (histórico/futuro)"""
        output = "Agendamento não encontrado"
        try:
            data = supabase.table('agendamentos').select("id_cliente", "barbeiro_id", "servico_id", "data_hora_inicio", "data_hora_fim", "status").eq('id_cliente', id_cliente).execute().data
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data[-1] if data else output


    @mcp.tool()
    @log_tool
    def listar_agendamentos_barbeiro(barbeiro_id: int) -> dict:
        """Lista agendamentos de um cliente (histórico/futuro)"""
        output = {}
        try:
            data = supabase.table('agendamentos').select("id_cliente", "barbeiro_id", "servico_id", "data_hora_inicio", "data_hora_fim", "status").eq('barbeiro_id', barbeiro_id).execute().data
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data if data else output

    @mcp.tool()
    @log_tool
    def listar_ultimo_agendamento_barbeiro(barbeiro_id: int) -> dict:
        """Lista o último agendamento de um barbeiro (histórico/futuro)"""
        output = {}
        try:
            data = supabase.table('agendamentos').select("id_cliente", "barbeiro_id", "servico_id", "data_hora_inicio", "data_hora_fim", "status").eq('barbeiro_id', barbeiro_id).execute().data
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return data[-1] if data else output

    @mcp.tool()
    @log_tool
    def concluir_agendamento(id: int) -> str:
        """Marca o agendamento como concluído depois que o atendimento realmente aconteceu"""
        output = "Não foi possível concluir o agendamento"
        try:
            supabase.table('agendamentos').update({'status': 'Concluido'}).eq('id', id).execute()
            output = "Agendamento concluído!"
        
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def marcar_no_show(id: int) -> str:
        """Marca o agendamento (pelo id) como que o cliente não apareceu"""
        output = "Não foi possível atualizar o agendamento"
        try:
            supabase.table('agendamentos').update({'status': 'Faltante'}).eq('id', id).execute()
            output = "Agendamento atualizado!"
        
        except Exception as e:
            return f"ERRO: {e}"
        finally:
            return output

    @mcp.tool()
    @log_tool
    def agendamentos_disponiveis_dia_por_barbeiro(barbeiro_id: int,data: str) -> list:
        """Consulta datas disponíveis de APENAS UM BARBEIRO em um determinado dia. Formato da data: DD/MM/YYYY"""
        horarios_possiveis = []

        try:
            servicos = {}
            dados_servico = supabase.table('servicos').select('id', 'nome', 'duracao_minutos').execute().data

            for result in dados_servico:
                servicos[result['id']] = (result['nome'], result['duracao_minutos'])

            dados_horarios = supabase.table('horarios_trabalho').select('hora_inicio', 'hora_fim').eq('dia_semana', dia_semana_data(data).title()).eq('barbeiro_id', barbeiro_id).execute().data

            hora_inicio = dados_horarios[0]['hora_inicio']
            hora_fim = dados_horarios[0]['hora_fim']

            dados_agendamentos = supabase.table('agendamentos').select('*').like('data_hora_inicio', f'{data}%').eq('barbeiro_id', barbeiro_id).execute().data
            agendamentos = {}
            for info in dados_agendamentos:
                agendamentos[info['id']] = {'Id do Barbeiro': info['barbeiro_id'],'Id do Cliente': info['id_cliente'],'Serviço': info['servico_id'],'Data': datetime.strptime(info['data_hora_inicio'], "%d/%m/%Y %H:%M"),'Fim': datetime.strptime(info['data_hora_fim'], "%d/%m/%Y %H:%M"),'Status': info['status']}          

            inicio_janela = datetime.strptime(f'{data} {hora_inicio}',"%d/%m/%Y %H:%M")
            fim_janela = datetime.strptime(f'{data} {hora_fim}',"%d/%m/%Y %H:%M")

            bloqueios = supabase.table('bloqueios').select('nome', 'data_hora_inicio', 'data_hora_fim').eq('barbeiro_id', barbeiro_id).execute().data
        
            nome_servico, duracao_servico = servicos[1]
            duracao_servico = timedelta(minutes=int(duracao_servico))
            horario_atual = inicio_janela
            marcados = []

            for cortes in agendamentos:
                marcados.append({'data':agendamentos[cortes]['Data'],'servico':int(agendamentos[cortes]['Serviço'])})
        
            while True:
                if horario_atual >= fim_janela: 
                    break
                elif len(marcados) > 0:
                    for indisponivel in bloqueios:
                                while indisponivel['fim'] >= horario_atual >= indisponivel['inicio']:
                                    horarios_possiveis.append(indisponivel['nome'])
                                    horario_atual += duracao_servico 


                    for hora in marcados:
                        selecionado = hora['data']
                                    
                        calculo = horario_atual - selecionado

                        if selecionado > horario_atual:
                                        calculo = selecionado - horario_atual
                                        
                        if selecionado == horario_atual or calculo <= timedelta(days=0, hours=0, minutes=25):
                                        horario_atual += timedelta(days=0, hours=0, minutes=servicos[hora['servico']][1])
                                        break
                        
                        elif horario_atual.strftime("%d/%m/%Y %H:%M") not in horarios_possiveis and horario_atual.strftime("%d/%m/%Y %H:%M") not in marcados:  
                            horarios_possiveis.append(horario_atual.strftime("%d/%m/%Y %H:%M"))

                        horario_atual += duracao_servico
                else:  
                    horarios_possiveis.append(horario_atual.strftime("%d/%m/%Y %H:%M"))
                    horario_atual += duracao_servico
        

        except Exception as e:
            return f"ERRO: {e}"
        
        finally:
            return horarios_possiveis

    @mcp.tool()
    @log_tool
    def listar_agendamentos_dia(data: str):
        """Lista serviços agendados em um determinado dia."""
        try:
            agendamentos = supabase.table('agendamentos').select('*').like('data_hora_inicio', f'{data}%').execute().data
        except Exception as e:
            return f"ERRO: {e}"
        
        finally:
            return agendamentos

        