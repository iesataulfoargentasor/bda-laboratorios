# El entorno aislado de Python evita depender de los repositorios de CentOS 7.
FROM python:3.12-alpine AS python
RUN mkdir /runtime && cp /lib/ld-musl-*.so.1 /runtime/loader && \
    cp -a /lib /usr/local /runtime/ && cp -a /usr/lib/. /runtime/lib/ && \
    printf '%s\n' '#!/bin/sh' 'export PYTHONHOME=/opt/python/local' \
    'exec /opt/python/loader --library-path /opt/python/local/lib:/opt/python/lib /opt/python/local/bin/python3 "$@"' > /runtime/python3
FROM apache/hadoop:3.4.1
USER root
COPY --from=python /runtime /opt/python
RUN chmod +x /opt/python/python3 && ln -s /opt/python/python3 /usr/bin/python3 && \
    python3 -c "import decimal,csv,argparse,pathlib;print(decimal.Decimal('186.50'))"
USER hadoop
