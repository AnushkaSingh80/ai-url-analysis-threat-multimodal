# Multimodal Threat Detection for Home Networks

## Objective
This project aims to build an AI-integrated threat detection system for home and office networks using LLMs and VLMs.

The system monitors accessed websites, captures webpage screenshots, and classifies suspicious or risky websites such as:
- gambling websites
- crypto scam websites
- fake reward websites
- phishing-style pages
- suspicious gaming websites
- scam marketplace pages

## Current Progress
Completed:
- Website crawler using Playwright
- Automated screenshot collection
- Suspicious website dataset generation
- Error handling for blocked/time-out websites
- Categorized screenshot collection

## Dataset Categories
- Legit websites
- Gambling
- Crypto
- Rewards / Giveaway
- Gaming-related suspicious websites
- Marketplace / classified websites
- Verification / CAPTCHA pages

## Tech Stack
- Python
- Playwright
- VS Code

## Future Work
- VLM training
- Website threat classification
- MongoDB integration
- Home network firewall integration
- Real-time threat monitoring

## Project Structure
web_crawler/
├── crawler.py
├── websites.txt
├── new_websites.txt
├── screenshots/
└── README.md