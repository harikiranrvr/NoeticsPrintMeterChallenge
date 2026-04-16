# Noetics MPS Odoo Module

## Overview
This module integrates Odoo 17 with an external (mock) meter-reading API for Managed Print Services. It manages printers, imports meter readings, calculates usage, and prepares billing data.

## Setup Instructions
- Follow the main project `README.md` for full setup and Docker instructions.
- Install this module from the Odoo Apps menu after starting the environment.

## Key Design Decisions
- **Idempotent import:** Duplicate readings are prevented by a unique constraint and logic in the import method.
- **API integration:** Uses Python `requests` to fetch data from a mock API endpoint.
- **Usage calculation:** Usage is computed as the difference between the latest and previous readings in a month.
- **UI:** Includes list/form views, usage display, and a fetch button.
- **Scheduled job:** A daily cron job fetches meter readings automatically.

## Assumptions & Limitations
- The mock API is static and does not require authentication.
- No integration with Odoo Accounting; billing data is a mockup.
- Only basic error handling and logging are implemented.
- The module is scoped for demonstration and not production use.

## Testing
- Automated tests are included for import logic, duplicate handling, and usage calculation.

## For more details
See the main project `README.md` for full requirements, setup, and usage.
