Job Intel Scraper

A high-performance web scraping engine built with Python and Selenium designed to extract real-time job market data. This tool automates the collection of job titles, company names, and salary information, exporting the results directly to a structured CSV format.

Tech Stack
Language: Python

Library: Selenium WebDriver

Data Handling: Python csv module

Pattern: Exception-handled iterative extraction

Key Features
Automated Data Extraction: Successfully scrapes 50+ job listings in a single execution cycle.

Headless Execution: Configured to run in "Headless" mode for faster, resource-efficient scraping without a GUI.

Robust Error Handling: Utilizes specific exception handling to manage inconsistent web data (e.g., missing salary fields) without crashing the script.

Clean Data Output: Automatically generates and populates a jobs_output.csv file for immediate analysis.