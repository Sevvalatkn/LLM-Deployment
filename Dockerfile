FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y build-essential cmake libgomp1 && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir streamlit huggingface-hub llama-cpp-python --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cpu

COPY app.py .

EXPOSE 7860

ENV STREAMLIT_SERVER_FILE_WATCHER_TYPE=none

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=7860"]
