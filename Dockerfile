FROM ubuntu:latest

# install packages onto container
RUN apt-get update && apt-get install -y \
    gcc \
    build-essential \
    gfortran \
    git \
    python3 \
    python3-pip \
    python3-venv \
    ffmpeg \
    tree

WORKDIR /app

ENV PLUTO_DIR=/app/pluto_package

# copy necessary packages
COPY pluto_package/ pluto_package/

COPY analysis/ analysis/

COPY init.c init.c

COPY pluto.ini pluto.ini

COPY definitions.h definitions.h

# setup python
# RUN python3 -m venv venv
# ENV PATH="venv/bin:$PATH"

# RUN pip3 install -r analysis/requirements.txt

# make output directory for simulation output
RUN mkdir output

# entry point for container, container should be run with -it flag
CMD ["bash"]