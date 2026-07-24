import requests


# =====================================================
# AWS API GATEWAY URL
# =====================================================

MISSION_URL = (
    "https://z6y6y135c7.execute-api.us-east-1.amazonaws.com/mission"
)


STATUS_URL = (
    "https://z6y6y135c7.execute-api.us-east-1.amazonaws.com/status"
)



# =====================================================
# SNS NOTIFICATION CONFIGURATION
# =====================================================

# This will connect to your SNS Lambda endpoint later
# Keep placeholder until SNS API is created

SNS_URL = None



# =====================================================
# SEND FIREFIGHTER STATUS
# =====================================================

def send_status(data):

    try:

        response = requests.post(

            STATUS_URL,

            json=data,

            timeout=5

        )


        print(
            "📡 STATUS SENT:",
            data.get("firefighter_id"),
            response.status_code
        )


        if response.text:

            print(
                response.text
            )


    except requests.exceptions.RequestException as e:


        print(
            "❌ STATUS CLOUD ERROR:",
            e
        )



# =====================================================
# SEND MISSION SUMMARY
# =====================================================

def send_summary(summary):

    try:

        response = requests.post(

            MISSION_URL,

            json=summary,

            timeout=5

        )


        print(
            "☁️ MISSION SUMMARY SENT:",
            response.status_code
        )


        if response.text:

            print(
                response.text
            )


    except requests.exceptions.RequestException as e:


        print(
            "❌ MISSION CLOUD ERROR:",
            e
        )



# =====================================================
# SEND FINAL MISSION NOTIFICATION
# =====================================================

def send_notification(summary):


    print("\n")
    print("=" * 60)

    print(
        "🚨 FINAL MISSION ALERT"
    )

    print("=" * 60)


    print(
        f"Mission ID : {summary.get('mission_id')}"
    )


    print(
        f"Status     : {summary.get('mission_status')}"
    )


    print(
        f"Completed  : {summary.get('completed')}"
    )


    print(
        f"Evacuated  : {summary.get('evacuated')}"
    )


    print("=" * 60)



    # ---------------------------------
    # Future AWS SNS API call
    # ---------------------------------

    if SNS_URL:


        try:

            response = requests.post(

                SNS_URL,

                json=summary,

                timeout=5

            )


            print(
                "📧 SNS Notification Sent:",
                response.status_code
            )


        except requests.exceptions.RequestException as e:


            print(
                "❌ SNS ERROR:",
                e
            )


    else:


        print(
            "⚠️ SNS endpoint not configured yet"
        )