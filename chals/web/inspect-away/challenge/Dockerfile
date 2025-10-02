FROM node:24-alpine AS build

WORKDIR /app

COPY public /app/public
COPY package-lock.json /app/package-lock.json
COPY package.json /app/package.json
COPY server.js /app/server.js
COPY util.js /app/util.js

RUN npm install --production

FROM node:24-alpine AS run

WORKDIR /app
COPY --from=build /app /app

ENV NODE_ENV=production
ENV PORT=1337

CMD ["node", "server.js"]