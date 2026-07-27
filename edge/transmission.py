from datetime import datetime

TRANSMISSION_INTERVALS = {

    "SAFE": 10,

    "WARNING": 5,

    "CRITICAL": 1

}


def should_send(firefighter, status):

    interval = TRANSMISSION_INTERVALS.get(status, 5)

    elapsed = (
        datetime.now() - firefighter.last_sent
    ).total_seconds()

    return elapsed >= interval



def update_send_time(firefighter):

    firefighter.last_sent = datetime.now()



def create_packet(firefighter, sensor_data, risk_result):

    packet = {

        "firefighter_id": firefighter.id,

        "role": firefighter.role,

        "mission_status": firefighter.mission_status,

        "condition": firefighter.condition,

        **sensor_data,

        **risk_result

    }

    return packet