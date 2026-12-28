# What run.py uses: the scoring scripts' dependencies, so nothing has to be installed on your computer.
FROM python:3.12-slim-trixie
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends docker-cli docker-buildx git poppler-utils
COPY requirements.txt /requirements.txt
RUN pip install -q --no-cache-dir -r /requirements.txt
ENV PYTHONDONTWRITEBYTECODE=1
