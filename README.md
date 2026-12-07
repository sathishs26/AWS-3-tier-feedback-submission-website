# CloudFeedback – AWS Three-Tier Web Application

A cloud-based feedback submission application built using AWS services and a three-tier architecture.

## Project Overview

CloudFeedback is a web application that allows users to submit feedback through a simple web interface. The application uses AWS infrastructure to handle incoming requests, process application logic, and store feedback securely in a MySQL database.

## Architecture

The project follows a three-tier architecture:

1. **Web Tier:** Amazon EC2 instances hosting the frontend, with Nginx as a reverse proxy.
2. **Application Tier:** Private Amazon EC2 instances running a Python Flask backend.
3. **Database Tier:** Amazon RDS MySQL for storing submitted feedback.

The infrastructure is distributed across two Availability Zones.

## AWS Services and Technologies

| Service / Technology | Purpose |
|---|---|
| Amazon VPC | Network isolation |
| Public and Private Subnets | Network segmentation |
| Internet Gateway | Internet connectivity |
| NAT Gateway | Outbound internet access for private resources |
| Amazon EC2 | Web and application servers |
| Application Load Balancer | Traffic distribution |
| Amazon RDS MySQL | Database storage |
| Security Groups | Network access control |
| Nginx | Reverse proxy |
| Python Flask | Backend application |
| PyMySQL | Database connectivity |
| HTML, CSS, JavaScript | Frontend development |

## Application Workflow

1. Users access the application through the Public Application Load Balancer.
2. The request reaches the Web EC2 instances.
3. Nginx serves the frontend and forwards API requests to the Internal Application Load Balancer.
4. The Internal Load Balancer forwards requests to the Flask backend.
5. Flask processes the submitted feedback.
6. PyMySQL connects the backend to Amazon RDS MySQL.
7. Feedback records are stored in the database.

## Project Features

- User-friendly feedback submission form.
- Frontend built with HTML, CSS and JavaScript.
- Flask REST API for processing feedback.
- Nginx reverse proxy configuration.
- Internal and external Application Load Balancers.
- MySQL database integration.
- Security Groups controlling communication between tiers.
- Infrastructure deployed across two Availability Zones.

## Repository Structure

```text
CloudFeedback/
├── App.md
├── DB.md
├── app.py
├── index.html
├── nginx.conf
├── proxy.md
└── README.md
```

## Database Configuration

The application uses Amazon RDS MySQL.

Database connection details are configured using environment variables:

- `DB_HOST`
- `DB_USER`
- `DB_PASSWORD`
- `DB_NAME`

**Note:** Never commit actual database passwords, AWS credentials, or private keys to GitHub.

## Validation and Testing

The application was successfully tested through the Public Application Load Balancer.

Validation included:

- Accessing the frontend through the Public ALB.
- Submitting feedback through the web form.
- Verifying API communication through Nginx and the Internal ALB.
- Confirming Flask backend processing.
- Verifying submitted feedback records in Amazon RDS MySQL using SQL queries.
- Checking Security Group communication rules between tiers.

## Project Status

The application was successfully deployed and validated. AWS EC2 instances may be stopped when the application is not in use to minimize infrastructure costs.

---

**Project:** CloudFeedback – AWS Three-Tier Web Application  
**Cloud Platform:** Amazon Web Services (AWS)  
**Region:** Asia Pacific (Mumbai) – `ap-south-1`
