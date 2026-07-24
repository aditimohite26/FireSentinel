# ==========================================
# FOG NODE CONFIGURATION
# ==========================================

FOG_URL = "http://127.0.0.1:5001/receive"


# ==========================================
# SENSOR COLLECTION INTERVAL (SECONDS)
# ==========================================

SENSOR_INTERVAL = 5


# ==========================================
# BUILDING ENVIRONMENT
# Each location has different hazard levels
# ==========================================

BUILDING = {

    "Entrance": {
        "co": 2,
        "smoke": 5
    },

    "Reception": {
        "co": 8,
        "smoke": 10
    },

    "Lobby": {
        "co": 15,
        "smoke": 20
    },

    "Corridor A": {
        "co": 35,
        "smoke": 45
    },

    "Corridor B": {
        "co": 25,
        "smoke": 35
    },

    "Room101": {
        "co": 75,
        "smoke": 90
    },

    "Room102": {
        "co": 50,
        "smoke": 60
    },

    "Staircase": {
        "co": 20,
        "smoke": 30
    },

    "Room201": {
        "co": 85,
        "smoke": 95
    }

}