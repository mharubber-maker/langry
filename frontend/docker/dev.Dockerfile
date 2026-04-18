# Development image: source is bind-mounted from the host; changes reflect after save.
# Use with backend/deploy/docker-compose.dev.yml
FROM node:20-alpine
WORKDIR /app
RUN apk add --no-cache libc6-compat
COPY frontend/docker/dev-entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
ENV NODE_ENV=development
ENV NEXT_TELEMETRY_DISABLED=1
EXPOSE 3000
ENTRYPOINT ["/entrypoint.sh"]
