# Football Team Performance Tracker — Database Design

## Entity–relationship diagram

```mermaid
erDiagram
    Players ||--o{ PlayerTraining : attends
    TrainingSessions ||--o{ PlayerTraining : includes
    Players ||--o{ NutritionLogs : records
    Players ||--o{ FitnessAssessments : completes

    Players {
        INT player_id PK
        VARCHAR full_name
        TINYINT shirt_number UK
        ENUM position
        DATE date_joined
        BOOLEAN active
    }
    TrainingSessions {
        INT session_id PK
        DATE session_date
        VARCHAR focus
        SMALLINT duration_minutes
        VARCHAR location
    }
    PlayerTraining {
        INT player_id PK, FK
        INT session_id PK, FK
        ENUM attendance_status
        DECIMAL effort_rating
    }
    NutritionLogs {
        BIGINT log_id PK
        INT player_id FK
        DATE log_date
        ENUM meal_type
        DECIMAL calories_kcal
        DECIMAL protein_g
        DECIMAL carbohydrates_g
        DECIMAL fat_g
        SMALLINT water_ml
    }
    FitnessAssessments {
        BIGINT assessment_id PK
        INT player_id FK
        DATE assessment_date
        VARCHAR test_name
        DECIMAL result_value
        VARCHAR unit
    }
```

`Players` and `TrainingSessions` have a many-to-many relationship: a player can attend many sessions, and a session can include many players. `PlayerTraining` resolves that relationship and stores attendance and effort for each player at each session. Nutrition logs and fitness assessments belong to one player each.

## Data dictionary

### Players

| Column | MySQL type | Key / rule | Meaning |
|---|---|---|---|
| `player_id` | `INT UNSIGNED` | Primary key, auto-increment | Unique identifier for a player |
| `full_name` | `VARCHAR(100)` | Required | Player name; current sample values are placeholders |
| `shirt_number` | `TINYINT UNSIGNED` | Required, unique, 1–99 | Squad shirt number |
| `position` | `ENUM` | Required: Goalkeeper, Defender, Midfielder, Forward | Main playing position |
| `date_joined` | `DATE` | Required | Date the player joined the example squad |
| `active` | `BOOLEAN` | Required, defaults to `TRUE` | Whether the player is currently active |

### TrainingSessions

| Column | MySQL type | Key / rule | Meaning |
|---|---|---|---|
| `session_id` | `INT UNSIGNED` | Primary key, auto-increment | Unique identifier for a training session |
| `session_date` | `DATE` | Required; indexed | Date the session took place |
| `focus` | `VARCHAR(100)` | Required | Main topic, such as passing or conditioning |
| `duration_minutes` | `SMALLINT UNSIGNED` | Required, greater than 0 | Session duration in minutes |
| `location` | `VARCHAR(100)` | Required | Training venue |

### PlayerTraining

| Column | MySQL type | Key / rule | Meaning |
|---|---|---|---|
| `player_id` | `INT UNSIGNED` | Composite primary key; foreign key to `Players.player_id` | Player recorded for the session |
| `session_id` | `INT UNSIGNED` | Composite primary key; foreign key to `TrainingSessions.session_id` | Session attended or missed |
| `attendance_status` | `ENUM` | Required: Present, Absent, Late, Excused | Attendance outcome |
| `effort_rating` | `DECIMAL(3,1)` | Optional; if supplied, 1.0–10.0 | Coach-assigned effort rating; left empty for absent or excused records |

The composite primary key `(player_id, session_id)` prevents duplicate attendance records for the same player and session.

### NutritionLogs

| Column | MySQL type | Key / rule | Meaning |
|---|---|---|---|
| `log_id` | `BIGINT UNSIGNED` | Primary key, auto-increment | Unique identifier for a meal log |
| `player_id` | `INT UNSIGNED` | Required; foreign key to `Players.player_id` | Player who logged the meal |
| `log_date` | `DATE` | Required; indexed with `player_id` | Date of the meal |
| `meal_type` | `ENUM` | Required: Breakfast, Lunch, Dinner, Snack | Meal category |
| `calories_kcal` | `DECIMAL(7,1)` | Required, non-negative | Energy recorded for the meal in kilocalories |
| `protein_g` | `DECIMAL(6,1)` | Required, non-negative | Protein in grams |
| `carbohydrates_g` | `DECIMAL(6,1)` | Required, non-negative | Carbohydrates in grams |
| `fat_g` | `DECIMAL(6,1)` | Required, non-negative | Fat in grams |
| `water_ml` | `SMALLINT UNSIGNED` | Required, defaults to 0 | Water recorded with the meal in millilitres |

### FitnessAssessments

| Column | MySQL type | Key / rule | Meaning |
|---|---|---|---|
| `assessment_id` | `BIGINT UNSIGNED` | Primary key, auto-increment | Unique identifier for a test result |
| `player_id` | `INT UNSIGNED` | Required; foreign key to `Players.player_id` | Player who completed the assessment |
| `assessment_date` | `DATE` | Required; indexed with `player_id` | Date of the test |
| `test_name` | `VARCHAR(100)` | Required | Test performed, such as a 30 m sprint |
| `result_value` | `DECIMAL(8,2)` | Required, non-negative | Numeric result |
| `unit` | `VARCHAR(30)` | Required | Unit for interpreting the result, such as seconds or metres |

## Design notes

- Each table represents one main entity or relationship. Repeated session participation, meal logs, and test results are stored as separate rows rather than repeated columns.
- Every table has a primary key. Foreign keys preserve valid links between players, sessions, logs, and assessments.
- The `PlayerTraining` composite key captures the unique player–session pair and avoids storing session details repeatedly for every player.
- The database uses `InnoDB` so it supports foreign keys and transactional updates. The schema uses `utf8mb4` for text.
- Indexes support common report lookups: sessions by date; player attendance by session; nutrition logs by player and date; and fitness results by player and assessment date.
- The sample records are synthetic. Replace placeholder names and sample measurements with approved project data before submission, and describe the sample-data method accurately in the report.
