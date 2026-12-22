-- Football Team Performance Tracker
-- MySQL 8.0+ starter database for a 15-player football squad.

CREATE DATABASE IF NOT EXISTS `final project`
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_0900_ai_ci;

USE `final project`;

CREATE TABLE IF NOT EXISTS Players (
  player_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(100) NOT NULL,
  shirt_number TINYINT UNSIGNED NOT NULL UNIQUE,
  position ENUM('Goalkeeper', 'Defender', 'Midfielder', 'Forward') NOT NULL,
  date_joined DATE NOT NULL,
  active BOOLEAN NOT NULL DEFAULT TRUE,
  CONSTRAINT chk_player_shirt_number CHECK (shirt_number BETWEEN 1 AND 99)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS TrainingSessions (
  session_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  session_date DATE NOT NULL,
  focus VARCHAR(100) NOT NULL,
  duration_minutes SMALLINT UNSIGNED NOT NULL,
  location VARCHAR(100) NOT NULL,
  CONSTRAINT chk_session_duration CHECK (duration_minutes > 0),
  INDEX idx_training_session_date (session_date)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS PlayerTraining (
  player_id INT UNSIGNED NOT NULL,
  session_id INT UNSIGNED NOT NULL,
  attendance_status ENUM('Present', 'Absent', 'Late', 'Excused') NOT NULL,
  effort_rating DECIMAL(3,1) NULL,
  PRIMARY KEY (player_id, session_id),
  CONSTRAINT chk_effort_rating CHECK (effort_rating IS NULL OR effort_rating BETWEEN 1.0 AND 10.0),
  CONSTRAINT fk_player_training_player FOREIGN KEY (player_id)
    REFERENCES Players (player_id) ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_player_training_session FOREIGN KEY (session_id)
    REFERENCES TrainingSessions (session_id) ON UPDATE CASCADE ON DELETE CASCADE,
  INDEX idx_player_training_session (session_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS NutritionLogs (
  log_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  player_id INT UNSIGNED NOT NULL,
  log_date DATE NOT NULL,
  meal_type ENUM('Breakfast', 'Lunch', 'Dinner', 'Snack') NOT NULL,
  calories_kcal DECIMAL(7,1) NOT NULL,
  protein_g DECIMAL(6,1) NOT NULL,
  carbohydrates_g DECIMAL(6,1) NOT NULL,
  fat_g DECIMAL(6,1) NOT NULL,
  water_ml SMALLINT UNSIGNED NOT NULL DEFAULT 0,
  CONSTRAINT chk_nutrition_calories CHECK (calories_kcal >= 0),
  CONSTRAINT chk_nutrition_protein CHECK (protein_g >= 0),
  CONSTRAINT chk_nutrition_carbohydrates CHECK (carbohydrates_g >= 0),
  CONSTRAINT chk_nutrition_fat CHECK (fat_g >= 0),
  CONSTRAINT fk_nutrition_player FOREIGN KEY (player_id)
    REFERENCES Players (player_id) ON UPDATE CASCADE ON DELETE CASCADE,
  INDEX idx_nutrition_player_date (player_id, log_date)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS FitnessAssessments (
  assessment_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  player_id INT UNSIGNED NOT NULL,
  assessment_date DATE NOT NULL,
  test_name VARCHAR(100) NOT NULL,
  result_value DECIMAL(8,2) NOT NULL,
  unit VARCHAR(30) NOT NULL,
  CONSTRAINT chk_assessment_result CHECK (result_value >= 0),
  CONSTRAINT fk_assessment_player FOREIGN KEY (player_id)
    REFERENCES Players (player_id) ON UPDATE CASCADE ON DELETE CASCADE,
  INDEX idx_assessment_player_date (player_id, assessment_date)
) ENGINE=InnoDB;

-- Placeholder records: replace these labels with fictional or approved sample names.
INSERT INTO Players (full_name, shirt_number, position, date_joined) VALUES
  ('Player 01', 1, 'Goalkeeper', '2026-01-01'),
  ('Player 02', 2, 'Defender', '2026-01-01'),
  ('Player 03', 3, 'Defender', '2026-01-01'),
  ('Player 04', 4, 'Defender', '2026-01-01'),
  ('Player 05', 5, 'Defender', '2026-01-01'),
  ('Player 06', 6, 'Defender', '2026-01-01'),
  ('Player 07', 7, 'Midfielder', '2026-01-01'),
  ('Player 08', 8, 'Midfielder', '2026-01-01'),
  ('Player 09', 9, 'Midfielder', '2026-01-01'),
  ('Player 10', 10, 'Midfielder', '2026-01-01'),
  ('Player 11', 11, 'Midfielder', '2026-01-01'),
  ('Player 12', 12, 'Forward', '2026-01-01'),
  ('Player 13', 13, 'Forward', '2026-01-01'),
  ('Player 14', 14, 'Forward', '2026-01-01'),
  ('Player 15', 15, 'Forward', '2026-01-01');

INSERT INTO TrainingSessions (session_date, focus, duration_minutes, location) VALUES
  ('2026-01-05', 'Aerobic conditioning', 75, 'Training Ground'),
  ('2026-01-07', 'Passing and possession', 90, 'Training Ground'),
  ('2026-01-09', 'Shooting and finishing', 80, 'Main Pitch'),
  ('2026-01-12', 'Speed and agility', 70, 'Training Ground'),
  ('2026-01-14', 'Defensive shape', 90, 'Main Pitch'),
  ('2026-01-16', 'Small-sided match play', 90, 'Main Pitch'),
  ('2026-01-19', 'Strength and conditioning', 65, 'Gym'),
  ('2026-01-21', 'Set pieces and tactics', 85, 'Main Pitch');

-- Create one attendance/performance record per player per session.
-- The predictable pattern makes the sample data reproducible for course analysis.
INSERT INTO PlayerTraining (player_id, session_id, attendance_status, effort_rating)
SELECT p.player_id,
       s.session_id,
       CASE
         WHEN MOD(p.player_id + s.session_id, 17) = 0 THEN 'Excused'
         WHEN MOD(p.player_id * 3 + s.session_id, 19) = 0 THEN 'Absent'
         WHEN MOD(p.player_id + 2 * s.session_id, 11) = 0 THEN 'Late'
         ELSE 'Present'
       END,
       CASE
         WHEN MOD(p.player_id + s.session_id, 17) = 0
           OR MOD(p.player_id * 3 + s.session_id, 19) = 0 THEN NULL
         ELSE 6.0 + MOD(p.player_id * 2 + s.session_id, 5)
       END
FROM Players AS p
CROSS JOIN TrainingSessions AS s;

-- Four meal logs per player for seven sample days (420 records in total).
INSERT INTO NutritionLogs
  (player_id, log_date, meal_type, calories_kcal, protein_g,
   carbohydrates_g, fat_g, water_ml)
SELECT p.player_id,
       d.log_date,
       m.meal_type,
       m.base_calories + MOD(p.player_id * 37 + DAYOFMONTH(d.log_date) * 13 + m.meal_offset, 121),
       m.base_protein + MOD(p.player_id + DAYOFMONTH(d.log_date), 12),
       m.base_carbohydrates + MOD(p.player_id * 2 + DAYOFMONTH(d.log_date), 31),
       m.base_fat + MOD(p.player_id + DAYOFMONTH(d.log_date) * 2, 13),
       CASE WHEN m.meal_type = 'Snack' THEN 250 ELSE 500 END
         + MOD(p.player_id * 31 + DAYOFMONTH(d.log_date) * 17, 401)
FROM Players AS p
CROSS JOIN (
  SELECT DATE('2026-01-05') AS log_date UNION ALL
  SELECT DATE('2026-01-06') UNION ALL
  SELECT DATE('2026-01-07') UNION ALL
  SELECT DATE('2026-01-08') UNION ALL
  SELECT DATE('2026-01-09') UNION ALL
  SELECT DATE('2026-01-10') UNION ALL
  SELECT DATE('2026-01-11')
) AS d
CROSS JOIN (
  SELECT 'Breakfast' AS meal_type, 510 AS base_calories, 22 AS base_protein,
         68 AS base_carbohydrates, 13 AS base_fat, 1 AS meal_offset
  UNION ALL
  SELECT 'Lunch', 690, 35, 82, 20, 2
  UNION ALL
  SELECT 'Dinner', 640, 32, 75, 19, 3
  UNION ALL
  SELECT 'Snack', 220, 12, 25, 8, 4
) AS m;

-- Baseline and follow-up assessments per player, with units recorded alongside results.
INSERT INTO FitnessAssessments
  (player_id, assessment_date, test_name, result_value, unit)
SELECT player_id, '2026-01-04', '30m sprint',
       4.20 + MOD(player_id * 7, 19) / 100, 'seconds'
FROM Players
UNION ALL
SELECT player_id, '2026-01-04', 'Yo-Yo intermittent recovery test',
       1200 + MOD(player_id * 137, 901), 'metres'
FROM Players;

INSERT INTO FitnessAssessments
  (player_id, assessment_date, test_name, result_value, unit)
SELECT player_id, '2026-01-22', '30m sprint',
       4.20 + MOD(player_id * 7, 19) / 100
         - (0.03 + MOD(player_id * 3, 10) / 100), 'seconds'
FROM Players
UNION ALL
SELECT player_id, '2026-01-22', 'Yo-Yo intermittent recovery test',
       1300 + MOD(player_id * 137, 901) + MOD(player_id * 47, 201), 'metres'
FROM Players;
