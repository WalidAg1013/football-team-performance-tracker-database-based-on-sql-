from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont


OUT = Path(__file__).parent / "figures"
OUT.mkdir(exist_ok=True)
FONT_PATH = Path(r"C:\Windows\Fonts\times.ttf")
FONT_BOLD_PATH = Path(r"C:\Windows\Fonts\timesbd.ttf")


def font(size, bold=False):
    return ImageFont.truetype(str(FONT_BOLD_PATH if bold else FONT_PATH), size)


def draw_bar_chart(path, title, labels, values, colors, y_max, y_label, value_labels=None):
    width, height = 1400, 820
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    navy = (29, 52, 84)
    gray = (95, 108, 124)
    grid = (224, 230, 238)
    draw.text((90, 48), title, fill=navy, font=font(38, True))
    left, top, right, bottom = 160, 150, 1310, 670
    tick_count = 4 if title.startswith("Player Attendance") else 5
    for tick in range(0, tick_count + 1):
        val = y_max * tick / tick_count
        y = bottom - (bottom - top) * tick / tick_count
        draw.line((left, y, right, y), fill=grid, width=2)
        draw.text((98, y - 16), f"{val:.0f}", fill=gray, font=font(20))
    n = len(values)
    slot = (right - left) / n
    bar_width = min(96, slot * 0.62)
    for i, (label, value) in enumerate(zip(labels, values)):
        x_mid = left + slot * (i + 0.5)
        bar_h = (bottom - top) * value / y_max
        rect = (x_mid - bar_width / 2, bottom - bar_h, x_mid + bar_width / 2, bottom)
        draw.rounded_rectangle(rect, radius=8, fill=colors[i % len(colors)])
        display = value_labels[i] if value_labels else f"{value:g}"
        box = draw.textbbox((0, 0), display, font=font(20, True))
        draw.text((x_mid - (box[2] - box[0]) / 2, bottom - bar_h - 31), display, fill=navy, font=font(20, True))
        label_box = draw.textbbox((0, 0), label, font=font(19))
        draw.text((x_mid - (label_box[2] - label_box[0]) / 2, bottom + 16), label, fill=gray, font=font(19))
    draw.line((left, bottom, right, bottom), fill=navy, width=3)
    draw.text((90, 750), "Source: SQL aggregation on the synthetic sample records.", fill=gray, font=font(18))
    image.save(path, dpi=(180, 180))


draw_bar_chart(
    OUT / "attendance_distribution.png",
    "Player Attendance Rate Distribution",
    ["100%", "87.5%", "75%"],
    [5, 7, 3],
    [(58, 125, 92), (70, 142, 171), (232, 159, 60)],
    8,
    "Players",
    ["5 players", "7 players", "3 players"],
)

draw_bar_chart(
    OUT / "nutrition_daily_averages.png",
    "Average Daily Calories per Player",
    ["Jan 05", "Jan 06", "Jan 07", "Jan 08", "Jan 09", "Jan 10", "Jan 11"],
    [2296, 2308, 2279, 2283, 2302, 2290, 2309],
    [(61, 126, 166)] * 7,
    2600,
    "Kilocalories per player-day",
    ["2,296", "2,308", "2,279", "2,283", "2,302", "2,290", "2,309"],
)


def fitness_chart():
    width, height = 1400, 820
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    navy = (29, 52, 84)
    gray = (95, 108, 124)
    grid = (224, 230, 238)
    draw.text((90, 48), "Fitness Assessment Averages", fill=navy, font=font(38, True))
    panels = [
        (160, 165, 680, 665, "30 m sprint (seconds)", [4.29, 4.21], 4.5, 4.0, ["4.29", "4.21"]),
        (770, 165, 1290, 665, "Yo-Yo test (metres)", [1635.27, 1829.87], 2200, 1200, ["1,635", "1,830"]),
    ]
    for left, top, right, bottom, heading, vals, maxval, minval, shown in panels:
        draw.text((left, 115), heading, fill=gray, font=font(25, True))
        for j in range(6):
            val = minval + (maxval - minval) * j / 5
            y = bottom - (bottom - top) * j / 5
            draw.line((left, y, right, y), fill=grid, width=2)
            draw.text((left - 80, y - 14), f"{val:.0f}" if maxval > 10 else f"{val:.1f}", fill=gray, font=font(18))
        for idx, (value, label, color) in enumerate(zip(vals, ["Baseline", "Follow-up"], [(61, 126, 166), (232, 159, 60)])):
            x = left + 160 + idx * 205
            bar_height = (bottom - top) * (value - minval) / (maxval - minval)
            draw.rounded_rectangle((x - 54, bottom - bar_height, x + 54, bottom), radius=8, fill=color)
            draw.text((x - 44, bottom - bar_height - 32), shown[idx], fill=navy, font=font(19, True))
            draw.text((x - 50, bottom + 14), label, fill=gray, font=font(19))
        draw.line((left, bottom, right, bottom), fill=navy, width=3)
    draw.text((90, 750), "Source: FitnessAssessments; synthetic baseline and follow-up records.", fill=gray, font=font(18))
    image.save(OUT / "fitness_progress.png", dpi=(180, 180))


def attendance_status_chart():
    draw_bar_chart(
        OUT / "attendance_status_comparison.png",
        "Attendance Status Comparison",
        ["Present", "Late", "Absent / Excused"],
        [98, 9, 13],
        [(58, 125, 92), (232, 159, 60), (214, 99, 87)],
        120,
        "Records",
        ["98 (81.7%)", "9 (7.5%)", "13 (10.8%)"],
    )


def plan_chart():
    width, height = 1400, 820
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    navy = (29, 52, 84)
    gray = (95, 108, 124)
    grid = (224, 230, 238)
    draw.text((90, 48), "Estimated Rows per Nutrition Query Plan", fill=navy, font=font(38, True))
    left, top, right, bottom = 220, 160, 1180, 665
    for tick in range(0, 6):
        val = 420 * tick / 5
        y = bottom - (bottom - top) * tick / 5
        draw.line((left, y, right, y), fill=grid, width=2)
        draw.text((150, y - 15), f"{val:.0f}", fill=gray, font=font(20))
    for x, val, label, color in [(480, 420, "Index ignored\nALL scan", (214, 99, 87)), (900, 28, "Composite index\nrange", (58, 125, 92))]:
        bar_h = (bottom - top) * val / 420
        draw.rounded_rectangle((x - 100, bottom - bar_h, x + 100, bottom), radius=10, fill=color)
        draw.text((x - 30, bottom - bar_h - 38), str(val), fill=navy, font=font(24, True))
        lines = label.split("\n")
        for i, line in enumerate(lines):
            bb = draw.textbbox((0, 0), line, font=font(21))
            draw.text((x - (bb[2] - bb[0]) / 2, bottom + 18 + i * 28), line, fill=gray, font=font(21))
    draw.line((left, bottom, right, bottom), fill=navy, width=3)
    draw.text((90, 750), "Source: MySQL 8.0.46 EXPLAIN estimates; not elapsed-time measurements.", fill=gray, font=font(18))
    image.save(OUT / "index_plan_comparison.png", dpi=(180, 180))


def physical_schema_chart():
    width, height = 2000, 1250
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    navy = (29, 52, 84)
    blue = (71, 111, 153)
    gray = (95, 108, 124)
    pale = (239, 245, 250)
    draw.text((90, 40), "Physical Relational Schema (MySQL 8.0)", fill=navy, font=font(46, True))

    def table_box(box, title, fields):
        left, top, right, bottom = box
        draw.rounded_rectangle(box, radius=14, fill=pale, outline=navy, width=4)
        draw.rounded_rectangle((left, top, right, top + 58), radius=12, fill=navy)
        draw.rectangle((left, top + 42, right, top + 58), fill=navy)
        draw.text((left + 20, top + 12), title, fill="white", font=font(27, True))
        y = top + 72
        for item in fields:
            draw.text((left + 22, y), item, fill=navy, font=font(22))
            y += 34

    def relation(points, label, label_position):
        draw.line(points, fill=blue, width=5, joint="curve")
        x1, y1 = points[-2]
        x2, y2 = points[-1]
        angle = math.atan2(y2 - y1, x2 - x1)
        size = 20
        tip = (x2, y2)
        left = (x2 - size * math.cos(angle - math.pi / 6), y2 - size * math.sin(angle - math.pi / 6))
        right = (x2 - size * math.cos(angle + math.pi / 6), y2 - size * math.sin(angle + math.pi / 6))
        draw.polygon([tip, left, right], fill=blue)
        draw.text(label_position, label, fill=navy, font=font(20, True))

    table_box((60, 200, 540, 530), "Players", [
        "PK player_id", "full_name", "shirt_number (unique)", "position", "date_joined", "active",
    ])
    table_box((760, 200, 1240, 530), "PlayerTraining", [
        "PK, FK player_id", "PK, FK session_id", "attendance_status", "effort_rating",
    ])
    table_box((1460, 200, 1940, 530), "TrainingSessions", [
        "PK session_id", "session_date", "focus", "duration_minutes", "location",
    ])
    table_box((250, 720, 800, 1095), "NutritionLogs", [
        "PK log_id", "FK player_id", "log_date", "meal_type", "calories_kcal", "protein_g", "carbohydrates_g", "fat_g", "water_ml",
    ])
    table_box((1200, 720, 1750, 1095), "FitnessAssessments", [
        "PK assessment_id", "FK player_id", "assessment_date", "test_name", "result_value", "unit",
    ])

    relation([(540, 365), (760, 365)], "1 : many", (585, 325))
    relation([(1460, 430), (1240, 430)], "1 : many", (1280, 390))
    relation([(330, 530), (470, 720)], "1 : many", (300, 620))
    relation([(500, 500), (650, 620), (1200, 760)], "1 : many", (840, 635))
    draw.text((90, 1165), "PK = primary key   FK = foreign key   PlayerTraining resolves the player-session many-to-many relationship.", fill=gray, font=font(20))
    image.save(OUT / "physical_schema.png", dpi=(180, 180))


def position_attendance_chart():
    width, height = 1400, 820
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    navy = (29, 52, 84)
    blue = (61, 126, 166)
    gray = (95, 108, 124)
    grid = (224, 230, 238)
    draw.text((90, 42), "Attendance Rate by Playing Position", fill=navy, font=font(38, True))
    left, top, right, bottom = 170, 160, 1300, 645
    for tick in range(0, 101, 25):
        y = bottom - (bottom - top) * tick / 100
        draw.line((left, y, right, y), fill=grid, width=2)
        draw.text((95, y - 14), f"{tick}%", fill=gray, font=font(19))

    groups = [
        ("Goalkeeper", 1, 100.0),
        ("Defender", 5, 92.5),
        ("Midfielder", 5, 87.5),
        ("Forward", 4, 84.4),
    ]
    slot = (right - left) / len(groups)
    bar_width = 150
    for i, (label, squad_size, rate) in enumerate(groups):
        x_mid = left + slot * (i + 0.5)
        bar_height = (bottom - top) * rate / 100
        draw.rounded_rectangle(
            (x_mid - bar_width / 2, bottom - bar_height, x_mid + bar_width / 2, bottom),
            radius=9,
            fill=blue,
        )
        shown = f"{rate:.1f}%"
        box = draw.textbbox((0, 0), shown, font=font(23, True))
        draw.text((x_mid - (box[2] - box[0]) / 2, bottom - bar_height - 34), shown, fill=navy, font=font(23, True))
        label_box = draw.textbbox((0, 0), label, font=font(21))
        draw.text((x_mid - (label_box[2] - label_box[0]) / 2, bottom + 17), label, fill=gray, font=font(21))
        count = f"n = {squad_size}"
        count_box = draw.textbbox((0, 0), count, font=font(18))
        draw.text((x_mid - (count_box[2] - count_box[0]) / 2, bottom + 47), count, fill=gray, font=font(18))

    draw.line((left, bottom, right, bottom), fill=navy, width=3)
    draw.text(
        (90, 755),
        "Source: SQL aggregation on synthetic records; Present and Late count as attended.",
        fill=gray,
        font=font(18),
    )
    image.save(OUT / "position_attendance_comparison.png", dpi=(180, 180))


def position_attendance_combo_chart():
    width, height = 1400, 820
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    navy = (29, 52, 84)
    blue = (61, 126, 166)
    orange = (232, 159, 60)
    gray = (95, 108, 124)
    grid = (224, 230, 238)

    draw.text((90, 38), "Squad Composition and Attendance Rate by Position", fill=navy, font=font(34, True))
    draw.text((170, 125), "Players in squad", fill=gray, font=font(19, True))
    draw.text((1090, 125), "Attendance rate (%)", fill=gray, font=font(19, True))

    # Keep both measures on their own labeled axes so the line is not scaled
    # or annotated as a transformed percentage.
    left, top, right, bottom = 175, 175, 1230, 650
    y_max_players = 7
    for tick in range(0, y_max_players + 1):
        y = bottom - (bottom - top) * tick / y_max_players
        draw.line((left, y, right, y), fill=grid, width=2)
        label_box = draw.textbbox((0, 0), str(tick), font=font(18))
        draw.text((left - 36 - (label_box[2] - label_box[0]), y - 13), str(tick), fill=gray, font=font(18))
    for tick in range(0, 101, 20):
        y = bottom - (bottom - top) * tick / 100
        draw.text((right + 12, y - 13), str(tick), fill=gray, font=font(18))

    groups = [
        ("Goalkeeper", 1, 100.0),
        ("Defender", 5, 92.5),
        ("Midfielder", 5, 87.5),
        ("Forward", 4, 84.4),
    ]
    slot = (right - left) / len(groups)
    points = []
    for i, (label, players, rate) in enumerate(groups):
        x_mid = left + slot * (i + 0.5)
        bar_height = (bottom - top) * players / y_max_players
        draw.rounded_rectangle(
            (x_mid - 58, bottom - bar_height, x_mid + 58, bottom),
            radius=8,
            fill=blue,
        )
        player_text = str(players)
        player_box = draw.textbbox((0, 0), player_text, font=font(21, True))
        draw.text((x_mid - (player_box[2] - player_box[0]) / 2, bottom - bar_height - 29), player_text, fill=navy, font=font(21, True))
        label_box = draw.textbbox((0, 0), label, font=font(19))
        draw.text((x_mid - (label_box[2] - label_box[0]) / 2, bottom + 16), label, fill=gray, font=font(19))
        points.append((x_mid, bottom - (bottom - top) * rate / 100, rate))

    draw.line([(x, y) for x, y, _ in points], fill=orange, width=6)
    for x, y, rate in points:
        radius = 9
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=orange)
        shown = f"{rate:.1f}%"
        box = draw.textbbox((0, 0), shown, font=font(21, True))
        draw.text((x - (box[2] - box[0]) / 2, y - 38), shown, fill=(142, 88, 22), font=font(21, True))

    draw.line((left, bottom, right, bottom), fill=navy, width=3)

    # Legend uses the exact plotted units: roster counts and percentage rates.
    legend_y = 83
    draw.rectangle((870, legend_y + 2, 900, legend_y + 22), fill=blue)
    draw.text((910, legend_y), "Players in squad", fill=gray, font=font(17))
    draw.line((1080, legend_y + 12, 1115, legend_y + 12), fill=orange, width=5)
    draw.ellipse((1092, legend_y + 4, 1104, legend_y + 20), fill=orange)
    draw.text((1125, legend_y), "Average attendance rate (%)", fill=gray, font=font(17))

    draw.text(
        (90, 755),
        "Source: SQL aggregation on synthetic records; Present and Late count as attended.",
        fill=gray,
        font=font(18),
    )
    image.save(OUT / "position_attendance_rate_squad_size.png", dpi=(180, 180))


def performance_summary_chart():
    width, height = 1600, 880
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    navy = (29, 52, 84)
    gray = (95, 108, 124)
    grid = (224, 230, 238)
    blue = (61, 126, 166)
    orange = (232, 159, 60)
    green = (58, 125, 92)
    red = (214, 99, 87)
    draw.text((500, 35), "Performance Analysis Summary", fill=navy, font=font(42, True))

    draw.text((75, 105), "Sample Database Table Sizes", fill=navy, font=font(29, True))
    draw.text((875, 105), "EXPLAIN Rows for Player Nutrition Lookup", fill=navy, font=font(29, True))

    # Log scale keeps small tables visible alongside the larger nutrition table.
    plot_left, plot_right = 275, 745
    plot_top, plot_bottom = 205, 650
    log_max = math.log10(500)
    for value in (1, 10, 100, 500):
        x = plot_left + (plot_right - plot_left) * math.log10(value) / log_max
        draw.line((x, plot_top - 12, x, plot_bottom), fill=grid, width=2)
        label = f"{value:,}"
        box = draw.textbbox((0, 0), label, font=font(18))
        draw.text((x - (box[2] - box[0]) / 2, plot_bottom + 10), label, fill=gray, font=font(18))
    table_rows = [
        ("TrainingSessions", 8, blue),
        ("Players", 15, blue),
        ("FitnessAssessments", 60, green),
        ("PlayerTraining", 120, orange),
        ("NutritionLogs", 420, red),
    ]
    row_step = 78
    for i, (label, value, color) in enumerate(table_rows):
        center_y = plot_top + 30 + i * row_step
        label_box = draw.textbbox((0, 0), label, font=font(19))
        draw.text((plot_left - 16 - (label_box[2] - label_box[0]), center_y - 13), label, fill=gray, font=font(19))
        x_end = plot_left + (plot_right - plot_left) * math.log10(value) / log_max
        draw.rounded_rectangle((plot_left, center_y - 20, x_end, center_y + 20), radius=6, fill=color)
        draw.text((x_end + 9, center_y - 15), str(value), fill=navy, font=font(19, True))
    draw.text((355, 705), "Rows in sample database (log scale)", fill=gray, font=font(19))

    # The EXPLAIN comparison is explicitly an estimated row count, not elapsed time.
    right_left, right_right = 890, 1535
    chart_top, chart_bottom, y_max = 245, 650, 450
    for value in (0, 100, 200, 300, 400):
        y = chart_bottom - (chart_bottom - chart_top) * value / y_max
        draw.line((right_left + 50, y, right_right, y), fill=grid, width=2)
        draw.text((right_left, y - 13), str(value), fill=gray, font=font(18))
    callout = "93.3% fewer estimated rows"
    callout_box = draw.textbbox((0, 0), callout, font=font(21, True))
    callout_width = callout_box[2] - callout_box[0] + 34
    callout_x, callout_y = right_left + 132, 160
    draw.rounded_rectangle(
        (callout_x, callout_y, callout_x + callout_width, callout_y + 42),
        radius=8,
        fill=(255, 247, 212),
        outline=(217, 177, 65),
        width=2,
    )
    draw.text((callout_x + 17, callout_y + 7), callout, fill=navy, font=font(21, True))
    for x_mid, value, label, color in [
        (1080, 28, "Composite index\nrange access", green),
        (1370, 420, "Index ignored\nfull table scan", red),
    ]:
        bar_height = (chart_bottom - chart_top) * value / y_max
        draw.rounded_rectangle(
            (x_mid - 76, chart_bottom - bar_height, x_mid + 76, chart_bottom),
            radius=8,
            fill=color,
        )
        shown = str(value)
        box = draw.textbbox((0, 0), shown, font=font(22, True))
        draw.text((x_mid - (box[2] - box[0]) / 2, chart_bottom - bar_height - 31), shown, fill=navy, font=font(22, True))
        for line_index, line in enumerate(label.split("\n")):
            box = draw.textbbox((0, 0), line, font=font(18))
            draw.text((x_mid - (box[2] - box[0]) / 2, chart_bottom + 16 + line_index * 26), line, fill=gray, font=font(18))
    draw.line((right_left + 50, chart_bottom, right_right, chart_bottom), fill=navy, width=3)
    draw.text(
        (75, 825),
        "Source: MySQL EXPLAIN estimates; optimizer row estimates are not elapsed-time measurements.",
        fill=gray,
        font=font(18),
    )
    image.save(OUT / "performance_analysis_summary.png", dpi=(180, 180))


fitness_chart()
plan_chart()
attendance_status_chart()
physical_schema_chart()
position_attendance_chart()
position_attendance_combo_chart()
performance_summary_chart()
