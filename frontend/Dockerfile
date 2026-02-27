FROM node:22 AS builder
RUN corepack enable && corepack prepare pnpm@latest --activate
WORKDIR /app

# Copy workspace root files
COPY pnpm-workspace.yaml pnpm-lock.yaml /app/
COPY packages/ui/package.json /app/packages/ui/
COPY frontend/package.json /app/frontend/

# Install dependencies
RUN pnpm install --frozen-lockfile

# Copy source files
COPY packages/ui /app/packages/ui
COPY frontend /app/frontend

# Build from frontend directory
# Type checking (tsc -b) is handled by CI pipeline; vite build generates routeTree.gen.ts
# via @tanstack/router-plugin before bundling
WORKDIR /app/frontend
RUN pnpm exec vite build

FROM nginx:alpine AS runner
COPY --from=builder /app/frontend/dist /usr/share/nginx/html
COPY frontend/nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
