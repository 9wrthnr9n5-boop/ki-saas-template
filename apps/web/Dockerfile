FROM node:22-alpine AS base

WORKDIR /app

COPY package*.json ./

FROM base AS deps
RUN npm install

FROM deps AS dev
COPY . .

EXPOSE 3000

CMD ["npm", "run", "dev"]

FROM deps AS build
COPY . .
RUN npm run build

FROM node:22-alpine AS prod

ENV NODE_ENV=production
ENV HOSTNAME=0.0.0.0
ENV PORT=3000

WORKDIR /app

COPY --from=build /app/.next/standalone ./
COPY --from=build /app/.next/static ./.next/static

EXPOSE 3000

CMD ["node", "server.js"]
