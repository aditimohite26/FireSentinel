from datetime import datetime

# =====================================================
# Adaptive Transmission Intervals (seconds)
# =====================================================

TRANSMISSION_INTERVALS = {

    "SAFE": 10,

    "WARNING": 5,

    "CRITICAL": 1

}


# =====================================================
# Decide Whether to Send Data
# =====================================================

def should_send(firefighter, status):

    interval = TRANSMISSION_INTERVALS.get(status, 5)

    elapsed = (
        datetime.now() - firefighter.last_sent
    ).total_seconds()

    return elapsed >= interval


# =====================================================
# Update Last Transmission Time
# =====================================================

def update_send_time(firefighter):

    firefighter.last_sent = datetime.now()


# =====================================================
# Create Packet Sent to Fog
# =====================================================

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