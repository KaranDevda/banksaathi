FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 HF_HOME=/models UV_SYSTEM_PYTHON=1
RUN pip install --no-cache-dir uv && useradd -m app
WORKDIR /srv
COPY pyproject.toml ./
COPY app ./app
RUN uv pip install --system --index-url https://download.pytorch.org/whl/cpu --extra-index-url https://pypi.org/simple torch \
 && uv pip install --system -e ".[ml]"
# bake models in at build time so the container starts fast
RUN python -c "from sentence_transformers import SentenceTransformer, CrossEncoder; SentenceTransformer('BAAI/bge-m3'); CrossEncoder('BAAI/bge-reranker-v2-m3')" \
 && chmod -R a+rX /models
COPY migrations ./migrations
COPY scripts ./scripts
USER app
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
