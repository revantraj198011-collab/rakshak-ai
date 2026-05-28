FROM mcr.microsoft.com/playwright:v1.49.1-jammy

WORKDIR /app

COPY services/sandbox/package.json /app/package.json
RUN npm install --omit=dev

COPY services/sandbox/src /app/src

ENV NODE_ENV=production
EXPOSE 8080

CMD ["node", "src/server.js"]
