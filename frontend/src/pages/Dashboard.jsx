import {useState} from "react"
import axios from "axios"

const API="https://vamshireddypp-navagraha-api.hf.space"
const ERA_COLORS={"Stone Age":"#888780","Roman Era":"#D85A30","Industrial":"#378ADD","Digital":"#7F77DD","Space Age":"#1D9E75"}

export default function Dashboard({profile}){
  const [counts,setCounts]=useState({bikes:0,buses:0,trains:0})
  const [oracle,setOracle]=useState(null)
  const [loading,setLoading]=useState(false)
  const era=profile.starting_era
  const ec=ERA_COLORS[era]||"#1D9E75"

  async function consultOracle(){
    setLoading(true)
    try{
      const r=await axios.post(`${API}/api/oracle/predict`,{
        player_id:profile.player_name,era,
        bikes:counts.bikes,buses:counts.buses,trains:counts.trains,
        nakshatra:profile.nakshatra.name,lord:profile.lord,oracle_bias:profile.oracle_bias
      })
      setOracle(r.data)
    }catch(e){console.error(e)}
    setLoading(false)
  }

  const card={background:"#12121a",border:"0.5px solid #2a2a3a",borderRadius:"12px",padding:"1rem",marginBottom:"12px"}

  return(
    <div style={{minHeight:"100vh",background:"#0a0a0f",padding:"1.5rem",maxWidth:"500px",margin:"0 auto"}}>
      <div style={{display:"flex",alignItems:"center",justifyContent:"space-between",marginBottom:"1.5rem"}}>
        <div>
          <div style={{fontSize:"11px",letterSpacing:".2em",color:"#5DCAA5"}}>N A V A G R A H A</div>
          <div style={{fontSize:"17px",fontWeight:"500",color:"#e8e6f0",marginTop:"2px"}}>{profile.player_name}'s civilization</div>
        </div>
        <div style={{padding:"4px 12px",borderRadius:"20px",fontSize:"11px",fontWeight:"500",background:ec+"22",border:`0.5px solid ${ec}`,color:ec}}>{era}</div>
      </div>

      <div style={card}>
        <div style={{fontSize:"10px",color:"#555",letterSpacing:".08em",marginBottom:"8px"}}>COSMIC ORIGIN</div>
        <div style={{fontSize:"14px",color:"#e8e6f0",marginBottom:"6px"}}>{profile.cosmic_origin}</div>
        <div style={{fontSize:"12px",color:"#666",lineHeight:"1.6",marginBottom:"10px"}}>{profile.cosmic_message}</div>
        <div style={{display:"flex",gap:"6px",flexWrap:"wrap"}}>
          {[profile.nakshatra.name,`${profile.lord} lord`,`Pada ${profile.nakshatra.pada}`,profile.nakshatra.confidence+" confidence"].map(t=>(
            <span key={t} style={{fontSize:"10px",padding:"2px 8px",borderRadius:"20px",background:"#1a1a2a",color:"#888",border:"0.5px solid #2a2a3a"}}>{t}</span>
          ))}
        </div>
      </div>

      <div style={card}>
        <div style={{fontSize:"10px",color:"#555",letterSpacing:".08em",marginBottom:"12px"}}>TRAFFIC SPAWNER</div>
        {[{k:"bikes",label:"Bike",size:"1 KB",c:"#378ADD"},{k:"buses",label:"Bus",size:"50 MB",c:"#EF9F27"},{k:"trains",label:"Train",size:"1 GB",c:"#E24B4A"}].map(v=>(
          <div key={v.k} style={{display:"flex",alignItems:"center",gap:"8px",marginBottom:"10px"}}>
            <span style={{fontSize:"12px",color:v.c,width:"40px",fontWeight:"500"}}>{v.label}</span>
            <span style={{fontSize:"10px",color:"#555",width:"40px"}}>{v.size}</span>
            <div style={{flex:1,height:"4px",background:"#1a1a2a",borderRadius:"2px"}}>
              <div style={{width:`${Math.min(counts[v.k]*5,100)}%`,height:"100%",background:v.c,borderRadius:"2px",transition:"width .3s"}}/>
            </div>
            <span style={{fontSize:"11px",color:"#555",width:"24px",textAlign:"right"}}>×{counts[v.k]}</span>
            <button onClick={()=>setCounts(c=>({...c,[v.k]:c[v.k]+1}))} style={{padding:"3px 10px",borderRadius:"6px",fontSize:"12px",background:"#1a1a2a",border:`0.5px solid ${v.c}40`,color:v.c,cursor:"pointer"}}>+</button>
          </div>
        ))}
        <button onClick={consultOracle} disabled={loading} style={{width:"100%",padding:"9px",background:loading?"#1a1a2a":"#1D9E7522",border:"0.5px solid #1D9E75",color:loading?"#555":"#5DCAA5",borderRadius:"8px",fontSize:"13px",fontWeight:"500",cursor:"pointer",marginTop:"4px"}}>
          {loading?"The cosmos is speaking...":"Consult the Oracle →"}
        </button>
      </div>

      {oracle&&(
        <div style={{...card,border:`0.5px solid ${oracle.verdict==="evolve"?"#1D9E75":oracle.verdict==="collapse"?"#E24B4A":"#EF9F27"}`}}>
          <div style={{fontSize:"10px",color:"#555",letterSpacing:".08em",marginBottom:"6px"}}>ORACLE SPEAKS</div>
          <div style={{fontSize:"16px",fontWeight:"500",marginBottom:"6px",color:oracle.verdict==="evolve"?"#5DCAA5":oracle.verdict==="collapse"?"#E24B4A":"#EF9F27"}}>{oracle.verdict.toUpperCase()}</div>
          <div style={{fontSize:"13px",color:"#aaa",lineHeight:"1.6",marginBottom:"10px"}}>{oracle.message}</div>
          <div style={{padding:"10px",background:"#0a0a0f",borderRadius:"8px",borderLeft:"2px solid #2a2a3a"}}>
            <div style={{fontSize:"10px",color:"#444",marginBottom:"3px"}}>{oracle.deity} says</div>
            <div style={{fontSize:"12px",color:"#777",fontStyle:"italic"}}>"{oracle.oracle_voice}"</div>
          </div>
        </div>
      )}
    </div>
  )
}
