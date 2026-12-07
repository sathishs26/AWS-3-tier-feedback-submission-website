
# Nginx Reverse Proxy Configuration

## Overview

Nginx is configured on the Web Tier EC2 instances to serve the frontend and forward API requests to the internal Application Load Balancer.

## Request Flow

1. Users access the application through the Public Application Load Balancer.
2. Nginx serves the frontend HTML page.
3. Requests to `/api/` are forwarded to the Internal Application Load Balancer.
4. The Internal Load Balancer distributes requests to the Flask Application EC2 instances.
5. Flask processes the request and communicates with Amazon RDS MySQL.

## Nginx Configuration

The Nginx configuration is maintained in `nginx.conf`.

The API reverse proxy uses the following pattern:

```nginx
location /api/ {
    proxy_pass http://INTERNAL_ALB_DNS/;

    proxy_http_version 1.1;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

Replace `INTERNAL_ALB_DNS` with the actual internal load balancer DNS name.

## API Endpoint Mapping

| Frontend Request | Flask Endpoint |
|---|---|
| `/api/submit` | `/submit` |

The trailing slash in the `proxy_pass` URL allows Nginx to replace the matching `/api/` prefix with `/`.

## Validation

The reverse proxy was tested by submitting feedback through the frontend and verifying that the Flask backend processed the request successfully.

Feedback records were subsequently verified in Amazon RDS MySQL.
