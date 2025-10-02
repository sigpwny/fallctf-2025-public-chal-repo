FROM node:alpine AS build

WORKDIR /app

COPY server.js package.json package-lock.json init.js /app/
COPY public /app/public

RUN npm install

FROM node:alpine AS init

COPY --from=build /app /app
WORKDIR /app

CMD ["node", "init.js"]

FROM node:alpine AS run

COPY --from=build /app /app
WORKDIR /app
CMD ["node", "server.js"]