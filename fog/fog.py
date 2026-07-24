from flask import Flask, request, jsonify
from datetime import datetime
import json

from decision_engine import analyse_firefighter
from aggregation import create_summary

from cloud_connector import (
    send_summary,
    send_status,
    send_notification
)


# =====================================================
# FLASK APP
# =====================================================

app = Flask(__name__)



# =====================================================
# FOG MEMORY
# =====================================================

# Pre-registered mission team

firefighters = {

    "FF01": {
        "firefighter_id": "FF01",
        "mission_status": "ACTIVE",
        "risk_score": 0,
        "returning": False
    },

    "FF02": {
        "firefighter_id": "FF02",
        "mission_status": "ACTIVE",
        "risk_score": 0,
        "returning": False
    },

    "FF03": {
        "firefighter_id": "FF03",
        "mission_status": "ACTIVE",
        "risk_score": 0,
        "returning": False
    },

    "FF04": {
        "firefighter_id": "FF04",
        "mission_status": "ACTIVE",
        "risk_score": 0,
        "returning": False
    },

    "FF05": {
        "firefighter_id": "FF05",
        "mission_status": "ACTIVE",
        "risk_score": 0,
        "returning": False
    }

}



# Mission tracking

MISSION_ID = (
    "MISSION_" +
    datetime.now().strftime("%Y%m%d_%H%M%S")
)


mission_completed_sent = False



# =====================================================
# SORT FIREFIGHTERS
# =====================================================

def sort_firefighters():

    global firefighters

    firefighters = dict(
        sorted(
            firefighters.items(),
            key=lambda x: int(
                x[0].replace("FF", "")
            )
        )
    )



# =====================================================
# MISSION COMPLETION CHECK
# =====================================================

def check_mission_completion(summary):

    global mission_completed_sent


    if (

        summary["mission_status"]
        in [
            "MISSION COMPLETED",
            "MISSION FAILED"
        ]

        and not mission_completed_sent

    ):


        mission_completed_sent = True


        print("\n" + "=" * 60)

        print(
            "🚨 FINAL MISSION STATUS"
        )

        print(
            summary["mission_status"]
        )

        print("=" * 60)



        send_notification(summary)



# =====================================================
# RECEIVE DATA FROM EDGE
# =====================================================

@app.route(
    "/receive",
    methods=["POST"]
)

def receive():


    data = request.json



    print("\n")

    print("=" * 60)

    print(
        "🔥 FOG NODE RECEIVED DATA"
    )

    print("=" * 60)



    print(
        json.dumps(
            data,
            indent=4
        )
    )



    # ---------------------------------
    # Fog Decision Engine
    # ---------------------------------

    decision = analyse_firefighter(data)



    firefighter_id = decision["firefighter_id"]



    # Update registered firefighter

    firefighters[firefighter_id] = decision



    sort_firefighters()



    # ---------------------------------
    # Console Sensor View
    # ---------------------------------

    print(
        "\n================ SENSOR DATA ================"
    )


    print(
        f"Firefighter ID : {firefighter_id}"
    )

    print(
        f"Location       : {decision['location']}"
    )

    print(
        f"Heart Rate     : {data.get('heart_rate')}"
    )

    print(
        f"SpO₂           : {data.get('spo2')}"
    )

    print(
        f"Temperature    : {data.get('body_temperature')}"
    )

    print(
        f"CO             : {data.get('co')}"
    )

    print(
        f"Smoke          : {data.get('smoke_density')}"
    )

    print(
        f"Air Tank       : {data.get('air_tank')}"
    )

    print(
        f"Movement       : {data.get('accelerometer')}"
    )



    # ---------------------------------
    # Fog Decision
    # ---------------------------------

    print(
        "\n================ FOG DECISION ================"
    )


    print(
        f"Risk Score     : {decision['risk_score']}"
    )


    print(
        f"Priority       : {decision['priority']}"
    )


    print(
        f"Mission Status : {decision['mission_status']}"
    )


    print(
        f"Event          : {decision['event']}"
    )



    # ---------------------------------
    # Upload Live Status
    # ---------------------------------

    send_status(decision)



    # ---------------------------------
    # Mission Summary
    # ---------------------------------

    summary = create_summary(
        firefighters
    )


    summary["mission_id"] = MISSION_ID



    print(
        "\n================ SUMMARY ================"
    )


    print(
        json.dumps(
            summary,
            indent=4
        )
    )



    send_summary(summary)



    check_mission_completion(summary)



    return jsonify(decision)



# =====================================================
# STATUS API
# =====================================================

@app.route(
    "/status",
    methods=["GET"]
)

def status():

    sort_firefighters()

    return jsonify(
        firefighters
    )



# =====================================================
# SUMMARY API
# =====================================================

@app.route(
    "/summary",
    methods=["GET"]
)

def summary():

    result = create_summary(
        firefighters
    )


    result["mission_id"] = MISSION_ID


    return jsonify(result)



# =====================================================
# START FOG NODE
# =====================================================

if __name__ == "__main__":


    print("=" * 60)

    print(
        "🚒 Fog Decision Engine Started"
    )


    print(
        f"Mission ID: {MISSION_ID}"
    )


    print("=" * 60)



    app.run(
        host="0.0.0.0",
        port=5001
    )