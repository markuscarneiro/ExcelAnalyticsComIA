# Imports
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from langchain_ollama import ChatOllama
from langchain.schema import HumanMessage
import warnings
warnings.filterwarnings('ignore')

# Configurando o título da página e outras configurações (favicon)
st.set_page_config(page_title = "Excel Data Analytics", page_icon = ":100:", layout = "centered")

# Decorador que armazena em cache o recurso carregado para evitar recarregamentos desnecessários
@st.cache_resource
def carrega_llm():
    
    try:

        # Tenta carregar o modelo LLM usando ChatOllama
        return ChatOllama(model = "llama3.2:1b") 
    
    except Exception as e:
        
        # Se houver um erro, exibe uma mensagem no Streamlit
        st.error(f"Erro ao carregar o modelo: {str(e)}")
        
        # Retorna None para indicar falha no carregamento
        return None

# Função que carrega e retorna um DataFrame a partir de um arquivo Excel
def carrega_excel(file):
    
    # Lê o arquivo Excel e armazena os dados em um DataFrame do Pandas
    df = pd.read_excel(file)
    
    # Retorna o DataFrame contendo os dados do arquivo
    return df

# Função que gera um sumário a partir de um prompt usando um modelo de linguagem
def gera_sumario(prompt, llm):
    
    try:
        
        # Cria uma lista de mensagens contendo o prompt do usuário
        messages = [HumanMessage(content = prompt)]
        
        # Envia a mensagem para o modelo de linguagem e obtém a resposta
        response = llm(messages)
        
        # Retorna o conteúdo da resposta, removendo espaços extras no início e no final
        return response.content.strip()
    
    except Exception as e:
        
        # Em caso de erro, retorna uma mensagem informando o problema
        return f"Erro ao gerar o sumário: {str(e)}"

# Função para visualizar dados usando gráficos interativos no Streamlit
def visualiza_dados(df, numeric_cols, selected_columns):
    
    # Exibe um subtítulo para a seção de visualização de dados
    st.subheader("Visualização de Dados")
    
    # Verifica se há colunas numéricas disponíveis
    if numeric_cols:
        
        # Exibe um título para o gráfico de barras combinado
        st.write("### Bar Chart Combinado")
        
        # Cria um seletor múltiplo para o usuário escolher colunas numéricas para o gráfico de barras
        selected_numeric = st.multiselect("Selecione colunas numéricas para o gráfico de barras combinado",
                                          numeric_cols,
                                          default = numeric_cols[:2])
        
        # Verifica se o usuário selecionou ao menos uma coluna numérica
        if selected_numeric:
            
            # Transforma o DataFrame para o formato adequado para o gráfico de barras
            melted_df = df[selected_numeric].melt(var_name = "Column", value_name = "Value")
            
            # Cria uma figura e um eixo para o gráfico
            fig, ax = plt.subplots(figsize = (10, 6))
            
            # Gera um gráfico de barras usando Seaborn
            sns.barplot(data = melted_df, x = "Column", y = "Value", ax = ax, errorbar = None)
            
            # Define o título do gráfico
            ax.set_title("Bar Chart Combinado")
            
            # Define o rótulo do eixo X
            ax.set_xlabel("Colunas")
            
            # Define o rótulo do eixo Y
            ax.set_ylabel("Valores")
            
            # Exibe o gráfico no Streamlit
            st.pyplot(fig)
        
        else:

            # Exibe um aviso caso nenhuma coluna numérica tenha sido selecionada
            st.warning("Selecione pelo menos uma coluna numérica para o gráfico de barras combinado.")
    
    # Verifica se há pelo menos duas colunas numéricas para calcular a correlação
    if len(numeric_cols) > 1:
        
        # Exibe um título para o mapa de correlação
        st.write("### Mapa de Correlação")
        
        # Cria um seletor múltiplo para o usuário escolher colunas numéricas para a matriz de correlação
        selected_numeric = st.multiselect("Selecione colunas numéricas para mapa de calor de correlação",
                                          numeric_cols,
                                          default = numeric_cols[:2])

        # Verifica se ao menos duas colunas foram selecionadas
        if len(selected_numeric) > 1:
            
            # Calcula a matriz de correlação entre as colunas selecionadas
            corr = df[selected_numeric].corr()
            
            # Cria uma figura e um eixo para o mapa de calor
            fig, ax = plt.subplots(figsize = (10, 6))
            
            # Gera um mapa de calor com a matriz de correlação usando Seaborn
            sns.heatmap(corr, annot = True, fmt = ".2f", cmap = 'coolwarm', ax = ax)
            
            # Exibe o gráfico no Streamlit
            st.pyplot(fig)
        
        else:

            # Exibe um aviso caso menos de duas colunas tenham sido selecionadas
            st.warning("Selecione pelo menos duas colunas numéricas para o mapa de calor de correlação.")

    # Verifica se há pelo menos duas colunas numéricas para criar um scatter plot
    if len(numeric_cols) > 1:
        
        # Exibe um título para o scatter plot
        st.write("### Scatter Plot")
        
        # Cria um seletor para o usuário escolher a coluna do eixo X
        x_col = st.selectbox("Selecione a Coluna do Eixo X", numeric_cols)
        
        # Garante que há pelo menos duas colunas numéricas antes de definir o índice
        default_y_index = 1 if len(numeric_cols) > 1 else 0

        # Cria um seletor para o usuário escolher a coluna do eixo Y (segundo elemento como padrão)
        y_col = st.selectbox("Selecione a Coluna do Eixo Y", numeric_cols, index = default_y_index)
        
        # Cria uma figura e um eixo para o scatter plot
        fig, ax = plt.subplots()
        
        # Gera um scatter plot usando Seaborn
        sns.scatterplot(data = df, x = x_col, y = y_col, ax = ax)
        
        # Exibe o gráfico no Streamlit
        st.pyplot(fig)

# Função principal que gerencia a interface e a lógica do aplicativo Streamlit
def main():
    
    # Criando um retângulo ao redor do título
    st.markdown(
        """
        <div style="
            background-color:#4CAF50;
            padding: 15px;
            border-radius: 10px;
            text-align: center;
            color: white;
            font-size: 28px;
            font-weight: bold;">
            Excel Data Analytics
        </div>
        """,
        unsafe_allow_html=True)

    st.markdown("---")

    # Criando um título centralizado dentro de um retângulo estilizado
    st.markdown(
        """
        <div style="
            display: flex;
            justify-content: center;
            align-items: center;
            background-color: #4CAF50;
            padding: 15px;
            border-radius: 10px;
            color: white;
            font-size: 32px;
            font-weight: bold;
            text-align: center;">
            Lab 4 - AI Excel Data Analytics
        </div>
        """,
        unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Carrega o modelo de linguagem (LLM)
    llm = carrega_llm()
    
    # Se o modelo não for carregado corretamente, interrompe a execução do Streamlit
    if not llm:
        st.stop()

    # Configura a barra lateral com instruções para o usuário
    st.sidebar.title("Instruções")
    st.sidebar.write("1. Faça upload de um arquivo Excel (.xlsx).")
    st.sidebar.write("2. Explore a visualização dos dados brutos.")
    st.sidebar.write("3. Selecione colunas e filtre linhas para análise.")
    st.sidebar.write("4. Insights automáticos serão gerados por IA.")
    st.sidebar.write("5. Faça perguntas sobre os dados e a IA fará a análise.")
    st.sidebar.write("6. SEMPRE verifique os resultados. IA Generativa comete erros.")
    st.sidebar.markdown("---")

    # Adiciona um botão de suporte
    if st.sidebar.button("Suporte"):
        st.sidebar.write("No caso de dúvidas entre em contato com o suporte.")

    # Componente para upload de arquivos, permitindo apenas arquivos Excel (.xlsx)
    uploaded_file = st.file_uploader("Selecione Um Arquivo Excel Para Análise e Insights", type = ["xlsx"])
    
    # Verifica se um arquivo foi enviado pelo usuário
    if uploaded_file:
        
        # Lê o arquivo Excel e armazena os dados em um DataFrame
        df = carrega_excel(uploaded_file)
        
        # Exibe os dados brutos carregados
        st.subheader("Visualização de Dados Brutos")
        st.dataframe(df)

        # Permite ao usuário selecionar quais colunas deseja analisar
        st.subheader("Selecionar Dados Para Análise")
        
        # Obtém todas as colunas do DataFrame
        all_columns = df.columns.tolist()
        
        # Cria uma lista de seleção para o usuário escolher colunas específicas
        selected_columns = st.multiselect("Selecione Colunas Para Analisar",
                                          all_columns,
                                          default = all_columns)
        
        # Opção para o usuário definir um intervalo de linhas para análise
        st.write("### Filtrar linhas")
        
        # Campo para definir a linha inicial da filtragem
        linha_inicial = st.number_input("Linha Inicial", min_value = 0, max_value = len(df) - 1, value = 0)
        
        # Campo para definir a linha final da filtragem
        linha_final = st.number_input("Linha Final", min_value = linha_inicial + 1, max_value = len(df), value = len(df))
        
        # Aplica o filtro de colunas e linhas no DataFrame
        filtered_df = df[selected_columns].iloc[linha_inicial:linha_final]
        
        # Identifica as colunas numéricas no DataFrame filtrado
        numeric_cols = filtered_df.select_dtypes(include = ['number']).columns.tolist()

        # Exibe os dados filtrados na interface
        st.subheader("Visualização de Dados Filtrados")
        st.dataframe(filtered_df)

        # Exibe informações básicas sobre os dados filtrados
        st.subheader("Informações Básicas Sobre o Arquivo")
        st.write(f"Shape: {filtered_df.shape} (Linhas x Colunas)")
        st.write(f"Colunas: {', '.join(filtered_df.columns)}")
        st.write(f"Colunas Numéricas: {', '.join(numeric_cols)}")
        
        # Geração de insights automáticos com IA
        st.subheader("Análise Feita Por IA")

        # Criação de um prompt detalhado para análise dos dados pelo modelo de IA
        prompt = f"""
        Analise estes metadados do arquivo Excel e forneça insights de negócios:
        - Shape: {filtered_df.shape}
        - Colunas: {filtered_df.columns.tolist()}
        - Colunas Numéricas: {numeric_cols}
        - Estatística Descritiva: {filtered_df.describe().to_dict()}
        - Valores Ausentes: {filtered_df.isnull().sum().to_dict()}
        
        Forneça tópicos concisos destacando as principais descobertas e recomendações.
        """
        
        # Exibe um indicador de carregamento enquanto a IA gera os insights
        with st.spinner("Gerando Insights com LLM local..."):
            analysis = gera_sumario(prompt, llm)

        # Exibe os insights gerados
        st.write(analysis)
        
        # Chama a função para visualização dos dados com gráficos
        visualiza_dados(filtered_df, numeric_cols, selected_columns)
        
        # Seção para que o usuário possa fazer perguntas sobre os dados
        st.subheader("Consultar os Dados")

        # Campo de entrada para que o usuário insira sua pergunta
        user_query = st.text_input("Insira Sua Dúvida Sobre os Dados:")
        
        # Se o usuário inserir uma consulta, a IA processa a pergunta
        if user_query:

            # Criação de um prompt detalhado para responder à consulta do usuário
            query_prompt = f"""
            O usuário forneceu a seguinte consulta sobre os dados:
            {user_query}
            
            Aqui está o resumo dos dados:
            - Shape: {filtered_df.shape}
            - Colunas: {filtered_df.columns.tolist()}
            - Colunas Numéricas: {numeric_cols}
            - Estatísticas Descritivas: {filtered_df.describe().to_dict()}
            - Valores Ausentes: {filtered_df.isnull().sum().to_dict()}
            
            Forneça uma resposta detalhada à consulta do usuário. Não invente respostas.
            """
            
            # Exibe um indicador de carregamento enquanto a IA processa a consulta
            with st.spinner("A IA Está Trabalhando. Aguarde..."):
                query_response = gera_sumario(query_prompt, llm)
            
            # Exibe a resposta da IA para a consulta do usuário
            st.write(query_response)

# Verifica se o script está sendo executado diretamente e chama a função principal
if __name__ == "__main__":
    main()



