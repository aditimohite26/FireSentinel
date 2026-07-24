import time
import requests
from datetime import datetime

from config import (
    BUILDING,
    FOG_URL,
    SENSOR_INTERVAL
)

from firefighter import Firefighter
from sensors import generate_sensor_data
from risk_engine import calculate_local_risk

from transmission import (
    should_send,
    update_send_time,
    create_packet
)


# =====================================================
# MULTIPLE FIREFIGHTERS
# =====================================================

firefighters = [

    Firefighter(
        "FF01",
        "Search Team",
        [
            "Entrance",
            "Reception",
            "Lobby",
            "Corridor A",
            "Room101"
        ]
    ),

    Firefighter(
        "FF02",
        "Rescue Team",
        [
            "Entrance",
            "Reception",
            "Lobby",
            "Corridor B",
            "Room102"
        ]
    ),

    Firefighter(
        "FF03",
        "Ventilation Team",
        [
            "Entrance",
            "Reception",
            "Lobby",
            "Corridor A",
            "Staircase",
            "Room201"
        ]
    ),

    Firefighter(
        "FF04",
        "Support Team",
        [
            "Entrance",
            "Reception",
            "Lobby"
        ]
    ),

    Firefighter(
        "FF05",
        "Rapid Intervention Team",
        [
            "Entrance",
            "Reception",
            "Corridor B"
        ]
    )

]



# =====================================================
# SORT FIREFIGHTERS
# =====================================================

def get_sorted_firefighters():

    return sorted(
        firefighters,
        key=lambda x: int(
            x.id.replace("FF", "")
        )
    )



# =====================================================
# SEND DATA TO FOG
# =====================================================

def send_to_fog(packet):

    try:

        response = requests.post(
            FOG_URL,
            json=packet,
            timeout=5
        )

        return response.status_code == 200


    except requests.exceptions.ConnectionError:

        print("❌ Fog Node Unavailable")

        return False



# =====================================================
# MAIN LOOP
# =====================================================

if __name__ == "__main__":


    print("=" * 50)
    print("🔥 Firefighter Edge Simulator Started")
    print("=" * 50)



    while True:


        for firefighter in get_sorted_firefighters():


            # Skip completed, evacuated, fall detected

            if not firefighter.is_active():

                continue



            zone = firefighter.current_zone()


            environment = BUILDING[zone]



            # ----------------------------------
            # Sensor Collection
            # ----------------------------------

            sensor_data = generate_sensor_data(
                firefighter,
                environment
            )



            # ----------------------------------
            # Local Risk Engine
            # ----------------------------------

            risk_score, status = calculate_local_risk(
                sensor_data
            )


            risk_result = {

                "risk_score": risk_score,

                "status": status

            }



            # ----------------------------------
            # Console Output
            # ----------------------------------

            print("\n" + "=" * 50)

            print(f"👨‍🚒 {firefighter.id}")

            print(f"Role      : {firefighter.role}")

            print(f"Location  : {zone}")

            print(
                f"Mission Status : {firefighter.mission_status}"
            )


            print("\nSensor Data")


            print(
                f"Heart Rate       : {sensor_data['heart_rate']}"
            )

            print(
                f"SpO₂             : {sensor_data['spo2']}"
            )

            print(
                f"Temperature      : {sensor_data['body_temperature']}"
            )

            print(
                f"CO               : {sensor_data['co']}"
            )

            print(
                f"Smoke            : {sensor_data['smoke_density']}"
            )

            print(
                f"Air Tank         : {sensor_data['air_tank']}"
            )

            print(
                f"Movement         : {sensor_data['accelerometer']}"
            )



            print("\nRisk Analysis")


            print(
                f"Risk Score : {risk_score}"
            )

            print(
                f"Status     : {status}"
            )



            # =================================================
            # FALL DETECTION
            # =================================================

            if sensor_data["accelerometer"] == "Fall Detected":


                firefighter.detect_fall()


                risk_result["status"] = "CRITICAL"

                risk_result["event"] = "FALL_DETECTED"



                print("\n🚨 Firefighter Down")

                print(
                    f"{firefighter.id} requires evacuation."
                )



            else:


                # ----------------------------------
                # Mission Movement
                # ----------------------------------

                firefighter.move()



                if firefighter.mission_status == Firefighter.MISSION_COMPLETED:


                    risk_result["event"] = (
                        "MISSION_COMPLETED"
                    )


                    print(
                        f"✅ {firefighter.id} Mission Completed"
                    )



            # ----------------------------------
            # Adaptive Transmission
            # ----------------------------------

            if should_send(
                firefighter,
                risk_result["status"]
            ):


                packet = create_packet(
                    firefighter,
                    sensor_data,
                    risk_result
                )


                packet["timestamp"] = (
                    datetime.now().isoformat()
                )


                packet["mission_status"] = (
                    firefighter.mission_status
                )


                if send_to_fog(packet):

                    print(
                        "📡 Data sent to Fog"
                    )


                    update_send_time(
                        firefighter
                    )



            else:

                print(
                    "📍 Processed locally (No transmission required)"
                )



        time.sleep(
            SENSOR_INTERVAL
        )