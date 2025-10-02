FROM python:3.12-alpine

RUN apk add --no-cache socat

RUN pip3 install pycryptodome

WORKDIR /app
COPY verify.py flag.txt /app/

CMD socat TCP-LISTEN:1337,reuseaddr,fork EXEC:"python3 verify.py"
