## Secure Authentication Microservice

This project is a production-ready authentication microservice that demonstrates the practical implementation of Public Key Infrastructure (PKI), RSA cryptography, encrypted seed handling, and Time-based One-Time Password (TOTP) based two-factor authentication. The service is built using FastAPI, containerized using Docker, and automated with cron jobs, following secure API design principles.

# Project Objective

The objective of this project is to design and implement a secure authentication system that ensures confidentiality, integrity, and authenticity of sensitive data using cryptographic techniques. The system securely generates an encrypted seed using an instructor’s public key, decrypts it using a corresponding private key inside a controlled container environment, and uses the decrypted seed to generate TOTP codes for authentication.

# System Architecture Overview

The microservice follows a layered and secure architecture. RSA public-key cryptography is used for encrypted seed exchange, while TOTP provides time-based authentication. Docker ensures isolated execution, and cron jobs handle periodic tasks without manual intervention. All cryptographic keys are stored securely inside the container and are never exposed through the API.

# Technologies Used

Programming Language: Python

Framework: FastAPI

Cryptography: RSA (Public Key Infrastructure)

Authentication: TOTP (Time-based One-Time Password)

Containerization: Docker

Automation: Cron

API Testing: Postman

Version Control: Git and GitHub

Command Line Tools: OpenSSL

# Project Structure
auth-microservice/
│
├── app/
│   ├── main.py
│   ├── crypto_decrypt.py
│   ├── generate_totp.py
│   ├── get_encrypted_seed.py
│   ├── crypto_keys.py
│   ├── seed.txt
│   ├── scripts/
│   └── __pycache__/
│
├── keys/
│   ├── instructor_public.pem
│   ├── student_private.pem
│   └── student_public.pem
│
├── Dockerfile
├── requirements.txt
├── README.md

# Key Management Explanation

The system uses asymmetric cryptography for secure communication.

instructor_public.pem is used only for encrypting the seed

student_private.pem is used only for decrypting the seed

student_public.pem is used for verification and key exchange

## Important: The encrypted seed must always be generated using the instructor’s public key, otherwise decryption will fail.

# How to Run the Project

First, clone the repository and navigate to the project directory.

git clone <your-repository-url>
cd auth-microservice


Build the Docker image.

docker build -t auth-microservice .


Run the container.

docker run -p 8080:8080 auth-microservice


Verify the running container.

docker ps

# API Usage
Decrypt Encrypted Seed

Endpoint:
POST /decrypt-seed

Request Body (JSON):

{
  "encrypted_seed": "<paste encrypted seed here>"
}


Response:

{
  "seed": "decrypted_seed_value"
}


This decrypted seed is then used internally to generate valid TOTP codes.

# Testing with Postman

Open Postman

Create a new POST request

Set URL to http://localhost:8080/decrypt-seed

Set Header:

Content-Type: application/json

Paste the encrypted seed in the request body

Send the request and verify the response

# Security Features Implemented

This project implements multiple security layers including RSA-based encrypted seed exchange, secure key storage inside Docker containers, time-based one-time passwords to prevent replay attacks, strict API input validation, and container isolation to protect cryptographic material.

# Encrypted Commit Signature (Submission Requirement)

The project includes generation of an encrypted commit signature using OpenSSL to ensure commit authenticity. The encrypted signature is submitted without the BEGIN/END header lines, as required by the submission guidelines.

# Deployment and Automation

The microservice is fully Dockerized for portability and consistency across environments. Cron jobs are configured inside the container to automate periodic tasks such as seed validation or token rotation, ensuring hands-free secure operation.

# Learning Outcomes

Through this project, practical understanding of RSA encryption, PKI workflows, TOTP-based authentication, secure API development, Docker containerization, cryptographic key handling, and real-world authentication system design was achieved.

# Author

Adarsh
B.Tech – Data Science
Secure Authentication Microservice Project
