FROM python:3.12-alpine

ARG CHAL_NUMBER
ENV CHAL_NUMBER ${CHAL_NUMBER}

RUN apk add --no-cache socat

WORKDIR /app
COPY chal${CHAL_NUMBER}.py chal.py vm.py /app/
COPY flag${CHAL_NUMBER}.txt /app/flag.txt

CMD socat TCP-LISTEN:1337,reuseaddr,fork EXEC:"python3 chal$CHAL_NUMBER.py"
