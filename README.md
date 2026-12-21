# Football Team Performance Tracker Database

A reproducible MySQL 8.0+ relational database project for a small football team. The included records are synthetic examples for demonstrating database design and SQL queries; they are not real athlete measurements.

## Files

- `football_team_performance.sql` creates the database, five tables, keys, constraints, indexes, and synthetic sample records.
- `analysis_queries.sql` contains roster, attendance, nutrition, fitness, and `EXPLAIN` analysis queries.
- `database_design.md` documents the entity relationships, data dictionary, and design choices.

## Run the project

1. Start a MySQL 8.0+ server and connect with MySQL Workbench or another MySQL client.
2. Run `football_team_performance.sql`. It creates and selects the `final project` database.
3. Run `analysis_queries.sql` to inspect the sample reports and query-plan comparison.

The query-plan row counts are optimizer estimates, not elapsed-time measurements. Nutrition and fitness values are synthetic demonstrations, not health advice or real performance results.
