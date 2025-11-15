"""
Interface Streamlit - WorkBalance AI
Sistema de análise de bem-estar e produtividade no trabalho
"""

import streamlit as st
import workbalance_ai as wb
from datetime import datetime


def main():
    """Função principal da aplicação Streamlit."""
    
    # Configuração da página
    st.set_page_config(
        page_title="WorkBalance AI",
        layout="wide"
    )
    
    # Título e descrição
    st.title("WorkBalance AI")
    st.markdown("### Sistema de Análise de Bem-estar e Produtividade no Trabalho")
    st.markdown("---")
    
    # Inicializar lista de colaboradores na sessão
    if 'colaboradores' not in st.session_state:
        # Tentar carregar dados do JSON se existir
        try:
            dados_carregados = wb.carregar_dados_json("dados_colaboradores.json")
            if dados_carregados:
                st.session_state.colaboradores = dados_carregados
                # Preencher campos com dados carregados
                for i, colab in enumerate(dados_carregados, 1):
                    if i <= 5:
                        st.session_state[f"dept_{i}"] = colab.get('departamento', '')
                        st.session_state[f"horas_{i}"] = colab.get('horas_trabalhadas', 8.0)
                        st.session_state[f"pausas_{i}"] = colab.get('pausas', 2)
                        st.session_state[f"estresse_{i}"] = colab.get('nivel_estresse', 3)
                        st.session_state[f"tarefas_{i}"] = colab.get('tarefas_concluidas', 5)
            else:
                st.session_state.colaboradores = []
        except (IOError, ValueError) as e:
            st.warning(f"Não foi possível carregar dados salvos: {str(e)}")
            st.session_state.colaboradores = []
    
    # Sidebar com informações
    with st.sidebar:
        st.header("Informações")
        st.markdown("""
        **Instruções:**
        1. Preencha os dados dos 5 colaboradores
        2. Clique em "Gerar Relatório"
        3. Visualize os resultados e feedbacks
        
        **Campos:**
        - Nível de estresse: 1 (baixo) a 5 (alto)
        - Horas trabalhadas: 0 a 24 horas
        """)
    
    # Verificar se precisa carregar exemplo (ANTES de criar widgets)
    if 'carregar_exemplo_flag' not in st.session_state:
        st.session_state.carregar_exemplo_flag = False
    
    # Processar carregamento de exemplo ANTES de criar widgets
    if st.session_state.carregar_exemplo_flag:
        try:
            dados_exemplo = wb.carregar_dados_json("dados_colaboradores_exemplo.json")
            if dados_exemplo:
                st.session_state.colaboradores = dados_exemplo
                # Preencher campos com dados de exemplo
                for i, colab in enumerate(dados_exemplo, 1):
                    if i <= 5:
                        st.session_state[f"dept_{i}"] = colab.get('departamento', '')
                        st.session_state[f"horas_{i}"] = colab.get('horas_trabalhadas', 8.0)
                        st.session_state[f"pausas_{i}"] = colab.get('pausas', 2)
                        st.session_state[f"estresse_{i}"] = colab.get('nivel_estresse', 3)
                        st.session_state[f"tarefas_{i}"] = colab.get('tarefas_concluidas', 5)
                wb.salvar_dados_json(dados_exemplo, "dados_colaboradores.json")
                st.session_state.carregar_exemplo_flag = False
                st.success("Dados de exemplo carregados com sucesso!")
                st.rerun()
            else:
                st.error("Arquivo de exemplo não encontrado.")
                st.session_state.carregar_exemplo_flag = False
        except Exception as e:
            st.error(f"Erro ao carregar exemplo: {str(e)}")
            st.session_state.carregar_exemplo_flag = False
    
    # Formulário para entrada de dados
    st.header("Entrada de Dados dos Colaboradores")
    
    # Criar formulário para 5 colaboradores
    colaboradores_form = []
    
    # Adicionar cabeçalho com labels das colunas
    st.markdown("#### Campos de Entrada")
    col_label1, col_label2, col_label3, col_label4, col_label5 = st.columns(5)
    with col_label1:
        st.markdown("**Departamento**")
    with col_label2:
        st.markdown("**Horas Trabalhadas**")
    with col_label3:
        st.markdown("**Pausas**")
    with col_label4:
        st.markdown("**Estresse (1-5)**")
    with col_label5:
        st.markdown("**Tarefas**")
    
    st.markdown("---")
    
    # Criar campos para cada colaborador (ID sequencial)
    for i in range(1, 6):
        st.markdown(f"**Colaborador {i}**")
        
        col_dados1, col_dados2, col_dados3, col_dados4, col_dados5 = st.columns(5)
        
        with col_dados1:
            # Usar valor do session_state se existir, senão usar padrão
            valor_dept = st.session_state.get(f"dept_{i}", "")
            departamento = st.text_input(
                f"Departamento {i}", 
                key=f"dept_{i}", 
                value=valor_dept,
                placeholder="Ex: TI, RH",
                label_visibility="collapsed"
            )
        
        with col_dados2:
            valor_horas = st.session_state.get(f"horas_{i}", 8.0)
            horas = st.number_input(
                f"Horas {i}", 
                min_value=0.0, 
                max_value=24.0, 
                value=valor_horas, 
                step=0.5,
                key=f"horas_{i}",
                label_visibility="collapsed"
            )
        
        with col_dados3:
            valor_pausas = st.session_state.get(f"pausas_{i}", 2)
            pausas = st.number_input(
                f"Pausas {i}", 
                min_value=0, 
                value=valor_pausas, 
                step=1,
                key=f"pausas_{i}",
                label_visibility="collapsed"
            )
        
        with col_dados4:
            valor_estresse = st.session_state.get(f"estresse_{i}", 3)
            estresse = st.number_input(
                f"Estresse {i}", 
                min_value=1, 
                max_value=5, 
                value=valor_estresse,
                step=1,
                key=f"estresse_{i}",
                label_visibility="collapsed"
            )
        
        with col_dados5:
            valor_tarefas = st.session_state.get(f"tarefas_{i}", 5)
            tarefas = st.number_input(
                f"Tarefas {i}", 
                min_value=0, 
                value=valor_tarefas, 
                step=1,
                key=f"tarefas_{i}",
                label_visibility="collapsed"
            )
        
        # Usar ID sequencial como nome
        colaboradores_form.append({
            'nome': f'Colaborador {i}',
            'departamento': departamento if departamento else f'Dept {i}',
            'horas_trabalhadas': horas,
            'pausas': pausas,
            'nivel_estresse': estresse,
            'tarefas_concluidas': tarefas
        })
        
        if i < 5:  # Não adicionar linha após o último colaborador
            st.markdown("---")
    
    # Botão para gerar relatório
    st.markdown("---")
    st.markdown("#### Ações")
    col_btn1, col_btn2, col_btn3, col_btn4 = st.columns([1, 1, 1, 1])
    
    with col_btn1:
        gerar_relatorio_btn = st.button("Gerar Relatório", type="primary", use_container_width=True)
    
    with col_btn2:
        limpar_btn = st.button("Limpar Dados", use_container_width=True)
    
    with col_btn3:
        carregar_exemplo_btn = st.button("Carregar Exemplo", use_container_width=True)
    
    if carregar_exemplo_btn:
        st.session_state.carregar_exemplo_flag = True
        st.rerun()
    
    if limpar_btn:
        st.session_state.colaboradores = []
        # Limpar também o arquivo JSON
        try:
            import os
            if os.path.exists("dados_colaboradores.json"):
                os.remove("dados_colaboradores.json")
        except:
            pass
        st.rerun()
    
    # Processar dados quando o botão for clicado
    if gerar_relatorio_btn:
        # Validar dados
        colaboradores_validos = []
        erros = []
        
        for idx, colab in enumerate(colaboradores_form, 1):
            valido, mensagem = wb.validar_dados_colaborador(colab)
            if not valido:
                erros.append(f"Colaborador {idx}: {mensagem}")
            else:
                colaboradores_validos.append(colab)
        
        # Exibir erros se houver
        if erros:
            st.error("Erros de validação encontrados:")
            for erro in erros:
                st.error(f"- {erro}")
        elif len(colaboradores_validos) < 5:
            st.warning(f"Por favor, preencha os dados de todos os 5 colaboradores. ({len(colaboradores_validos)} preenchidos)")
        else:
            # Salvar colaboradores na sessão
            st.session_state.colaboradores = colaboradores_validos
            
            # Salvar dados em JSON
            try:
                wb.salvar_dados_json(colaboradores_validos, "dados_colaboradores.json")
            except (IOError, ValueError) as e:
                st.warning(f"Aviso: Não foi possível salvar dados em JSON: {str(e)}")
            
            # Gerar relatório
            try:
                relatorio = wb.gerar_relatorio(colaboradores_validos)
                
                # Exibir relatório consolidado
                st.markdown("---")
                st.header("Relatório Consolidado")
                st.text(relatorio)
                
                # Exibir métricas em cards
                media_horas, desvio_horas = wb.calcular_estatisticas_horas(colaboradores_validos)
                media_estresse = wb.calcular_media_estresse(colaboradores_validos)
                
                metric_col1, metric_col2, metric_col3 = st.columns(3)
                
                with metric_col1:
                    st.metric("Média de Horas", f"{media_horas:.1f}h")
                
                with metric_col2:
                    st.metric("Desvio Padrão", f"{desvio_horas:.1f}")
                
                with metric_col3:
                    st.metric("Média de Estresse", f"{media_estresse:.1f}")
                
                # Exibir feedbacks individuais
                st.markdown("---")
                st.header("Feedback Individual")
                
                for colab in colaboradores_validos:
                    feedback_msg = wb.feedback(colab)
                    st.info(f"**{feedback_msg}**")
                
                # Botão de download do relatório
                st.markdown("---")
                st.download_button(
                    label="Baixar Relatório",
                    data=relatorio,
                    file_name=f"relatorio_workbalance_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )
                
                st.success("Relatório gerado com sucesso!")
                
            except IOError as e:
                st.error(f"Erro ao salvar arquivo: {str(e)}")
            except Exception as e:
                st.error(f"Erro inesperado: {str(e)}")
    
    # Exibir dados salvos se houver
    if st.session_state.colaboradores:
        st.markdown("---")
        with st.expander("Visualizar Dados Cadastrados"):
            st.dataframe(st.session_state.colaboradores)


if __name__ == "__main__":
    main()

