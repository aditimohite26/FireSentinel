from flask import Flask, request, jsonify

from storage import (
    store_summary,
    get_history
)


from datetime import datetime


app = Flask(__name__)



# ==========================================
# Receive Fog Data
# ==========================================

@app.route(
    "/cloud",
    methods=["POST"]
)

def receive_cloud():


    data = request.json



    print("\n================================")

    print("☁️ CLOUD RECEIVED DATA")

    print("================================")


    print(data)



    store_summary(
        data
    )


    return jsonify({

        "status":
            "stored",

        "cloud_received_time":
            datetime.now().isoformat()

    })





# ==========================================
# View Mission History
# ==========================================

@app.route(
    "/history",
    methods=["GET"]
)

def history():

    return jsonify(

        get_history()

    )





# ==========================================
# Start Cloud Service
# ==========================================

if __name__ == "__main__":


    print("==============================")

    print(
        "☁️ Cloud Storage Service Started"
    )

    print("==============================")


    app.run(

        host="0.0.0.0",

        port=8000

    )