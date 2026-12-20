FROM python:3.12-slim
RUN python -m pip install --no-cache-dir pymongo==4.11.3 jupyterlab==4.4.10 && useradd -m alumno && mkdir /home/alumno/trabajo && chown alumno /home/alumno/trabajo
USER alumno
WORKDIR /home/alumno/trabajo
CMD ["jupyter","lab","--ip=0.0.0.0","--no-browser"]
