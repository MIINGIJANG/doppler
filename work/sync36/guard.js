// Live presentation only. No scenario position participates in direction selection.
function presentDrive(reading,geo){
  const out=driveReading(reading,geo)
  if(!out?.detected||out.limited)return out
  const index=out.displayDir
  if(index==null || !out.dir || !(out.dir[index]>=.60))
    return {...out,displayDir:null,unresolved:true}
  return out
}
