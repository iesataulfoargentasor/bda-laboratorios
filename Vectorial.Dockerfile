FROM python:3.12-slim
RUN python -m pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch==2.9.1 \
 && python -m pip install --no-cache-dir pymongo==4.11.3 jupyterlab==4.4.10 qdrant-client==1.16.2 \
      sentence-transformers==5.2.0 transformers==4.57.3 sentencepiece==0.2.1 \
 && useradd -m alumno \
 && mkdir -p /home/alumno/trabajo /home/alumno/.cache/huggingface \
 && chown -R alumno:alumno /home/alumno
USER alumno
WORKDIR /home/alumno/trabajo
CMD ["jupyter","lab","--ip=0.0.0.0","--no-browser"]
