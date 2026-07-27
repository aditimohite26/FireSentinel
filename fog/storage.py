from datetime import datetime



mission_history = []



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


def get_history():

    return mission_history