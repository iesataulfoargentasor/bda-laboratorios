FROM apache/hadoop:3.4.1
USER root
RUN if command -v python3; then true; \
    elif command -v microdnf; then microdnf install -y python3 && microdnf clean all; \
    elif command -v dnf; then dnf install -y python3 && dnf clean all; \
    elif command -v yum; then yum install -y python3 && yum clean all; \
    else apt-get update && apt-get install -y python3 && rm -rf /var/lib/apt/lists/*; fi && \
    python3 --version
USER hadoop
