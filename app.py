import time
import random


# =====================================================
# BUILDING ENVIRONMENT SIMULATION
# =====================================================

building = {

    "Entrance": {
        "co": 2,
        "smoke": 5,
        "hazard": "Safe"
    },

    "Lobby": {
        "co": 10,
        "smoke": 20,
        "hazard": "Low"
    },

    "Corridor A": {
        "co": 30,
        "smoke": 50,
        "hazard": "Medium"
    },

    "Room 101": {
        "co": 70,
        "smoke": 90,
        "hazard": "Critical"
    }
}


# =====================================================
# FIREFIGHTER CLASS
# =====================================================

class Firefighter:

    def __init__(self, firefighter_id, path):

        self.id = firefighter_id
        self.path = path
        self.position = 0


    def current_zone(self):

        return self.path[self.position]


    def move(self):

        if self.position < len(self.path)-1:
            self.position += 1



# =====================================================
# SENSOR SIMULATOR (EDGE DEVICE)
# =====================================================

def generate_sensor_data(zone, environment):


    # Heart rate increases with CO exposure
    heart_rate = random.randint(
        90 + environment["co"],
        120 + environment["co"]
    )


    # SpO2 decreases when smoke increases
    spo2 = random.randint(
        max(85, 100 - environment["smoke"] // 5),
        100
    )


    # Air tank consumption simulation
    air_tank = random.randint(
        20,
        100
    )


    # CO sensor
    co_exposure = environment["co"]


    # Location sensor
    location = zone


    # Accelerometer simulation
    movement = random.choice(
        [
            "Normal Movement",
            "Fast Movement",
            "Fall Detected"
        ]
    )


    return {

        "heart_rate": heart_rate,

        "spo2": spo2,

        "air_tank": air_tank,

        "co": co_exposure,

        "location": location,

        "accelerometer": movement

    }



# =====================================================
# EDGE LOCAL RISK ENGINE
# =====================================================

def calculate_local_risk(sensor_data):


    risk_score = 0


    # Heart rate contribution
    if sensor_data["heart_rate"] > 160:
        risk_score += 25

    elif sensor_data["heart_rate"] > 130:
        risk_score += 15



    # Oxygen contribution
    if sensor_data["spo2"] < 90:
        risk_score += 30

    elif sensor_data["spo2"] < 95:
        risk_score += 15



    # Air tank contribution
    if sensor_data["air_tank"] < 30:
        risk_score += 25

    elif sensor_data["air_tank"] < 50:
        risk_score += 15



    # CO contribution
    if sensor_data["co"] > 60:
        risk_score += 30

    elif sensor_data["co"] > 30:
        risk_score += 15



    # Fall detection
    if sensor_data["accelerometer"] == "Fall Detected":

        risk_score += 40



    # Maximum score
    if risk_score > 100:
        risk_score = 100



    # Classification

    if risk_score >= 75:

        status = "CRITICAL"

    elif risk_score >= 50:

        status = "WARNING"

    else:

        status = "SAFE"



    return risk_score, status




# =====================================================
# CREATE FIREFIGHTER
# =====================================================

firefighter1 = Firefighter(

    "FF01",

    [
        "Entrance",
        "Lobby",
        "Corridor A",
        "Room 101"
    ]

)



# =====================================================
# MAIN SIMULATION LOOP
# =====================================================


while True:


    zone = firefighter1.current_zone()


    environment = building[zone]


    # Edge collects sensor data

    sensors = generate_sensor_data(

        zone,

        environment

    )


    # Edge calculates local risk

    risk, status = calculate_local_risk(

        sensors

    )



    print("\n================================")

    print("FIREFIGHTER:", firefighter1.id)

    print("LOCATION:", zone)


    print("\nSENSOR DATA")

    for sensor, value in sensors.items():

        print(
            sensor,
            ":",
            value
        )


    print("\nEDGE RISK ENGINE")

    print(
        "Risk Score:",
        risk,
        "/100"
    )

    print(
        "Status:",
        status
    )


    firefighter1.move()


    time.sleep(5)