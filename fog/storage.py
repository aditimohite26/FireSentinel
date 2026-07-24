from datetime import datetime


# ==========================================
# Cloud Storage Simulation
# ==========================================

mission_history = []


# ==========================================
# Store Fog Summary
# ==========================================

def store_summary(data):

    record = {

        "received_time":
            datetime.now().isoformat(),

        "data":
            data

    }


    mission_history.append(record)


    print("\n☁️ CLOUD STORAGE")

    print("==============================")

    print(
        "Stored mission summary"
    )



# ==========================================
# Retrieve History
# ==========================================

def get_history():

    return mission_history