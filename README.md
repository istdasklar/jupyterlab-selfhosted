# JupyterLab Self-Hosted

This repository provides a docker-compose stack for hosting a real-time collaborative JupyterLab instance behind GitHub-backed OAuth2 authentication.

## Prerequisites

-   [Docker Engine](https://docs.docker.com/engine/) and [Docker Compose](https://docs.docker.com/compose/)
-   A GitHub OAuth application configured for the domain that will front the proxy
-   A reverse proxy (like [Nginx](https://www.nginx.com/)) that handles TLS termination and forwarding

## Setup

Copy `.env.template` to `.env` and fill in the required environment variables:

-   `OAUTH2_PROXY_GITHUB_ORG`: GitHub organization whose members are allowed to log in.
-   `OAUTH2_PROXY_CLIENT_ID`: Client ID from your GitHub OAuth application.
-   `OAUTH2_PROXY_CLIENT_SECRET`: Client secret from your GitHub OAuth application.
-   `OAUTH2_PROXY_COOKIE_SECRET`: 32-byte base64-encoded secret used to encrypt session cookies. You can generate one with `openssl rand -base64 32`.
-   `OAUTH2_PROXY_REDIRECT_URL`: The full URL where the OAuth2 proxy will be accessible (e.g., `https://yourdomain.com/oauth2/callback`).

## Running the Stack

1. Ensure a local `notebooks/` directory exists; it will be bind-mounted into the Jupyter container so notebooks persist on the host.

2. Build and start the services:

    ```bash
    docker compose up --build -d
    ```

3. Point your reverse proxy at `http://127.0.0.1:4180`
