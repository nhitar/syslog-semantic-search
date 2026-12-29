FROM python:3.14-slim-trixie

RUN groupadd -g 1001 group && \
    useradd -rm -d /home/user -s /bin/bash -g group -u 1010 user

USER user
WORKDIR /home/user

COPY --chown=user:group pyproject.toml /home/user/pyproject.toml
RUN python3 -m pip install --no-cache-dir .

COPY --chown=user:group . /home/user/.

ENTRYPOINT ["python3", "drain_miner.py", "logs/syslog"]
