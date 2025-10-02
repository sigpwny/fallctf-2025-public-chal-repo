FROM python:3.12-alpine

WORKDIR /app
COPY chal.py flag.txt /app/

RUN apk add --no-cache socat

CMD socat TCP-LISTEN:1337,reuseaddr,fork EXEC:"python3 chal.py"