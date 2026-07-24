from flask import Flask, jsonify, render_template_string
import requests


app = Flask(__name__)


# =====================================
# AWS API Gateway
# =====================================

BASE_URL = "https://z6y6y135c7.execute-api.us-east-1.amazonaws.com"

MISSION_URL = BASE_URL + "/missions"

STATUS_URL = BASE_URL + "/status"



# =====================================
# Get AWS Data
# =====================================


def get_data(url):

    try:

        response = requests.get(
            url,
            timeout=5
        )

        return response.json()


    except Exception as e:

        print("AWS ERROR:",e)

        return []




# =====================================
# Dashboard
# =====================================


@app.route("/")
def dashboard():


    html = """

<!DOCTYPE html>

<html>

<head>

<title>
Firefighter Command Dashboard
</title>


<style>


body{

font-family:Arial;
background:#111;
color:white;
padding:20px;

}


h1{

text-align:center;

}


.card{

display:inline-block;

background:#222;

padding:20px;

margin:10px;

width:180px;

border-radius:10px;

text-align:center;

}



table{

width:100%;

background:#222;

border-collapse:collapse;

margin-top:20px;

}


th,td{

padding:10px;

border:1px solid #444;

text-align:center;

}



.completed{

color:#00ff88;

font-weight:bold;

}


.evacuated{

color:red;

font-weight:bold;

}


.returning{

color:orange;

font-weight:bold;

}



.high{

color:red;

font-weight:bold;

}



</style>


</head>


<body>



<h1>
🚒 Firefighter Incident Command Dashboard
</h1>



<div class="card">
<h3>Mission Status</h3>
<h2 id="missionStatus">-</h2>
</div>



<div class="card">
<h3>Total</h3>
<h2 id="total">0</h2>
</div>


<div class="card">
<h3>Active</h3>
<h2 id="active">0</h2>
</div>


<div class="card">
<h3>Returning</h3>
<h2 id="returning">0</h2>
</div>


<div class="card">
<h3>Completed</h3>
<h2 id="completed">0</h2>
</div>


<div class="card">
<h3>Evacuated</h3>
<h2 id="evacuated">0</h2>
</div>


<div class="card">
<h3>Highest Risk</h3>
<h2 id="risk">0</h2>
</div>





<h2>
🔥 Live Firefighter Status
</h2>


<table>


<thead>

<tr>

<th>ID</th>
<th>Location</th>
<th>Status</th>
<th>Heart Rate</th>
<th>Air Tank</th>
<th>Risk</th>

</tr>


</thead>


<tbody id="table">

</tbody>


</table>





<script>


function loadDashboard(){


fetch("/data")


.then(res=>res.json())


.then(data=>{


let status=data.status;



let total=status.length;

let active=0;

let returning=0;

let completed=0;

let evacuated=0;


let highest=0;



status.forEach(f=>{


if(f.mission_status=="MISSION_COMPLETED")
{

completed++;

}


else if(f.mission_status=="EVACUATED")
{

evacuated++;

}


else if(f.mission_status=="RETURNING")
{

returning++;

}


else

{

active++;

}




if(f.risk_score>highest)

highest=f.risk_score;


});





let mission="ACTIVE";


if(completed+evacuated==total)

mission="MISSION COMPLETED";





document.getElementById(
"missionStatus"
).innerHTML=mission;



document.getElementById(
"total"
).innerHTML=total;


document.getElementById(
"active"
).innerHTML=active;


document.getElementById(
"returning"
).innerHTML=returning;


document.getElementById(
"completed"
).innerHTML=completed;


document.getElementById(
"evacuated"
).innerHTML=evacuated;


document.getElementById(
"risk"
).innerHTML=highest;





let rows="";



status.forEach(f=>{


let c="";


if(f.mission_status=="MISSION_COMPLETED")
c="completed";


if(f.mission_status=="EVACUATED")
c="evacuated";


if(f.mission_status=="RETURNING")
c="returning";



rows+=`

<tr>

<td>${f.firefighter_id}</td>

<td>${f.location}</td>

<td class="${c}">
${f.mission_status}
</td>


<td>${f.heart_rate}</td>

<td>${f.air_tank}</td>

<td class="high">
${f.risk_score}
</td>


</tr>

`;


});



document.getElementById(
"table"
).innerHTML=rows;



});


}



loadDashboard();


setInterval(
loadDashboard,
3000
);



</script>



</body>

</html>

"""


    return render_template_string(html)





# =====================================
# Backend API
# =====================================


@app.route("/data")
def data():


    return jsonify({

        "status": get_data(STATUS_URL),

        "missions": get_data(MISSION_URL)

    })





if __name__=="__main__":


    print("==============================")
    print("📊 Cloud Dashboard Started")
    print("==============================")


    app.run(
        host="0.0.0.0",
        port=8080
    )