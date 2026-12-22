# Football Team Performance Tracker (Database Based on SQL)

A reproducible MySQL 8.0+ database project for a small football team. The SQL setup script creates the schema and deterministic synthetic demonstration records. These are not real athlete measurements.

## Project files

- `football_team_performance.sql` creates the five tables, keys, constraints, indexes, and synthetic sample rows.
- `analysis_queries.sql` provides roster, attendance, nutrition, fitness, and `EXPLAIN` queries.
- `database_design.md` documents the conceptual and physical schema and design decisions.
- `make_figures.py` generates the project charts.
- `figures/` contains the conceptual Chen ER diagram, physical schema, charts, and MySQL Workbench result screenshots.
- `Football_Team_Performance_Tracker_Screenshots.zip` contains the full-resolution screenshot and figure set indexed by the report.

## Run the database

1. Start MySQL 8.0+ and open a SQL client such as MySQL Workbench.
2. Run `football_team_performance.sql` to create the database and its synthetic sample data.
3. Run `analysis_queries.sql` to reproduce the report queries.

The EXPLAIN row counts are optimizer estimates, not elapsed-time benchmark measurements. Nutrition and fitness records are synthetic examples, not health advice or actual athlete results.

Public project repository: https://github.com/WalidAg1013/football-team-performance-tracker-database-based-on-sql-
