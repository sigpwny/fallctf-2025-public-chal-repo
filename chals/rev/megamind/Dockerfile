FROM python:3.12.6

RUN apt-get update && apt-get install -y socat
RUN rm -rf /var/lib/apt/lists/*

RUN mkdir /chal
WORKDIR /chal
COPY flag.txt .
COPY chal.py .

EXPOSE 1337
CMD socat TCP-LISTEN:1337,reuseaddr,fork EXEC:"python3 chal.py"