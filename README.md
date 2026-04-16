# Noetics Take-Home Challenge: Managed Print Meter Integration

## 1. Project Overview

Your task is to build a custom Odoo 17 module that integrates with an external
meter-reading API used in Managed Print Services (MPS).

In this industry, printers report usage (black and color page counts), and customers are
billed based on consumption. The goal of this project is to simulate ingesting meter
readings from a third-party provider and preparing that data for billing.

You will design and implement:

- Data models for printers and meter readings
- A process to fetch and store external meter data
- Business logic to compute usage
- Basic UI to manage and view data

---

## 2. User Story

> As an operations manager,  
> I want the system to automatically pull meter readings from our print provider,  
> So that I can accurately track customer usage and prepare billing without manual data
> entry.

---

## 3. Functional Requirements

### 3.1 Module Setup

Create a new module in the `addons/` directory called `noetics_mps`. Add a valid
`__manifest__.py`, `__init__.py` and other necessary directories and files.

---

### 3.2 Printer Management

Create a model for printers with the following fields:

- Name
- Serial Number (required, unique)
- Customer (link to contact)
- Black Rate (cost per black page)
- Color Rate (cost per color page)

---

### 3.3 Meter Readings

Create a model for meter readings:

- Printer (relation to printer)
- Reading Date
- Black Count
- Color Count
- Source (API / Manual)

Requirements:

- Prevent duplicate readings for the same printer and timestamp
- Allow manual creation/editing of readings

---

### 3.4 API Integration

A mock API is included and automatically started via Docker Compose.

The endpoint is available locally at:

http://localhost:8800/meters.json

Inside Docker, you may also access it via:

http://mock_api/meters.json

You should treat this as an external API and fetch data using HTTP requests. You will
consume a mock API provided as a static JSON file found in `mock_api/meters.json`.

Example data:

```json
[
  {
    "serial": "ABC123",
    "timestamp": "2026-03-01T00:00:00Z",
    "black": 12000,
    "color": 3000
  }
]
```

Requirements:

- Implement a method to fetch and import readings
- Match printers using `serial_number`
- Create meter readings in Odoo

Edge cases:

- If a printer does not exist → log a warning and skip
- If a reading already exists → skip or safely handle (no duplicates)

---

### 3.5 Usage Calculation

For each printer, compute:

- Monthly black usage
- Monthly color usage

Logic:

- Use the difference between the latest and previous readings within the same month

---

### 3.6 Billing Preparation (Lightweight)

Implement a method that prepares billing data:

- Calculate cost using usage × rates
- Return structured data representing mockup invoice lines

You do **NOT** need to fully integrate with Odoo Accounting.

---

### 3.7 UI

Provide:

- List and form views for printers and meter readings
- A button on the printer form:
  - “Fetch Latest Meter Readings”
- Display usage information clearly

---

### 3.8 Scheduled Job

- Create a scheduled action that fetches meter readings automatically (e.g., daily)

---

## 4. Engineering and System Requirements

### 4.1 Reliability

- The import process must be idempotent (safe to run multiple times)
- Duplicate data must not be created

---

### 4.2 Error Handling & User Feedback

- Handle API failures gracefully
- Log meaningful error messages
- Do not crash on bad or unexpected data

---

### 4.3 Logging

- Use Odoo logging (\_logger) appropriately
- Log:
  - API fetch attempts
  - Skipped records (duplicates, missing printers)
  - Errors

---

### 4.4 Code Quality

- Follow Odoo best practices (ORM usage, modular design)
- Avoid unnecessary complexity but structure code cleanly
- Separate concerns where appropriate

---

### 4.5 Testing

- Provide at least basic automated tests
- Focus on:
  - Import logic
  - Duplicate handling
  - Usage calculation

---

### 4.6 Documentation

Include a README with:

- Setup instructions
- Assumptions made
- Any limitations

---

## 5. Constraints

- Use standard Odoo framework (no external ORM)
- Use Python `requests` (or equivalent) for API calls
- The API is static (no authentication required)
- Keep the solution reasonably scoped (~3–5 hours of work)

---

## 6. Setup & Configuration

For running and testing the project manually follow the instructions in README.md file in addons folder

├── addons/
│   └── noetics_mps/   
│   └── README.md   # (Instructions to run the project)

1. Ensure you have the provided Docker Compose environment running.

```bash
docker compose up
```

2. Navigate to http://localhost:8869 , enter default login credentials (user: admin,
   password:admin)
3. Install the module in your Odoo instance.

### Addons Directory

This repository contains Odoo addons for the Noetics project. All custom modules,
including `noetics_mps`, are located in the `addons/` directory.

### Directory Structure

```
.
├── addons/
│   └── noetics_mps/
│       ├── __init__.py
│       ├── __manifest__.py
│       ├── models/
│       │   └── ...
│       ├── security/
│       │   └── ...
│       ├── tests/
│       │   └── ...
│       ├── views/
│       │   └── ...
│       └── README.md   # (optional: module-specific)
├── conf/
│   └── odoo.conf
├── mock_api/
│   └── meters.json
├── Dockerfile
├── docker-compose.yml
├── .gitignore
├── README.md
└── odoo_pg_pass   # (secret file for DB password)
```

---

## 7. Running Tests

To run the Odoo tests for the `noetics_mps` module, use the following command:

```

docker exec odoo17-noetics-challenge-web odoo --workers=0 --test-tags noetics_mps
--stop-after-init --log-level=test -d odoo-test --db_user=odoo --db_port=5432
--db_password=password --db_host=db -i noetics_mps

```

**Instructions:**

1. Make sure your Odoo docker environment is set up and running.
2. The `-i noetics_mps` flag installs the `noetics_mps` module before running tests.
3. The server will run tests and stop automatically after completion.
4. Adjust ports if needed to avoid conflicts.

---

## 8. Design Justification

Include a short write-up explaining:

- Key design decisions
- Trade-offs you made
- What you would improve with more time

## 9. Submission Instructions

1. **Repository Upload**

   - Upload your completed solution to a GitHub repository.
   - If your repository is private, add the following GitHub users as collaborators so
     they can access your submission:
     - [@miikanissi](https://github.com/miikanissi)

2. **README Checklist**

   - Ensure your `README.md` includes:
     - Setup instructions (if additional setup is needed)
     - Design justification (key decisions, trade-offs, improvements)
     - Any additional notes for reviewers

3. **Directory Structure**

   - Follow the directory structure outlined above.
   - Place your Odoo module in `addons/noetics_mps/`.

4. **Notify Us**
   - Once your submission is ready and collaborators have been added, notify us via
     email.

## 10. Questions & Support

If you need any help or have additional questions during the challenge, please reach out
to us via email:

- miika@noeticerp.com

We are happy to clarify requirements or assist with any issues you encounter.
