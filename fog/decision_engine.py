# ==========================================
# FOG DECISION ENGINE
# ==========================================


def analyse_firefighter(data):


    risk = data.get(
        "risk_score",
        0
    )


    mission_status = data.get(
        "mission_status",
        "ACTIVE"
    )


    event = data.get(
        "event",
        None
    )


    returning = data.get(
        "returning",
        False
    )


    objective_completed = data.get(
        "objective_completed",
        False
    )


    recommendations = []



    # ==================================
    # Mission Completed
    # ==================================

    if mission_status == "MISSION_COMPLETED":


        priority = "MISSION COMPLETE"


        recommendations.append(
            "Firefighter exited building safely"
        )


        recommendations.append(
            "Mission completed successfully"
        )



    # ==================================
    # Evacuated
    # ==================================

    elif mission_status == "EVACUATED":


        priority = "EVACUATED"


        recommendations.append(
            "Firefighter removed from mission"
        )


        recommendations.append(
            "Medical assessment required"
        )



    # ==================================
    # Fall Detection
    # ==================================

    elif event == "FALL_DETECTED":


        priority = "IMMEDIATE RESCUE"


        recommendations.append(
            "Firefighter fall detected"
        )


        recommendations.append(
            "Deploy rescue team immediately"
        )


        recommendations.append(
            "Remove firefighter from operation"
        )



    # ==================================
    # Returning To Exit
    # ==================================

    elif (
        mission_status == "RETURNING"
        or returning
    ):


        priority = "RETURNING"


        recommendations.append(
            "Objective completed"
        )


        recommendations.append(
            "Returning safely to exit"
        )



    # ==================================
    # High Risk
    # ==================================

    elif risk >= 75:


        priority = "IMMEDIATE RESCUE"


        recommendations.append(
            "Critical risk condition detected"
        )



    elif risk >= 50:


        priority = "CONTINUE MONITORING"


        recommendations.append(
            "Monitor firefighter closely"
        )



    else:


        priority = "NO IMMEDIATE ACTION"


        recommendations.append(
            "Firefighter condition stable"
        )



    # ==================================
    # Sensor-Based Recommendations
    # ==================================

    if (

        mission_status
        not in [
            "MISSION_COMPLETED",
            "EVACUATED"
        ]

        and not returning

    ):


        if data.get("co", 0) > 60:


            recommendations.append(
                "High carbon monoxide exposure"
            )



        if data.get("spo2", 100) < 90:


            recommendations.append(
                "Dangerously low oxygen level"
            )



        if data.get("air_tank", 100) < 30:


            recommendations.append(
                "Critical air supply"
            )



    # ==================================
    # Return Decision
    # ==================================

    return {


        "firefighter_id":
            data["firefighter_id"],


        "location":
            data["location"],


        "heart_rate":
            data.get("heart_rate"),


        "spo2":
            data.get("spo2"),


        "body_temperature":
            data.get("body_temperature"),


        "co":
            data.get("co"),


        "smoke_density":
            data.get("smoke_density"),


        "air_tank":
            data.get("air_tank"),


        "accelerometer":
            data.get("accelerometer"),


        "risk_score":
            risk,


        "priority":
            priority,


        "mission_status":
            mission_status,


        "returning":
            returning,


        "objective_completed":
            objective_completed,


        "event":
            event,


        "recommendations":
            recommendations,


        "timestamp":
            data["timestamp"]

    }