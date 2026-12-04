FROM node:26-alpine

WORKDIR /app

RUN corepack enable && corepack prepare pnpm@10.0.0 --activate

COPY package.json pnpm-workspace.yaml ./
COPY packages/ui/package.json ./packages/ui/package.json
COPY apps/web/package.json ./apps/web/package.json

RUN pnpm install --frozen-lockfile || pnpm install

COPY packages/ui ./packages/ui
COPY apps/web ./apps/web

EXPOSE 5173

CMD ["pnpm", "--filter", "@kelela/web", "dev", "--host", "0.0.0.0"]

