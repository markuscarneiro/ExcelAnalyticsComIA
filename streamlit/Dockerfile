# Usa uma imagem base do Python 3.12
FROM python:3.12

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Copia os arquivos do projeto para dentro do container
COPY . /app

# Instala as dependências do Python
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Expõe a porta do Streamlit
EXPOSE 8501

# Aguarda o Ollama estar pronto antes de iniciar o Streamlit
CMD ["sh", "-c", "until curl -s http://ollama:11434/health; do sleep 5; done && streamlit run app.py --server.port=8501 --server.address=0.0.0.0"]



