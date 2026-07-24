# =====================================================
# EDGE LOCAL RISK ENGINE
# =====================================================

def calculate_local_risk(sensor_data):

    risk_score = 0

    # ---------------------------------
    # Heart Rate
    # ---------------------------------

    if sensor_data["heart_rate"] > 160:
        risk_score += 20

    elif sensor_data["heart_rate"] > 140:
        risk_score += 10

    # ---------------------------------
    # Oxygen Saturation
    # ---------------------------------

    if sensor_data["spo2"] < 90:
        risk_score += 25

    elif sensor_data["spo2"] < 95:
        risk_score += 10

    # ---------------------------------
    # Body Temperature
    # ---------------------------------

    if sensor_data["body_temperature"] > 39:
        risk_score += 15

    elif sensor_data["body_temperature"] > 38:
        risk_score += 10

    # ---------------------------------
    # Air Tank
    # ---------------------------------

    if sensor_data["air_tank"] < 20:
        risk_score += 25

    elif sensor_data["air_tank"] < 40:
        risk_score += 15

    # ---------------------------------
    # CO Exposure
    # ---------------------------------

    if sensor_data["co"] > 70:
        risk_score += 20

    elif sensor_data["co"] > 40:
        risk_score += 10

    # ---------------------------------
    # Smoke Density
    # ---------------------------------

    if sensor_data["smoke_density"] > 80:
        risk_score += 15

    elif sensor_data["smoke_density"] > 50:
        risk_score += 10

    # ---------------------------------
    # Fall Detection
    # ---------------------------------

    if sensor_data["accelerometer"] == "Fall Detected":
        risk_score += 40

    # ---------------------------------
    # Existing Injury
    # ---------------------------------

    if sensor_data["condition"] == "INJURED":
        risk_score += 20

    # ---------------------------------
    # Limit Maximum Score
    # ---------------------------------

    risk_score = min(risk_score, 100)

    # ---------------------------------
    # Risk Classification
    # ---------------------------------

    if risk_score >= 70:
        status = "CRITICAL"

    elif risk_score >= 40:
        status = "WARNING"

    else:
        status = "SAFE"

    return risk_score, status