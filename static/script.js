const sliders = [
["cgpa","cgpa_val","/10"],
["coding","coding_val","/10"],
["dsa","dsa_val","/10"],
["apt","apt_val","/100"],
["comm","comm_val","/10"]
]

sliders.forEach(s=>{
const slider=document.getElementById(s[0])
const val=document.getElementById(s[1])

slider.oninput=function(){
val.innerText=this.value+s[2]
}
})

const form=document.getElementById("predictForm")

form.addEventListener("submit", async function(e){

e.preventDefault()

const formData=new FormData(form)

const data=Object.fromEntries(formData.entries())

for(let key in data){
if(!isNaN(data[key])){
data[key]=Number(data[key])
}
}

const response=await fetch("/predict",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify(data)
})

const result=await response.json()



let output=""

if(result.prediction==="Not Placed"){
output = `
<h2>Placement Chance: ${result.placement_chance}%</h2>
<h2 style="color:red">Result: Not Placed</h2>
`
}
else{
output = `
<h2>Placement Chance: ${result.placement_chance}%</h2>
<h2 style="color:green">Expected Package: ₹ ${result.prediction} LPA</h2>
`
}

document.getElementById("result").innerHTML = output

})