FROM node:24-alpine as build

WORKDIR /app

COPY client /app/client
COPY server /app/server

RUN cd /app/client && npm install
RUN cd /app/server && npm install

FROM node:24-alpine AS run

WORKDIR /app
COPY --from=build /app /app

CMD node /app/server/server.js & cd /app/client && npm run dev