# Open and read the CSV file
with open("C:/Users/camjh/Downloads/extracted_files/uscv19d.csv", "r") as file:
    lines = file.readlines()

# Remove header
header = lines[0].strip().split(",")
data_rows = lines[1:]

# Dictionary to hold monthly totals and counts
monthly_totals = {}  # key: month ("01", "02", etc.), value: [total_deaths, total_hospitalizations, count]

for line in data_rows:
    parts = line.strip().split(",")
    if len(parts) < 14:
        continue  # Skip rows that don't have enough columns

    date = parts[0].strip()
    if len(date) != 8:
        continue  # Skip malformed date entries

    month = date[4:6]  # Extract MM from YYYYMMDD

    # Extract deaths and hospitalizations from correct columns
    deaths = int(parts[13]) if parts[13] else 0
    hospitalizations = int(parts[5]) if parts[5] else 0

    if month not in monthly_totals:
        monthly_totals[month] = [0, 0, 0]  # deaths, hospitalizations, count

    monthly_totals[month][0] += deaths
    monthly_totals[month][1] += hospitalizations
    monthly_totals[month][2] += 1

# Print averages for each month
for month in sorted(monthly_totals):
    total_deaths, total_hosp, count = monthly_totals[month]
    avg_deaths = total_deaths / count
    avg_hosp = total_hosp / count
    print(f"Month {month}: Avg Deaths = {avg_deaths:.2f}, Avg Hospitalizations = {avg_hosp:.2f}")