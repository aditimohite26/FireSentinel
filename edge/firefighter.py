from datetime import datetime


class Firefighter:

    
    ACTIVE = "ACTIVE"
    RETURNING = "RETURNING"
    MISSION_COMPLETED = "MISSION_COMPLETED"

    FALL_DETECTED = "FALL_DETECTED"
    EVACUATING = "EVACUATING"
    EVACUATED = "EVACUATED"


    def __init__(self, firefighter_id, role, path):

        self.id = firefighter_id
        self.role = role

        self.forward_path = path

        
        self.return_path = list(
            reversed(path[:-1])
        )

       
        self.path = self.forward_path

       
        self.position = 0


        self.returning = False
        self.objective_completed = False


        self.mission_status = self.ACTIVE


        self.condition = "NORMAL"


        self.event = None


        
        self.last_sent = datetime.min




    def current_zone(self):

        return self.path[self.position]



    def move(self):


      
        if self.mission_status in [
            self.MISSION_COMPLETED,
            self.EVACUATED
        ]:
            return




        if not self.returning:


            if self.position < len(self.path)-1:

                self.position += 1
                return



            # Objective reached

            self.objective_completed = True


            print(
                f"🎯 {self.id} reached objective."
            )


            print(
                f"↩️ {self.id} returning to exit."
            )


            self.returning = True

            self.mission_status = self.RETURNING


            self.path = self.return_path

            self.position = 0


            return




        if self.position < len(self.path)-1:

            self.position += 1
            return



        # Successfully exited

        print(
            f"✅ {self.id} exited building safely."
        )


        self.complete_mission()




    def complete_mission(self):

        self.mission_status = self.MISSION_COMPLETED

        self.event = "MISSION_COMPLETED"

        self.condition = "SAFE"




    def detect_fall(self):

        print(
            f"⚠️ {self.id} fall detected."
        )


        self.mission_status = self.FALL_DETECTED

        self.event = "FALL_DETECTED"

        self.condition = "INJURED"




    def start_evacuation(self):

        print(
            f"🚨 {self.id} evacuation started."
        )


        self.mission_status = self.EVACUATING

        self.event = "EVACUATION_STARTED"




    def evacuate(self):

        print(
            f"🚑 {self.id} evacuated."
        )


        self.mission_status = self.EVACUATED

        self.event = "EVACUATION_COMPLETED"

        self.condition = "INJURED"



    def is_active(self):

        return self.mission_status in [

            self.ACTIVE,
            self.RETURNING,
            self.FALL_DETECTED,
            self.EVACUATING

        ]



    def is_completed(self):

        return self.mission_status == self.MISSION_COMPLETED



    def is_evacuated(self):

        return self.mission_status == self.EVACUATED



    def __str__(self):

        return (

            f"{self.id} | "
            f"{self.role} | "
            f"Zone: {self.current_zone()} | "
            f"Status: {self.mission_status}"

        )