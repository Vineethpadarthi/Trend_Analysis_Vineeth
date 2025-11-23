Pipeline notes:
- Use the rule-based parser for initial extraction. Build a labeled sample to improve coverage.
- If data arrives as images, run OCR prior to parsing.
- Normalize suppliers with fuzzy matching table.
- For production, move DB to Postgres and schedule ETL (Airflow/Prefect).
