-- Analysis queries for the Football Team Performance Tracker.
USE `final project`;

-- 1. Squad roster grouped by playing position.
SELECT position, COUNT(*) AS player_count
FROM Players
WHERE active = TRUE
GROUP BY position
ORDER BY player_count DESC, position;

-- 2. Attendance rate and average effort rating for each player.
SELECT p.player_id, p.full_name,
       COUNT(*) AS sessions_recorded,
       SUM(pt.attendance_status = 'Present') AS sessions_present,
       SUM(pt.attendance_status = 'Late') AS sessions_late,
       SUM(pt.attendance_status IN ('Absent', 'Excused')) AS sessions_missed,
       ROUND(100.0 * SUM(pt.attendance_status IN ('Present', 'Late')) / COUNT(*), 1)
         AS attendance_rate_pct,
       ROUND(AVG(pt.effort_rating), 1) AS average_effort
FROM Players AS p
JOIN PlayerTraining AS pt ON pt.player_id = p.player_id
GROUP BY p.player_id, p.full_name
ORDER BY attendance_rate_pct DESC, average_effort DESC;

-- 3. Attendance and effort summary for each training session.
SELECT ts.session_date, ts.focus, ts.duration_minutes,
       COUNT(pt.player_id) AS squad_size,
       SUM(pt.attendance_status IN ('Present', 'Late')) AS attended,
       ROUND(AVG(pt.effort_rating), 1) AS average_effort
FROM TrainingSessions AS ts
JOIN PlayerTraining AS pt ON pt.session_id = ts.session_id
GROUP BY ts.session_id, ts.session_date, ts.focus, ts.duration_minutes
ORDER BY ts.session_date;

-- 4. Daily meal and nutrition totals for each player.
SELECT p.full_name, nl.log_date, COUNT(*) AS meals_logged,
       ROUND(SUM(nl.calories_kcal), 0) AS calories_kcal,
       ROUND(SUM(nl.protein_g), 1) AS protein_g,
       ROUND(SUM(nl.carbohydrates_g), 1) AS carbohydrates_g,
       ROUND(SUM(nl.fat_g), 1) AS fat_g,
       SUM(nl.water_ml) AS logged_water_ml
FROM Players AS p
JOIN NutritionLogs AS nl ON nl.player_id = p.player_id
GROUP BY p.player_id, p.full_name, nl.log_date
ORDER BY nl.log_date, p.shirt_number;

-- 5. Team average daily nutrition totals.
SELECT log_date,
       ROUND(AVG(daily.calories_kcal), 0) AS avg_calories_per_player,
       ROUND(AVG(daily.protein_g), 1) AS avg_protein_g_per_player,
       ROUND(AVG(daily.carbohydrates_g), 1) AS avg_carbohydrates_g_per_player,
       ROUND(AVG(daily.fat_g), 1) AS avg_fat_g_per_player,
       ROUND(AVG(daily.water_ml), 0) AS avg_logged_water_ml_per_player
FROM (
  SELECT player_id, log_date, SUM(calories_kcal) AS calories_kcal,
         SUM(protein_g) AS protein_g,
         SUM(carbohydrates_g) AS carbohydrates_g,
         SUM(fat_g) AS fat_g, SUM(water_ml) AS water_ml
  FROM NutritionLogs
  GROUP BY player_id, log_date
) AS daily
GROUP BY log_date
ORDER BY log_date;

-- 6. Compare each player's baseline and follow-up fitness results.
SELECT p.full_name, fa.test_name, fa.unit,
       MAX(CASE WHEN fa.assessment_date = '2026-01-04' THEN fa.result_value END) AS baseline,
       MAX(CASE WHEN fa.assessment_date = '2026-01-22' THEN fa.result_value END) AS follow_up,
       ROUND(
         MAX(CASE WHEN fa.assessment_date = '2026-01-22' THEN fa.result_value END)
         - MAX(CASE WHEN fa.assessment_date = '2026-01-04' THEN fa.result_value END),
         2
       ) AS numeric_change
FROM Players AS p
JOIN FitnessAssessments AS fa ON fa.player_id = p.player_id
GROUP BY p.player_id, p.full_name, fa.test_name, fa.unit
ORDER BY fa.test_name, p.shirt_number;

-- 7. Compare attendance/effort with the amount of nutrition data logged per player.
WITH attendance AS (
  SELECT player_id,
         ROUND(100.0 * SUM(attendance_status IN ('Present', 'Late')) / COUNT(*), 1)
           AS attendance_rate_pct,
         ROUND(AVG(effort_rating), 1) AS average_effort
  FROM PlayerTraining
  GROUP BY player_id
), nutrition AS (
  SELECT player_id, COUNT(*) AS meal_records
  FROM NutritionLogs
  GROUP BY player_id
)
SELECT p.full_name, a.attendance_rate_pct, a.average_effort,
       COALESCE(n.meal_records, 0) AS meal_records
FROM Players AS p
JOIN attendance AS a ON a.player_id = p.player_id
LEFT JOIN nutrition AS n ON n.player_id = p.player_id
ORDER BY a.attendance_rate_pct DESC, a.average_effort DESC;

-- 8. Performance plan for the player/date nutrition lookup index.
EXPLAIN
SELECT log_date, meal_type, calories_kcal, protein_g, carbohydrates_g, fat_g, water_ml
FROM NutritionLogs
WHERE player_id = 1 AND log_date BETWEEN '2026-01-05' AND '2026-01-11'
ORDER BY log_date;

-- 9. Comparison plan when the composite index is deliberately ignored.
EXPLAIN
SELECT log_date, meal_type, calories_kcal, protein_g, carbohydrates_g, fat_g, water_ml
FROM NutritionLogs IGNORE INDEX (idx_nutrition_player_date)
WHERE player_id = 1 AND log_date BETWEEN '2026-01-05' AND '2026-01-11'
ORDER BY log_date;

-- 10. Per-player sprint assessment results with the baseline-to-follow-up improvement.
SELECT p.player_id, p.full_name,
       MAX(CASE WHEN fa.assessment_date = '2026-01-04' THEN fa.result_value END)
         AS baseline_sec,
       MAX(CASE WHEN fa.assessment_date = '2026-01-22' THEN fa.result_value END)
         AS follow_up_sec,
       ROUND(
         MAX(CASE WHEN fa.assessment_date = '2026-01-04' THEN fa.result_value END)
         - MAX(CASE WHEN fa.assessment_date = '2026-01-22' THEN fa.result_value END),
         2
       ) AS improvement_sec
FROM Players AS p
JOIN FitnessAssessments AS fa ON fa.player_id = p.player_id
WHERE fa.test_name = '30m sprint'
GROUP BY p.player_id, p.full_name
ORDER BY p.player_id;

-- 11. Training schedule showing the eight session focus areas.
SELECT session_date, focus AS training_focus, duration_minutes, location
FROM TrainingSessions
ORDER BY session_date;
