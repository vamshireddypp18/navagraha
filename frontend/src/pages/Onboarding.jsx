import { useState } from "react"
import axios from "axios"

const API = "http://localhost:8000"
const CITIES = {
  "Hyderabad":{lat:17.385,lng:78.4867},
  "Mumbai":{lat:19.076,lng:72.8777},
  "Delhi":{lat:28.6139,lng:77.209},
  "Bangalore":{lat:12.9716,lng:77.5946},
  "Ashburn":{lat:39.0438,lng:-77.4874},
  "New York":{lat:40.7128,lng:-74.006},
  "Chicago":{lat:41.8781,lng:-87.6298},
  "Houston":{lat:29.7604,lng:-95.3698},
  "London":{lat:51.5074,lng:-0.1278},
  "Toronto":{lat:43.6532,lng:-79.3832},
}

export default function Onboarding({onComplete}){
  const [form,setForm]=useState({name:"",dob:"",tob:"12:00",city:"Hyderabad"})
  const [loading,setLoading]=useState(false)
  const [error,setError]=useState("")
  const [phase,setPhase]=useState(0)
  const phases=["Mapping the ancient sky...","Tracing your cosmic origin...","Calculating your destiny arc...","The stars are aligning..."]

  async function submit(){
    if(!form.name||!form.dob){setError("Please fill your name and date of birth.");return}
    setLoading(true);setError("")
    const coords=CITIES[form.city]||{lat:17.385,lng:78.4867}
    const iv=setInterval(()=>setPhase(p=>(p+1)%4),700)
    try{
      const res=await axios.post(`${API}/api/player/destiny`,{
        name:form.name,dob:form.dob,tob:form.tob,
        city:form.city,lat:coords.lat,lng:coords.lng
      })
      clearInterval(iv);onComplete(res.data)
    }catch(e){
      clearInterval(iv);setError("Backend not reachable. Is it running on port 8000?")
    }
    setLoading(false)
  }

  const inp={width:"100%",padding:"10px 14px",background:"#0a0a0f",border:"0.5px solid #2a2a3a",borderRadius:"8px",color:"#e8e6f0",fontSize:"14px"}

  return(
    <div style={{minHeight:"100vh",display:"flex",flexDirection:"column",alignItems:"center",justifyContent:"center",padding:"2rem",background:"#0a0a0f"}}>
      <div style={{textAlign:"center",marginBottom:"2rem"}}>
        <div style={{fontSize:"12px",letterSpacing:".2em",color:"#5DCAA5",marginBottom:"10px"}}>N A V A G R A H A</div>
        <h1 style={{fontSize:"26px",fontWeight:"500",color:"#e8e6f0",marginBottom:"8px"}}>Guide humanity to the stars</h1>
        <p style={{fontSize:"13px",color:"#666",maxWidth:"340px",lineHeight:"1.7"}}>From the first eclipse to the last frontier — every civilization begins with an origin. Tell us yours.</p>
      </div>
      <div style={{background:"#12121a",border:"0.5px solid #2a2a3a",borderRadius:"16px",padding:"2rem",width:"100%",maxWidth:"380px",display:"flex",flexDirection:"column",gap:"14px"}}>
        <div>
          <div style={{fontSize:"10px",color:"#555",letterSpacing:".08em",marginBottom:"5px"}}>YOUR NAME</div>
          <input style={inp} placeholder="Enter your name" value={form.name} onChange={e=>setForm({...form,name:e.target.value})}/>
        </div>
        <div>
          <div style={{fontSize:"10px",color:"#555",letterSpacing:".08em",marginBottom:"5px"}}>DATE OF BIRTH</div>
          <input style={inp} type="date" value={form.dob} onChange={e=>setForm({...form,dob:e.target.value})}/>
        </div>
        <div>
          <div style={{fontSize:"10px",color:"#555",letterSpacing:".08em",marginBottom:"5px"}}>TIME OF BIRTH <span style={{color:"#333"}}>(approximate)</span></div>
          <input style={inp} type="time" value={form.tob} onChange={e=>setForm({...form,tob:e.target.value})}/>
        </div>
        <div>
          <div style={{fontSize:"10px",color:"#555",letterSpacing:".08em",marginBottom:"5px"}}>BIRTH CITY</div>
          <select style={inp} value={form.city} onChange={e=>setForm({...form,city:e.target.value})}>
            {Object.keys(CITIES).map(c=><option key={c}>{c}</option>)}
          </select>
        </div>
        {error&&<div style={{fontSize:"12px",color:"#E24B4A",textAlign:"center"}}>{error}</div>}
        <button onClick={submit} disabled={loading} style={{padding:"11px",background:loading?"#1a1a2a":"#1D9E75",color:loading?"#555":"#fff",borderRadius:"8px",fontSize:"13px",fontWeight:"500",border:"none",cursor:"pointer",marginTop:"4px"}}>
          {loading?phases[phase]:"Reveal my cosmic origin →"}
        </button>
      </div>
      <div style={{fontSize:"11px",color:"#2a2a3a",marginTop:"1.5rem"}}>Your journey is written in the stars.</div>
    </div>
  )
}
