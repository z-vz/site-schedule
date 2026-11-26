"""Build the GitHub Pages test site (index.html) from site-schedule.html.

The test site has no server, so jobs are saved in each browser only.
It adds a test banner with "Load sample jobs" and "Clear all".
Run from the repo root:  python3 tools/build_pages.py
"""
import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "site-schedule.html").read_text()
version = json.loads((root / "version.json").read_text())["version"]

def R(a, b):
    global src
    assert src.count(a) == 1, a[:60]
    src = src.replace(a, b)

# test banner at the top of the page
R('<div class="wrap">', f'''<div class="wrap">
  <div class="testbar" role="note"><b>Test {version}</b><span class="tm">Saved on this device only. Never touches the live app.</span>
    <span class="tb"><button type="button" id="loadSample">Load sample jobs</button><button type="button" id="clearAll">Clear all</button></span></div>''')

R('.status{font-size:12px;color:var(--muted)}', '''.status{font-size:12px;color:var(--muted)}
.testbar{display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px;background:color-mix(in srgb,var(--c3) 16%,var(--panel));border:1px dashed var(--c3);border-radius:6px;padding:6px 10px;font-size:12px;color:var(--ink)}
.testbar .tb{display:flex;gap:6px;margin-left:auto}
.testbar button{padding:3px 8px;font-size:12px}
@media (max-width:640px){.testbar{padding:4px 8px;font-size:11px}.testbar .tm{display:none}}''')

# sample jobs, dated around today so they always show up
R('// data\n', '''// test site: sample jobs built around today's date
// sample people: staff, subbies and a piece of equipment
const SAMPLE_PEOPLE=[
  {id:"s_ben",name:"Ben",ini:"B",color:"#C2531B",type:"staff"},
  {id:"s_liam",name:"Liam",ini:"L",color:"#2F7A5E",type:"staff"},
  {id:"s_josh",name:"Josh",ini:"J",color:"#8A4F9E",type:"staff"},
  {id:"s_mike",name:"Mike · tiler",ini:"MT",color:"#2C6E8F",type:"sub"},
  {id:"s_dave",name:"Dave · sparky",ini:"DS",color:"#B0791A",type:"sub"},
  {id:"s_kate",name:"Kate · plumber",ini:"KP",color:"#B5453A",type:"sub"},
  {id:"s_bob",name:"Bobcat hire",ini:"BC",color:"#5B6770",type:"equip"}
];
function sampleJobs(){
  const m=mondayOf(TODAY),w=(wk,day)=>addDays(m,wk*7+day);
  const V=(a,b,label,who,status)=>({start:a,end:b,label:label||"",status:status||"booked",...(who?{who}:{})});
  const E=(d,label,status)=>({date:d,label,status:status||"booked"});
  const J=(id,ref,title,color,o)=>({id:"smp_"+id,ref:ref?"E-repair "+ref:"",title,color,client:"",notes:"",address:"",contactName:"",contactPhone:"",events:[],...o});
  return [
    J("kit","455","Kitchen renovation","c2",{tags:["tg_kitch","tg_build"],client:"Harbour Builders",address:"12 Example St, Paddington QLD",contactName:"Sarah Mills",contactPhone:"0400 000 101",crew:["p_me","s_ben"],
      notes:"Full kitchen. Carcasses, then doors and fit-off after benchtops. Side gate access; keep the dog in.",
      visits:[V(w(-1,0),w(-1,4),"Demo & frame",["p_me","s_ben","s_josh"],"done"),V(w(0,0),w(0,2),"Carcasses"),V(w(1,2),w(1,4),"Doors & fit-off",["s_ben"])],
      events:[E(w(-1,4),"Cabinets delivered","done"),E(w(0,4),"Benchtop template"),E(w(1,1),"Benchtops installed","tentative")]}),
    J("deck","456","Deck & stairs","c1",{tags:["tg_out"],client:"Tom Nguyen",address:"8 Sample Rd, Ashgrove QLD",contactName:"Tom Nguyen",contactPhone:"0400 000 102",crew:["s_liam"],
      notes:"Merbau deck 6 x 4 m, stairs to yard. Footings need council inspection before framing.",
      visits:[V(w(0,1),w(0,2),"Footings",["s_liam","s_josh","s_bob"]),V(w(0,3),w(1,1),"Frame & deck",["s_liam","s_ben"]),V(w(1,2),w(1,2),"Stairs & balustrade",["s_liam"],"tentative")],
      events:[E(w(0,0),"Timber delivery"),E(w(0,2),"Council footing inspection","tentative")]}),
    J("bath","457","Bathroom reno – carpentry","c4",{tags:["tg_reno"],client:"Priya Shah",address:"21 Test Ave, Bardon QLD",contactName:"Priya Shah",contactPhone:"0400 000 103",crew:["p_me"],
      notes:"Strip out, reframe wet wall, sheet. Tiler and plumber follow. Vanity install last.",
      visits:[V(w(0,3),w(0,4),"Strip & reframe",["p_me","s_josh"]),V(w(1,0),w(1,0),"Plumbing rough-in",["s_kate"]),V(w(1,1),w(1,3),"Waterproof & tile",["s_mike"]),V(w(2,2),w(2,2),"Vanity & fit-off",["p_me"])],
      events:[E(w(1,0),"Tiles delivered"),E(w(2,1),"Vanity delivered","tentative")]}),
    J("perg","458","Pergola","c3",{tags:["tg_out"],client:"Greg & Lena Ford",address:"5 Demo Ln, Red Hill QLD",contactName:"Lena Ford",contactPhone:"0400 000 104",crew:["s_liam","s_josh"],
      notes:"Flat roof pergola with polycarb. Sparky to add fan and lights.",
      visits:[V(w(2,0),w(2,3),"Build",["s_liam","s_josh"]),V(w(2,4),w(2,4),"Fan & lights",["s_dave"])],events:[E(w(1,4),"Posts & beams delivered")]}),
    J("ward","459","Built-in wardrobes","c5",{tags:["tg_build"],client:"Harbour Builders",address:"40 Sample Pde, Kelvin Grove QLD",contactName:"Site super – Rob",contactPhone:"0400 000 105",crew:["s_ben"],
      notes:"3 bedrooms, laminate carcasses with mirror sliders.",
      visits:[V(w(1,0),w(1,1),"Install",["s_ben"]),V(w(3,0),w(3,0),"Mirror doors",[],"booked")],events:[E(w(2,4),"Mirror doors due","tentative")]}),
    J("fence","460","Boundary fence","c6",{tags:["tg_out"],client:"Body corporate",address:"77 Test St, Newmarket QLD",contactName:"Strata manager",contactPhone:"0400 000 106",crew:["s_josh"],
      notes:"30 m hardwood paling fence. Bobcat for old fence removal.",
      visits:[V(w(1,3),w(1,4),"Remove old fence",["s_josh","s_bob"]),V(w(2,0),w(2,2),"New fence",["s_josh","s_ben"])]}),
    J("ins","461","Insurance repair – water damage","c2",{tags:["tg_ins"],client:"Insurer (claim 12345)",address:"9 Example Ct, The Gap QLD",contactName:"Mrs Lee",contactPhone:"0400 000 107",crew:["p_me"],
      notes:"Replace swollen skirting and two door jambs. Photos before and after for the insurer.",
      visits:[V(w(0,4),w(0,4),"Make safe",["p_me"]),V(w(3,1),w(3,2),"Repairs",["p_me","s_ben"],"tentative")],events:[E(w(2,0),"Assessor visit","tentative")]}),
    J("stair","462","Stair replacement","c1",{tags:["tg_build"],client:"Harbour Builders",address:"15 Sample St, Paddington QLD",contactName:"Rob",contactPhone:"0400 000 105",crew:["p_me","s_liam"],
      notes:"Spotted gum treads, painted stringers. Templates first.",
      visits:[V(w(3,2),w(3,4),"Install",["p_me","s_liam"]),V(w(4,0),w(4,0),"Handrail",["s_liam"])],events:[E(w(3,1),"Stair kit delivered")]}),
    J("laun","463","Laundry cabinets","c3",{tags:["tg_kitch"],client:"Dan Wu",address:"3 Example Rd, Ashgrove QLD",contactName:"Dan Wu",contactPhone:"0400 000 108",crew:["s_ben"],
      notes:"Flat-pack laundry, Dan supplying benchtop.",
      visits:[V(w(2,3),w(2,4),"Install",["s_ben"]),V(w(2,4),w(2,4),"Splashback",["s_mike"])]}),
    J("deckq","464","Deck quote – Smith","c4",{tags:["tg_out"],client:"J. Smith",address:"60 Test Rd, Bardon QLD",contactName:"Jo Smith",contactPhone:"0400 000 109",
      notes:"Quote sent. Waiting on approval.",visits:[V(w(4,1),w(4,4),"Deck build",["s_liam","s_josh"],"tentative")]}),
    J("def","465","Defects – townhouses","c5",{client:"Harbour Builders",address:"Lots 1–4, 2 Sample St, Enoggera QLD",contactName:"Rob",contactPhone:"0400 000 105",
      notes:"Defect list from handover. Doors sticking, two cupboard hinges.",visits:[V(w(1,4),w(1,4),"Defects",[])]}),
    J("old","450","Front door replacement","c2",{client:"Ann Cole",address:"1 Old St, Red Hill QLD",contactName:"Ann Cole",contactPhone:"0400 000 110",archived:true,archivedAt:addDays(TODAY,-20),
      notes:"Finished and paid.",visits:[V(w(-4,1),w(-4,2),"Install",["p_me"],"done")]})
  ];
}
$("#loadSample").onclick=()=>{
  SAMPLE_PEOPLE.forEach(sp=>{const ex=pById(sp.id);if(ex)Object.assign(ex,sp);else people.push({...sp})});
  // sample leave (stored on the person, not as a job)
  {const m=mondayOf(TODAY),w=(wk,day)=>addDays(m,wk*7+day),L={s_ben:[{id:"sl1",start:w(4,0),end:w(4,4),type:"leave",note:"Bali"}],s_liam:[{id:"sl2",start:w(1,4),end:w(1,4),type:"rdo",note:""}],s_josh:[{id:"sl3",start:w(0,2),end:w(0,2),type:"sick",note:"Dentist"}]};
   Object.entries(L).forEach(([id,l])=>{const p=pById(id);if(p)p.leave=l})}
  if(owner().id==="p_me"&&owner().name==="Me"){owner().name="Zac";owner().ini="Z"}people=normPeople(people);savePeople();
  [{id:"tg_kitch",name:"Kitchens & joinery",color:"#2C6E8F"},{id:"tg_out",name:"Decks & outdoor",color:"#2F7A5E"},{id:"tg_reno",name:"Bathroom renos",color:"#8A4F9E"},{id:"tg_ins",name:"Insurance / make-safe",color:"#B5453A"},{id:"tg_build",name:"Builder work",color:"#B0791A"}]
    .forEach(t=>{if(!settings.tags.some(x=>x.id===t.id))settings.tags.push(t)});saveSettings();
  if(!settings.prefix||settings.prefix==="E-repair "){settings=normSettings({...settings,prefix:"E-repair ",next:Math.max(settings.next,466)});saveSettings()}
  // replace any earlier sample jobs with the current set
  jobs=jobs.filter(j=>!/^s[0-9]+$/.test(j.id)&&!String(j.id).startsWith("smp_"));sampleJobs().forEach(j=>jobs.push(norm(j)));
  ls.set("ss.jobs",jobs);render();scrollToToday();setStatus("Sample jobs loaded: "+sampleJobs().length+" jobs, "+(SAMPLE_PEOPLE.length+1)+" people")};
let clearArmed=false;
$("#clearAll").onclick=e=>{if(!clearArmed){clearArmed=true;e.target.textContent="Tap again to clear";setTimeout(()=>{clearArmed=false;e.target.textContent="Clear all"},3000);return}
  jobs=[];ls.set("ss.jobs",jobs);people=normPeople([]);savePeople();settings=normSettings(null);saveSettings();hidden.clear();ls.set("ss.hidden",[]);render();clearArmed=false;e.target.textContent="Clear all";setStatus("All test jobs cleared")};

// data
''')

head = f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#1F2A26">
<meta name="robots" content="noindex">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Schedule">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<link rel="icon" href="icons/icon-180.png">
<style>html{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}[hidden]{{display:none!important}}</style>
'''
style_end = src.index("</style>") + len("</style>")
page = head + src[:style_end].replace("<title>Site Schedule</title>", f"<title>Site Schedule {version} (test)</title>") + "\n</head>\n<body>\n" + src[style_end:] + "\n</body>\n</html>\n"
(root / "index.html").write_text(page)
manifest = {"name": f"Site Schedule {version} (test)", "short_name": "Schedule test", "id": "./", "start_url": "./", "scope": "./",
            "display": "standalone", "background_color": "#F1F2EE", "theme_color": "#1F2A26",
            "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                      {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
                      {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
(root / "manifest.webmanifest").write_text(json.dumps(manifest, indent=1))
(root / "sw.js").write_text((root / "tools" / "sw.js").read_text())
print("index.html", len(page), "bytes, version", version)

# Preview copy for Claude (not committed): same page without the document wrapper,
# published as a private Claude artifact so changes can be checked before pushing.
preview = src.replace("<title>Site Schedule</title>", f"<title>Site Schedule Preview</title>", 1)
preview = preview.replace(f"<b>Test {version}</b>", f"<b>Preview {version}</b>", 1)
(root / "preview").mkdir(exist_ok=True)
(root / "preview" / "preview.html").write_text(preview)
print("preview/preview.html", len(preview), "bytes")
