# Excel Data Analytics com IA

Aplicação web para análise de dados Excel utilizando Inteligência Artificial com LLM local (Ollama).

## 📋 Descrição

Este projeto oferece uma interface intuitiva para análise de arquivos Excel, combinando visualizações de dados e insights gerados por IA. A aplicação utiliza o modelo Llama 3.2 rodando localmente através do Ollama para fornecer análises e responder perguntas sobre os dados.

## ✨ Funcionalidades

- **Upload de arquivos Excel**: Suporte para arquivos .xlsx
- **Visualização de dados**: Exibição de dados brutos e filtrados
- **Análise estatística**: Informações básicas e estatísticas descritivas
- **Gráficos interativos**:
  - Gráfico de barras combinado
  - Mapa de correlação (heatmap)
  - Scatter plot
- **Insights por IA**: Análise automática dos dados usando LLM local
- **Consultas personalizadas**: Faça perguntas sobre os dados e obtenha respostas da IA
- **Filtros**: Selecione colunas específicas e intervalos de linhas

## 🛠️ Tecnologias Utilizadas

- **Python 3.12**
- **Streamlit**: Interface web interativa
- **Pandas**: Manipulação de dados
- **Matplotlib & Seaborn**: Visualizações
- **LangChain**: Framework para integração com LLM
- **Ollama**: LLM local (Llama 3.2:1b)
- **Docker & Docker Compose**: Containerização

## 📦 Requisitos

- Docker
- Docker Compose

## 🚀 Instalação e Uso

### Com Docker (Recomendado)

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd Cap06
```

2. Inicie os containers:
```bash
docker-compose up --build
```

3. Aguarde o download do modelo Llama 3.2 (primeira execução pode demorar)

4. Acesse a aplicação em seu navegador:
```
http://localhost:8501
```

### Instalação Manual (Sem Docker)

1. Instale o Ollama:
   - Acesse [ollama.ai](https://ollama.ai) e siga as instruções

2. Baixe o modelo:
```bash
ollama pull llama3.2:1b
```

3. Inicie o serviço Ollama:
```bash
ollama serve
```

4. Instale as dependências Python:
```bash
cd streamlit
pip install -r requirements.txt
```

5. Execute a aplicação:
```bash
streamlit run app.py
```

## 📖 Como Usar

1. **Upload**: Clique em "Selecione Um Arquivo Excel Para Análise e Insights" e faça upload do seu arquivo .xlsx

2. **Exploração**: Visualize os dados brutos na primeira tabela

3. **Filtros**: 
   - Selecione as colunas que deseja analisar
   - Defina o intervalo de linhas (linha inicial e final)

4. **Análise**: 
   - Veja as estatísticas básicas
   - Insights automáticos gerados pela IA
   - Gráficos interativos

5. **Consultas**: Digite perguntas sobre os dados no campo "Insira Sua Dúvida Sobre os Dados"

## 📁 Estrutura do Projeto

```
.
├── docker-compose.yml          # Orquestração dos containers
├── ollama/
│   └── Dockerfile              # Container do Ollama
├── streamlit/
│   ├── app.py                  # Aplicação principal
│   ├── Dockerfile              # Container do Streamlit
│   └── requirements.txt        # Dependências Python
├── .gitignore
└── README.md
```

## 🐳 Serviços Docker

- **ollama**: Serviço LLM na porta 11434
- **app**: Aplicação Streamlit na porta 8501

## ⚠️ Observações Importantes

- O primeiro build pode demorar devido ao download do modelo LLM (~1.3GB)
- A IA pode cometer erros - sempre verifique os resultados
- O modelo Llama 3.2:1b é otimizado para uso local com recursos limitados
- Arquivos Excel muito grandes podem impactar o desempenho

## 🤝 Suporte

Para dúvidas e suporte, entre em contato através dos canais de suporte do projeto.

## 📄 Licença

Este projeto é fornecido como está, para fins educacionais e de demonstração.
