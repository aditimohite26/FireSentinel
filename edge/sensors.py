import random


# =====================================================
# SENSOR SIMULATOR
# =====================================================

def generate_sensor_data(firefighter, environment):

    co = environment["co"]
    smoke = environment["smoke"]

    # ---------------------------------
    # Heart Rate
    # Increases with hazard level
    # ---------------------------------

    heart_rate = random.randint(
        90 + co,
        120 + co
    )

    # ---------------------------------
    # SpO2
    # Decreases as smoke increases
    # ---------------------------------

    spo2 = random.randint(
        max(85, 100 - smoke // 5),
        100
    )

    # ---------------------------------
    # Body Temperature
    # ---------------------------------

    body_temperature = round(
        random.uniform(
            36.5 + (co / 50),
            38.5 + (co / 40)
        ),
        1
    )

    # ---------------------------------
    # Air Tank
    # ---------------------------------

    air_tank = random.randint(
        20,
        100
    )

    # ---------------------------------
    # Movement
    # ---------------------------------

    if firefighter.condition == "INJURED":

        movement = "Fall Detected"

    else:

        movement = random.choices(

            [
                "Normal Movement",
                "Fast Movement",
                "Fall Detected"
            ],

            weights=[
                70,
                20,
                10
            ]

        )[0]

        if movement == "Fall Detected":
            firefighter.condition = "INJURED"

    # ---------------------------------
    # Return Sensor Packet
    # ---------------------------------

    return {

        "firefighter_id": firefighter.id,

        "role": firefighter.role,

        "location": firefighter.current_zone(),

        "heart_rate": heart_rate,

        "spo2": spo2,

        "body_temperature": body_temperature,

        "air_tank": air_tank,

        "co": co,

        "smoke_density": smoke,

        "accelerometer": movement,

        "condition": firefighter.condition,

        "mission_status": firefighter.mission_status

    }