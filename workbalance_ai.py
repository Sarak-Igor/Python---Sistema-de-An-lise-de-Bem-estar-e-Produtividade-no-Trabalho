"""
Módulo Core - WorkBalance AI
Sistema de análise de bem-estar e produtividade no trabalho
"""

import numpy as np
import json
from datetime import datetime
from typing import List, Dict, Tuple, Optional


def calcular_media_horas(lista_colaboradores: List[Dict]) -> float:
    """
    Retorna a média de horas trabalhadas pelos colaboradores.
    
    Args:
        lista_colaboradores: Lista de dicionários com dados dos colaboradores
        
    Returns:
        Média de horas trabalhadas
    """
    if not lista_colaboradores:
        return 0.0
    
    total_horas = sum(colab['horas_trabalhadas'] for colab in lista_colaboradores)
    return total_horas / len(lista_colaboradores)


def maior_estresse(lista_colaboradores: List[Dict]) -> str:
    """
    Retorna o nome do colaborador com maior nível de estresse.
    
    Args:
        lista_colaboradores: Lista de dicionários com dados dos colaboradores
        
    Returns:
        Nome do colaborador com maior nível de estresse
    """
    if not lista_colaboradores:
        return "N/A"
    
    colaborador_max = max(lista_colaboradores, key=lambda x: x['nivel_estresse'])
    return colaborador_max['nome']


def colaboradores_produtivos(lista_colaboradores: List[Dict]) -> List[str]:
    """
    Retorna os nomes dos colaboradores que realizaram 5 ou mais tarefas.
    
    Args:
        lista_colaboradores: Lista de dicionários com dados dos colaboradores
        
    Returns:
        Lista com nomes dos colaboradores produtivos
    """
    produtivos = [
        colab['nome'] 
        for colab in lista_colaboradores 
        if colab['tarefas_concluidas'] >= 5
    ]
    return produtivos


def alerta_equilibrio(lista_colaboradores: List[Dict]) -> List[str]:
    """
    Retorna os colaboradores com estresse >= 4 e pausas <= 1.
    
    Args:
        lista_colaboradores: Lista de dicionários com dados dos colaboradores
        
    Returns:
        Lista com nomes dos colaboradores em alerta
    """
    em_alerta = [
        colab['nome'] 
        for colab in lista_colaboradores 
        if colab['nivel_estresse'] >= 4 and colab['pausas'] <= 1
    ]
    return em_alerta


def calcular_estatisticas_horas(lista_colaboradores: List[Dict]) -> Tuple[float, float]:
    """
    Calcula média e desvio padrão das horas trabalhadas usando NumPy.
    
    Args:
        lista_colaboradores: Lista de dicionários com dados dos colaboradores
        
    Returns:
        Tupla com (média, desvio_padrão)
    """
    if not lista_colaboradores:
        return (0.0, 0.0)
    
    horas = np.array([colab['horas_trabalhadas'] for colab in lista_colaboradores])
    media = np.mean(horas)
    desvio = np.std(horas)
    
    return (media, desvio)


def calcular_media_estresse(lista_colaboradores: List[Dict]) -> float:
    """
    Calcula a média do nível de estresse usando NumPy.
    
    Args:
        lista_colaboradores: Lista de dicionários com dados dos colaboradores
        
    Returns:
        Média do nível de estresse
    """
    if not lista_colaboradores:
        return 0.0
    
    estresse = np.array([colab['nivel_estresse'] for colab in lista_colaboradores])
    return np.mean(estresse)


def feedback(colaborador: Dict) -> str:
    """
    Gera uma mensagem personalizada com base no estresse e produtividade.
    
    Args:
        colaborador: Dicionário com dados de um colaborador
        
    Returns:
        Mensagem de feedback personalizada
    """
    nome = colaborador['nome']
    estresse = colaborador['nivel_estresse']
    pausas = colaborador['pausas']
    tarefas = colaborador['tarefas_concluidas']
    
    # Análise de estresse e pausas
    if estresse <= 2 and pausas >= 3:
        return f"{nome}: ótimo desempenho! Continue equilibrando suas pausas."
    elif estresse >= 4 and pausas <= 1:
        return f"{nome}: alta carga e poucas pausas. Sugestão: reorganize suas tarefas."
    elif estresse >= 4:
        return f"{nome}: nível de estresse elevado. Considere mais pausas e delegar tarefas."
    elif pausas <= 1:
        return f"{nome}: poucas pausas registradas. Lembre-se de fazer intervalos regulares."
    elif tarefas >= 5:
        return f"{nome}: excelente produtividade! Mantenha o equilíbrio entre trabalho e descanso."
    else:
        return f"{nome}: bom trabalho! Continue mantendo o equilíbrio."


def validar_dados_colaborador(colaborador: Dict) -> Tuple[bool, str]:
    """
    Valida os dados de um colaborador.
    
    Args:
        colaborador: Dicionário com dados do colaborador
        
    Returns:
        Tupla (valido, mensagem_erro)
    """
    # Validar nome
    if not colaborador.get('nome') or not colaborador['nome'].strip():
        return (False, "Nome é obrigatório")
    
    # Validar nível de estresse
    estresse = colaborador.get('nivel_estresse')
    if estresse is None or not (1 <= estresse <= 5):
        return (False, "Nível de estresse deve estar entre 1 e 5")
    
    # Validar valores numéricos
    try:
        horas = float(colaborador.get('horas_trabalhadas', 0))
        if horas < 0 or horas > 24:
            return (False, "Horas trabalhadas devem estar entre 0 e 24")
        
        pausas = int(colaborador.get('pausas', 0))
        if pausas < 0:
            return (False, "Número de pausas não pode ser negativo")
        
        tarefas = int(colaborador.get('tarefas_concluidas', 0))
        if tarefas < 0:
            return (False, "Número de tarefas não pode ser negativo")
    except (ValueError, TypeError):
        return (False, "Valores numéricos inválidos")
    
    return (True, "")


def gerar_relatorio(lista_colaboradores: List[Dict], nome_arquivo: str = "relatorio_workbalance.txt") -> str:
    """
    Gera relatório consolidado e salva em arquivo.
    
    Args:
        lista_colaboradores: Lista de dicionários com dados dos colaboradores
        nome_arquivo: Nome do arquivo para salvar o relatório
        
    Returns:
        Conteúdo do relatório como string
        
    Raises:
        IOError: Se houver erro ao escrever o arquivo
    """
    if not lista_colaboradores:
        return "Erro: Nenhum colaborador cadastrado."
    
    # Calcular estatísticas
    media_horas, desvio_horas = calcular_estatisticas_horas(lista_colaboradores)
    media_estresse = calcular_media_estresse(lista_colaboradores)
    mais_estressado = maior_estresse(lista_colaboradores)
    produtivos = colaboradores_produtivos(lista_colaboradores)
    alertas = alerta_equilibrio(lista_colaboradores)
    
    # Formatar data e hora
    data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    # Montar relatório
    relatorio = f"""RELATÓRIO WORKBALANCE AI
-------------------------
Data e Hora: {data_hora}

Média de horas trabalhadas: {media_horas:.1f}h
Desvio padrão de horas: {desvio_horas:.1f}
Média de estresse: {media_estresse:.1f}
Colaborador mais estressado: {mais_estressado}
Colaboradores com 5+ tarefas: {produtivos}
Alerta de equilíbrio: {alertas}
"""
    
    # Salvar em arquivo
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
            arquivo.write(relatorio)
    except IOError as e:
        raise IOError(f"Erro ao salvar arquivo: {str(e)}")
    
    return relatorio


def salvar_dados_json(lista_colaboradores: List[Dict], nome_arquivo: str = "dados_colaboradores.json") -> None:
    """
    Salva os dados dos colaboradores em arquivo JSON.
    
    Args:
        lista_colaboradores: Lista de dicionários com dados dos colaboradores
        nome_arquivo: Nome do arquivo JSON para salvar
        
    Raises:
        IOError: Se houver erro ao escrever o arquivo
        ValueError: Se os dados não puderem ser serializados
    """
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
            json.dump(lista_colaboradores, arquivo, ensure_ascii=False, indent=2)
    except IOError as e:
        raise IOError(f"Erro ao salvar arquivo JSON: {str(e)}")
    except (TypeError, ValueError) as e:
        raise ValueError(f"Erro ao serializar dados para JSON: {str(e)}")


def carregar_dados_json(nome_arquivo: str = "dados_colaboradores.json") -> Optional[List[Dict]]:
    """
    Carrega os dados dos colaboradores de um arquivo JSON.
    
    Args:
        nome_arquivo: Nome do arquivo JSON para carregar
        
    Returns:
        Lista de dicionários com dados dos colaboradores ou None se arquivo não existir
        
    Raises:
        IOError: Se houver erro ao ler o arquivo
        ValueError: Se o JSON estiver mal formatado
    """
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
            return dados
    except FileNotFoundError:
        return None
    except IOError as e:
        raise IOError(f"Erro ao ler arquivo JSON: {str(e)}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Erro ao decodificar JSON: {str(e)}")


def main():
    """Função principal que solicita dados de 5 colaboradores e gera relatório."""
    lista_colaboradores = []
    
    print("=" * 50)
    print("WORKBALANCE AI - Sistema de Análise de Bem-estar")
    print("=" * 50)
    print("\nCadastro de 5 colaboradores:\n")
    
    for i in range(1, 6):
        print(f"--- Colaborador {i} ---")
        
        while True:
            try:
                nome = input("Nome: ").strip()
                departamento = input("Departamento: ").strip()
                horas = float(input("Horas trabalhadas no dia: "))
                pausas = int(input("Pausas realizadas (quantidade): "))
                estresse = int(input("Nível de estresse percebido (1 a 5): "))
                tarefas = int(input("Tarefas concluídas: "))
                
                colaborador = {
                    'nome': nome,
                    'departamento': departamento,
                    'horas_trabalhadas': horas,
                    'pausas': pausas,
                    'nivel_estresse': estresse,
                    'tarefas_concluidas': tarefas
                }
                
                valido, mensagem = validar_dados_colaborador(colaborador)
                if valido:
                    lista_colaboradores.append(colaborador)
                    print("✓ Dados cadastrados com sucesso!\n")
                    break
                else:
                    print(f"✗ Erro: {mensagem}. Tente novamente.\n")
            except ValueError:
                print("✗ Erro: Valor inválido. Tente novamente.\n")
            except KeyboardInterrupt:
                print("\n\nOperação cancelada pelo usuário.")
                return
    
    # Gerar e exibir relatório
    try:
        relatorio = gerar_relatorio(lista_colaboradores)
        print("\n" + relatorio)
        
        # Exibir feedbacks individuais
        print("\n--- FEEDBACK INDIVIDUAL ---")
        for colab in lista_colaboradores:
            print(feedback(colab))
        
        print("\n✓ Relatório salvo em 'relatorio_workbalance.txt'")
    except IOError as e:
        print(f"\n✗ Erro ao salvar arquivo: {str(e)}")


if __name__ == "__main__":
    main()
