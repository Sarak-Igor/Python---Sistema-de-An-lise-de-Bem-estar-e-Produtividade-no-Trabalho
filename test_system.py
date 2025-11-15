"""
Script de teste para validar o sistema WorkBalance AI
"""

import workbalance_ai as wb


def testar_sistema():
    """Testa todas as funcionalidades do sistema."""
    
    print("=" * 50)
    print("TESTE DO SISTEMA WORKBALANCE AI")
    print("=" * 50)
    
    # Dados de teste
    colaboradores_teste = [
        {
            'nome': 'Ana',
            'departamento': 'TI',
            'horas_trabalhadas': 8.5,
            'pausas': 2,
            'nivel_estresse': 4,
            'tarefas_concluidas': 6
        },
        {
            'nome': 'Pedro',
            'departamento': 'Vendas',
            'horas_trabalhadas': 7.5,
            'pausas': 3,
            'nivel_estresse': 2,
            'tarefas_concluidas': 5
        },
        {
            'nome': 'Luiza',
            'departamento': 'RH',
            'horas_trabalhadas': 8.0,
            'pausas': 2,
            'nivel_estresse': 3,
            'tarefas_concluidas': 7
        },
        {
            'nome': 'Carla',
            'departamento': 'Financeiro',
            'horas_trabalhadas': 9.0,
            'pausas': 1,
            'nivel_estresse': 4,
            'tarefas_concluidas': 4
        },
        {
            'nome': 'Marcos',
            'departamento': 'Marketing',
            'horas_trabalhadas': 7.0,
            'pausas': 1,
            'nivel_estresse': 5,
            'tarefas_concluidas': 3
        }
    ]
    
    print("\n1. Testando função calcular_media_horas()...")
    media = wb.calcular_media_horas(colaboradores_teste)
    print(f"   [OK] Media de horas: {media:.1f}h")
    assert media > 0, "Erro: media deve ser maior que zero"
    
    print("\n2. Testando funcao maior_estresse()...")
    mais_estressado = wb.maior_estresse(colaboradores_teste)
    print(f"   [OK] Colaborador mais estressado: {mais_estressado}")
    assert mais_estressado == 'Marcos', "Erro: Marcos deveria ser o mais estressado"
    
    print("\n3. Testando funcao colaboradores_produtivos()...")
    produtivos = wb.colaboradores_produtivos(colaboradores_teste)
    print(f"   [OK] Colaboradores produtivos: {produtivos}")
    assert 'Pedro' in produtivos, "Erro: Pedro deveria estar na lista"
    assert 'Luiza' in produtivos, "Erro: Luiza deveria estar na lista"
    
    print("\n4. Testando funcao alerta_equilibrio()...")
    alertas = wb.alerta_equilibrio(colaboradores_teste)
    print(f"   [OK] Colaboradores em alerta: {alertas}")
    assert 'Carla' in alertas, "Erro: Carla deveria estar em alerta"
    assert 'Marcos' in alertas, "Erro: Marcos deveria estar em alerta"
    
    print("\n5. Testando calculos NumPy...")
    media_horas, desvio_horas = wb.calcular_estatisticas_horas(colaboradores_teste)
    media_estresse = wb.calcular_media_estresse(colaboradores_teste)
    print(f"   [OK] Media de horas (NumPy): {media_horas:.1f}h")
    print(f"   [OK] Desvio padrao: {desvio_horas:.1f}")
    print(f"   [OK] Media de estresse (NumPy): {media_estresse:.1f}")
    
    print("\n6. Testando funcao feedback()...")
    for colab in colaboradores_teste:
        feedback_msg = wb.feedback(colab)
        print(f"   [OK] {feedback_msg}")
    
    print("\n7. Testando funcao gerar_relatorio()...")
    try:
        relatorio = wb.gerar_relatorio(colaboradores_teste, "teste_relatorio.txt")
        print("   [OK] Relatorio gerado com sucesso!")
        print("\n" + relatorio)
    except Exception as e:
        print(f"   [ERRO] Erro ao gerar relatorio: {e}")
        raise
    
    print("\n8. Testando validacao de dados...")
    # Teste com dados inválidos
    colab_invalido = {
        'nome': '',
        'departamento': 'TI',
        'horas_trabalhadas': 8.0,
        'pausas': 2,
        'nivel_estresse': 6,  # Invalido
        'tarefas_concluidas': 5
    }
    valido, mensagem = wb.validar_dados_colaborador(colab_invalido)
    assert not valido, "Erro: deveria detectar dados invalidos"
    print(f"   [OK] Validacao funcionando: {mensagem}")
    
    print("\n" + "=" * 50)
    print("[OK] TODOS OS TESTES PASSARAM COM SUCESSO!")
    print("=" * 50)


if __name__ == "__main__":
    testar_sistema()

