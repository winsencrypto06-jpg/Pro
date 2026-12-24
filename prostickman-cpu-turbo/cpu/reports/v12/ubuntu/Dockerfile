FROM ubuntu:24.04@sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update -o Acquire::Retries=1 && apt-get install -y --no-install-recommends python3 python-is-python3 python3-venv ca-certificates ffmpeg libnss3 libatk-bridge2.0-0t64 libgbm1 libxkbcommon0 libasound2t64 libcups2t64 libdrm2 libatspi2.0-0t64 libpango-1.0-0 libcairo2 libxdamage1 libxcomposite1 libxfixes3 libxrandr2 fonts-liberation fontconfig libvulkan1
COPY requirements.txt /deps/requirements.txt
COPY wheels /deps/wheels
RUN python -m venv /py && /py/bin/python -m pip install --no-index --find-links=/deps/wheels --disable-pip-version-check -r /deps/requirements.txt
ENV PATH="/py/bin:/node/bin:${PATH}"
WORKDIR /lab
