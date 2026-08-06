async function analyze(){

const payload={
league:document.getElementById("league").value,
season:document.getElementById("season").value,
home_team:document.getElementById("home").value,
away_team:document.getElementById("away").value,
match_date:document.getElementById("date").value
};

const response=await fetch("/analyze",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify(payload)
});

const data=await response.json();

document.getElementById("result").textContent=
JSON.stringify(data,null,2);

}
