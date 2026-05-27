import json
import math

# Load JSON data
with open("base_case.json", "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]

report = {}

# Initialize report
for agent_data in agents:

    agent_id = agent_data["id"]

    report[agent_id] = {
        "packages_delivered": 0,
        "total_distance": 0
    }

# Distance function
def calculate_distance(p1, p2):

    return math.sqrt(
        (p1[0] - p2[0]) ** 2 +
        (p1[1] - p2[1]) ** 2
    )

# Process packages
for package in packages:

    warehouse_id = package["warehouse_id"]

    warehouse_location = None

    # Find warehouse location
    for warehouse in warehouses:

        if warehouse["id"] == warehouse_id:

            warehouse_location = warehouse["location"]
            break

    nearest_agent = None
    min_distance = float("inf")

    # Find nearest agent
    for agent_data in agents:

        agent_id = agent_data["id"]
        agent_location = agent_data["location"]

        distance = calculate_distance(
            agent_location,
            warehouse_location
        )

        if distance < min_distance:

            min_distance = distance
            nearest_agent = agent_id

    # Delivery distance
    destination = package["destination"]

    delivery_distance = calculate_distance(
        warehouse_location,
        destination
    )

    total_distance = min_distance + delivery_distance

    report[nearest_agent]["packages_delivered"] += 1

    report[nearest_agent]["total_distance"] += round(
        total_distance,
        2
    )

# Calculate efficiency
best_agent = None
best_efficiency = 0

for agent in report:

    packages_delivered = report[agent]["packages_delivered"]

    total_distance = report[agent]["total_distance"]

    if total_distance > 0:

        efficiency = (
            packages_delivered /
            total_distance
        ) * 100

    else:

        efficiency = 0

    report[agent]["efficiency"] = round(
        efficiency,
        2
    )

    if efficiency > best_efficiency:

        best_efficiency = efficiency
        best_agent = agent

# Add best agent
report["best_agent"] = best_agent

# Save report
with open("report.json", "w") as outfile:

    json.dump(report, outfile, indent=4)

print("Report generated successfully!")