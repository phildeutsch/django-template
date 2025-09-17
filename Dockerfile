# Use the official Python image
FROM python:3.10.1-slim-bullseye

# Install python and dependencies
RUN apt-get update && apt-get install -y \
    jq \
    unzip
RUN python3 -m pip install --upgrade pip

# Set the working directory to /app
WORKDIR /src

# Install python environment
COPY requirements.txt /src
RUN pip3 install -r requirements.txt

# Copy remaining code
COPY . /src

ENTRYPOINT ["bash", "entrypoint.sh"]
