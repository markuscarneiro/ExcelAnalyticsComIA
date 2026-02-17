# Usa a imagem oficial do Ollama
FROM ollama/ollama

# Inicializa o Ollama e faz download do LLM
ENTRYPOINT ["/bin/bash", "-c", "ollama serve & sleep 5 && ollama pull llama3.2:1b && tail -f /dev/null"]
