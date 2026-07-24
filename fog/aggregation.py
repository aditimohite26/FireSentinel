# ==========================================
# FOG FIREGROUND AGGREGATION
# ==========================================


def create_summary(firefighters):


    summary = {

        "total_firefighters": len(firefighters),

        "active": 0,

        "returning": 0,

        "fall_detected": 0,

        "completed": 0,

        "evacuated": 0,

        "critical": 0,

        "highest_risk": None,

        "highest_score": 0,

        "mission_status": "ACTIVE",

        "completion_percentage": 0

    }



    for firefighter_id, data in firefighters.items():


        score = data.get(
            "risk_score",
            0
        )


        status = data.get(
            "mission_status",
            "ACTIVE"
        )


        returning = data.get(
            "returning",
            False
        )



        # ---------------------------------
        # Count Mission States
        # ---------------------------------


        if status == "MISSION_COMPLETED":

            summary["completed"] += 1



        elif status == "EVACUATED":

            summary["evacuated"] += 1



        elif status == "FALL_DETECTED":

            summary["fall_detected"] += 1



        elif status == "EVACUATING":

            summary["fall_detected"] += 1



        elif status == "RETURNING" or returning:

            summary["returning"] += 1



        else:

            summary["active"] += 1




        # ---------------------------------
        # Critical Firefighters
        # ---------------------------------


        if (

            score >= 75

            and status not in [

                "MISSION_COMPLETED",
                "EVACUATED"

            ]

        ):

            summary["critical"] += 1




        # ---------------------------------
        # Highest Risk Firefighter
        # ---------------------------------


        if score > summary["highest_score"]:


            summary["highest_score"] = score

            summary["highest_risk"] = firefighter_id





    # ---------------------------------
    # Mission Completion Percentage
    # ---------------------------------


    total = summary["total_firefighters"]


    finished = (

        summary["completed"]

        +

        summary["evacuated"]

    )



    if total > 0:

        summary["completion_percentage"] = round(

            (finished / total) * 100,

            1

        )




    # ---------------------------------
    # Mission Status
    # ---------------------------------


    if finished == total:


        if summary["evacuated"] > 0:


            summary["mission_status"] = (
                "MISSION COMPLETED WITH EVACUATIONS"
            )


        else:


            summary["mission_status"] = (
                "MISSION COMPLETED"
            )



    elif summary["critical"] > 0:


        summary["mission_status"] = (
            "CRITICAL INCIDENT"
        )



    else:


        summary["mission_status"] = (
            "ACTIVE"
        )



    return summary