# RetailFlow Architecture

1. Source data is generated as realistic e-commerce CSV files.
2. Python extracts the files.
3. Validation applies schema and business rules.
4. Invalid records are separated into rejected output.
5. Valid records are transformed into analytical structures.
6. PostgreSQL stores dimensions and facts.
7. SQL indexes support common analytical filters.
8. Airflow orchestrates the workflow and retries failed tasks.
9. pytest protects validation and transformation logic.

The architecture intentionally stays within a junior Data Engineer scope while demonstrating production-oriented engineering practices.
