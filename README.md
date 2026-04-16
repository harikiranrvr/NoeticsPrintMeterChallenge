# Noetics Managed Print Meter Integration - Module Documentation

## Setup Instructions

1. Ensure the Docker Compose environment is running:
   `docker compose up`
2. Navigate to `http://localhost:8869`, enter default login credentials (`admin` / `admin`).
3. Go to Apps section from Navigator menu on top left corner of page
4. Search for `Noetics Managed Print Meter Integration` and install the module.
5. From Navigator menu, select 'Managed Print'
6. Click 'New' -> 
    'Name'          : Give any (ex: test1) 
    'Serial Number  : from meters.json file
    'Customer'      : Select any customer from drop down
    'Balck Rate'    : any value
    'Color Rate'    : any value
6. A scheduled action is automatically created to run daily, but you can trigger imports manually  clicking the "Fetch Latest Meter Readings" button on any printer's form.

7. Running Tests automatically

To run the Odoo tests for the `noetics_mps` module, use the following command:

```
docker exec odoo17-noetics-challenge-web odoo --workers=0 --test-tags noetics_mps \
--stop-after-init --log-level=test -d odoo-test --db_user=odoo --db_port=5432 \
--db_password=password --db_host=db -i noetics_mps
```

**Instructions:**

1. Make sure your Odoo docker environment is set up and running.
2. The `-i noetics_mps` flag installs the `noetics_mps` module before running tests.
3. The server will run tests and stop automatically after completion.
4. Adjust ports if needed to avoid conflicts.


## Assumptions Made & Limitations

- **Usage Calculation:** The billing and usage logic calculates the delta strictly between the first and last meter reading *within the same calendar month*. Real-world logic might need rolling 30-day billing cycles or cross-month delta checking.
- **Mock API format:** It is assumed the mock API always returns the data structure provided in the example (with `serial`, `timestamp`, `black`, and `color`).
- **Cost Presentation:** We've surfaced the monthly costs on the Printer form to easily visualize the calculated billing data without connecting directly to Odoo's Invoicing (`account`) app.

## Key Design Decisions & Trade-offs

- **Separation of Concerns:** The API fetching logic was partitioned into an `api_integration.py` mixin/layer that extends the Printer model. This keeps the core `Printer` data structure decoupled from external networking logic.
- **Handling Data Duplication:** Instead of wiping out and re-importing data, the system strictly relies on SQL constraints combined with a quick search prior to record creation. This handles duplicates gracefully and guarantees idempotency.
- **Timestamp Parsing:** Given the mock API responds with ISO8601 formatting, simple payload text replacements were used to adapt to Odoo's internal Datetime field expectations instead of injecting heavy third-party parsing dependencies.
- **Trade-off on Billing Flow:** To adhere to the "lightweight" constraint (~3-5 hours), a full accounting integration module wasn't implemented. Instead, simple compute methods quickly display the monthly costs and return mock invoice dictionaries, serving the requirement precisely without bloating the scope.

## Future Improvements

Given more time, the following enhancements would be added:
1. **Odoo Accounting Integration:** Auto-generate draft invoices (`account.move`) at the end of each month instead of merely returning dictionary data.
2. **Dynamic Period Calculation:** Implement logic to calculate usage intelligently across billing periods rather than relying on strict literal calendar months.
3. **Pagination & Batching:** If the API scale increases, paginating requests and batch-inserting (`create` with a list of dictionaries) rather than evaluating one-by-one in a loop would greatly optimize the importer speed.
4. **Improved Out-of-Order Readings:** Add logic to sort the readings effectively rather than relying on standard Odoo implicit ordering to ensure the usage difference is perfectly mapped between chronological first and last reading.
