# WorkBalance AI

Igor Paixão Sarak, Lucca Phelipe Masini, Luis Fernando de Oliveira Salgado RM 563726, 564121, 561401


Sistema de análise de bem-estar e produtividade no trabalho desenvolvido em Python com interface Streamlit.

## Descrição

O WorkBalance AI é uma solução inteligente para otimizar o bem-estar e a produtividade no ambiente de trabalho. O sistema analisa rotinas de trabalho de colaboradores, realiza cálculos automatizados, gera relatórios estatísticos e fornece feedback personalizado para identificar sinais de sobrecarga cognitiva.

## Funcionalidades

- **Entrada de Dados**: Formulário para cadastro de 5 colaboradores com informações sobre horas trabalhadas, pausas, nível de estresse e produtividade
- **Análises Estatísticas**: Cálculo de médias e desvio padrão usando NumPy
- **Relatórios Consolidados**: Geração automática de relatórios em formato texto
- **Feedback Personalizado**: Mensagens individuais baseadas no perfil de cada colaborador
- **Persistência de Dados**: Armazenamento em JSON para recuperação posterior
- **Validação de Dados**: Tratamento de erros e validação de entradas

## Requisitos

- Python 3.7 ou superior
- Streamlit >= 1.28.0
- NumPy >= 1.24.0

## Instalação

1. Clone o repositório ou baixe os arquivos do projeto

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Como Usar

### Modo 1: Execução Direta (Recomendado - Atende aos requisitos da prova)

Execute o arquivo principal diretamente:
```bash
python workbalance_ai.py
```

O sistema solicitará interativamente os dados de 5 colaboradores:
- Nome
- Departamento
- Horas trabalhadas no dia (0-24)
- Pausas realizadas (quantidade)
- Nível de estresse percebido (1 a 5)
- Tarefas concluídas

Após preencher todos os dados, o sistema:
- Valida automaticamente as entradas
- Gera e exibe o relatório consolidado
- Exibe feedback individual para cada colaborador
- Salva o relatório em `relatorio_workbalance.txt`

### Modo 2: Interface Web Streamlit (Opcional)

Para usar a interface web, você pode executar de duas formas:

**Opção A - Via módulo Python (Recomendado):**
```bash
python -m streamlit run app.py
```

**Opção B - Via executável direto (se o Streamlit estiver no PATH):**
```bash
streamlit run app.py
```

**Opção C - Via caminho completo (se as opções acima não funcionarem):**
```powershell
& "$env:APPDATA\Python\Python314\Scripts\streamlit.exe" run app.py
```

Após executar qualquer uma das opções acima:

1. Preencha os dados dos 5 colaboradores no formulário
2. Clique em "Gerar Relatório" para processar os dados
3. Visualize os resultados com métricas visuais
4. Baixe o relatório em formato texto, se desejar

## Estrutura do Projeto

```
.
├── app.py                          # Interface Streamlit
├── workbalance_ai.py               # Módulo core com funções de negócio
├── requirements.txt                 # Dependências do projeto
├── dados_colaboradores_exemplo.json # Arquivo JSON de exemplo
├── relatorio_workbalance.txt       # Relatório gerado (criado automaticamente)
└── test_system.py                  # Script de testes (opcional)
```

## Funções Principais

### Funções de Cálculo
- `calcular_media_horas()`: Retorna a média de horas trabalhadas
- `maior_estresse()`: Identifica o colaborador com maior nível de estresse
- `colaboradores_produtivos()`: Lista colaboradores com 5+ tarefas concluídas
- `alerta_equilibrio()`: Identifica colaboradores com estresse >= 4 e pausas <= 1

### Funções de Análise NumPy
- `calcular_estatisticas_horas()`: Calcula média e desvio padrão das horas
- `calcular_media_estresse()`: Calcula média do nível de estresse

### Funções de Relatório
- `gerar_relatorio()`: Gera e salva relatório consolidado em arquivo
- `feedback()`: Gera mensagens personalizadas para cada colaborador

### Funções de Persistência
- `salvar_dados_json()`: Salva dados em arquivo JSON
- `carregar_dados_json()`: Carrega dados de arquivo JSON

## Formato do Relatório

O relatório gerado segue o formato:

```
RELATÓRIO WORKBALANCE AI
-------------------------
Data e Hora: DD/MM/AAAA HH:MM:SS

Média de horas trabalhadas: X.Xh
Desvio padrão de horas: X.X
Média de estresse: X.X
Colaborador mais estressado: [Nome]
Colaboradores com 5+ tarefas: ['Nome1', 'Nome2']
Alerta de equilíbrio: ['Nome1', 'Nome2']
```

## Validações Implementadas

- Nível de estresse deve estar entre 1 e 5
- Horas trabalhadas devem estar entre 0 e 24
- Valores numéricos devem ser válidos
- Tratamento de erros para operações de arquivo

## Testes

Execute o script de testes para validar as funcionalidades:

```bash
python test_system.py
```

## Tecnologias Utilizadas

- **Python**: Linguagem de programação
- **Streamlit**: Framework para interface web
- **NumPy**: Biblioteca para cálculos numéricos
- **JSON**: Formato de persistência de dados

## Autor

Desenvolvido como parte do projeto acadêmico - FIAP

## Licença

Este projeto é desenvolvido para fins educacionais.

