"""New resident move-in setup, a step-by-step page at /move-in.

To switch on insurance, security or movers, put the company's name in COMPANIES. An empty name hides the step.
Internet requests are also sent as a separate form, "novalink-request", holding only what NovaLink needs. Set where each
form's email goes in Netlify under Forms > Notifications. Don't put partner email addresses in this file: the repo is public.
"""
import json
from build import page, esc, PHONE, TEL

COMPANIES = {"internet": "NovaLink Communications", "insurance": "Joseph Ledo, State Farm", "security": "", "movers": ""}

# Companies the resident calls themselves. Nothing is sent to them from this page.
CALL = {"insurance": ("(813) 243-1300", "3701 W Azeele St, Tampa")}

INFO = {
    "internet": ("Internet", "Get your internet", "internet service", "I'll sort out my own internet",
                 "<p>{co} can quote Spectrum or Frontier at a discounted rate, where available at your address. Say yes and we'll send them your request. One of their sales team will get back to you the same day.</p>",
                 '<div class="field"><label for="mv-use">What do you mostly use it for? (optional)</label><select id="mv-use" name="internet_use"><option value="">Choose one</option><option>Browsing and streaming</option><option>Working from home</option><option>Gaming</option><option>A full house with lots of devices</option></select></div>'),
    "insurance": ("Insurance", "Cover your belongings", "renters insurance", "I have a policy, or I'll find my own",
                  "<p>The owner's policy doesn't cover your belongings. Check your lease for the coverage you need, and have your policy start on your move-in date.</p>",
                  ""),
    "security": ("Security", "Protect your new place", "home security", "No thanks",
                 "<p>{co} can walk you through cameras, doorbells and alarms. Ask us before anything is drilled or wired in.</p>",
                 '<div class="field"><label for="mv-sec">What are you interested in? (optional)</label><select id="mv-sec" name="security_interest"><option value="">Choose one</option><option>Video doorbell</option><option>Cameras</option><option>Alarm system</option><option>Not sure yet</option></select></div>'),
    "movers": ("Movers", "Line up your movers", "moving help", "I've got my move handled",
               "<p>{co} can quote your move. Month-end dates tend to fill up first.</p>",
               '<div class="field"><label for="mv-from">Moving from (city or ZIP)</label><input id="mv-from" name="moving_from"></div>'),
}
ON = [k for k in INFO if COMPANIES[k]]


def consent(k):
    if k in CALL:
        return f"I'll call {COMPANIES[k]}"
    return f"Yes, {COMPANIES[k]} may call, text or email me about {INFO[k][2]}. REMP may share my contact details, address and move-in date with them."


ART = {
    "internet": '<g data-lit="internet"><g class="off" fill="none" stroke="#0b2545" stroke-width="7" stroke-linecap="round"><path d="M364 135Q390 112 416 135M347 116Q390 78 433 116"/><circle cx="390" cy="153" r="5" fill="#0b2545"/><path d="M390 160V212"/></g></g>',
    "insurance": '<g data-lit="insurance"><g class="off"><path d="M88 372A52 52 0 0 1 192 372Q179 360 166 372Q153 360 140 372Q127 360 114 372Q101 360 88 372Z" fill="#ff7a59"/><path d="M140 366V440Q140 452 129 450" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g></g>',
    "security": '<g data-lit="security"><g class="off"><path d="M334 282H358V296H334Z" fill="#0b2545"/><path d="M332 292L262 440H332Z" fill="#ffc531" opacity=".4"/></g></g>',
    "movers": '<g data-lit="movers"><g class="off"><path d="M400 424H512V500H400Z" fill="#fff"/><path d="M512 448H545L566 474V500H512Z" fill="#ff7a59"/><circle cx="430" cy="502" r="14" fill="#0b2545" stroke="#c9dbe8" stroke-width="5"/><circle cx="538" cy="502" r="14" fill="#0b2545" stroke="#c9dbe8" stroke-width="5"/></g></g>',
}

CSS = """<style>
.mv{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);background:var(--white)}
.mv [hidden]{display:none!important}
.mv-scene{background:var(--harbor);position:relative}
.mv-scene svg{position:sticky;top:76px;width:100%;aspect-ratio:600/450;display:block;background:#cfe6fb;max-height:calc(100vh - 76px)}
.mv .off{opacity:0;transition:opacity .6s}.mv .on .off{opacity:1}
.mv .win{fill:#29486b;transition:fill .6s}.mv .on .win{fill:#ffc531}
.mv-main{padding:clamp(1.5rem,3vw,2.5rem) clamp(1.25rem,4vw,3.5rem) 3.5rem;max-width:780px;min-width:0}
.mv-steps{display:flex;flex-wrap:wrap;gap:4px;margin-bottom:1.75rem}
.mv-steps button{flex:1 1 auto;min-height:44px;border:0;border-bottom:5px solid var(--mist);background:none;color:var(--harbor);font:inherit;font-size:.95rem;font-weight:600;cursor:pointer}
.mv-steps button.done{border-color:var(--seagrass)}.mv-steps button[aria-current]{border-color:var(--sun)}.mv-steps button:disabled{color:var(--slate);cursor:default}
.mv h1,.mv h2{font-size:var(--step-3)}.mv h1:focus,.mv h2:focus{outline:0}
.mv input[type=checkbox],.mv input[type=radio]{width:22px;height:22px;flex:none;margin:2px 0 0;accent-color:var(--gulf);vertical-align:middle}
.mv-pick{display:flex;gap:.8rem;padding:.9rem 1rem;border:1px solid #9fb4c8;border-radius:var(--radius-l);margin-bottom:.7rem;cursor:pointer}.mv-pick:has(:checked){background:var(--shoal);border-color:var(--gulf)}
.mv-u{border-top:1px solid var(--mist);padding:1.1rem 0}.mv-u h3{margin-bottom:.3rem}.mv-u p{margin-bottom:.6rem}
.mv-row{display:flex;flex-wrap:wrap;gap:.6rem 1.2rem;align-items:center}
.mv-done{display:inline-flex;gap:.6rem;align-items:center;min-height:44px;margin-top:.4rem;font-weight:600;cursor:pointer}
.mv-nav{display:flex;gap:1rem;margin-top:1.75rem}.mv .btn{cursor:pointer}
.mv-err{color:#b3261e;font-weight:600;margin:1rem 0 0}
.mv dl{margin:0 0 1rem;display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr)}.mv dt,.mv dd{margin:0;padding:.7rem 0;border-top:1px solid var(--mist);overflow-wrap:anywhere}.mv dt{font-weight:600}
@media(max-width:760px){.mv{display:block}.mv-scene svg{position:static;max-height:none}}
</style>"""

W = lambda n, p, u, x="": ["Water", n, p, u, x]
TECO = ["Electric", "Tampa Electric (TECO)", "(888) 223-0800", "https://account.tecoenergy.com/welcome", ""]
DUKE = ["Electric", "Duke Energy", "(800) 700-8744", "https://www.duke-energy.com", ""]
WREC = ["Electric", "Withlacoochee River Electric", "(813) 979-9732", "https://wrec.net/about-wrec", ""]
GAS = ["Gas", "Peoples Gas", "(877) 832-6747", "https://www.peoplesgas.com/residential/start-service", "Only if your home has gas appliances."]
HCWATER = W("Hillsborough County Water", "(813) 307-1000", "https://hcfl.gov/WRS", "Moving in within two business days? Call instead of using the form. Some addresses use City of Tampa water.")
which = lambda u, x: u[:4] + [x]
AREAS = [
    ("tampa", "City of Tampa", [TECO, W("City of Tampa Utilities", "(813) 274-8811", "https://www.tampa.gov/city-of-tampa-utilities/start-service", "Allow up to 5 business days."), GAS]),
    ("temple", "Temple Terrace", [TECO, W("City of Temple Terrace", "(813) 506-6420", "https://www.templeterrace.com/190/Water-Sewer"), GAS]),
    ("plant", "Plant City", [TECO, W("City of Plant City", "(813) 659-4222", "https://www.plantcitygov.com/util-billing"), GAS]),
    ("hills", "Elsewhere in Hillsborough County", [TECO, HCWATER, GAS]),
    ("stpete", "St. Petersburg", [DUKE, W("City of St. Petersburg", "", "https://www.stpete.org/residents/utilities/utilities_account_setup.php", "A deposit is required."), GAS]),
    ("pinellas", "Elsewhere in Pinellas County", [DUKE, W("Pinellas County Utilities", "(727) 464-4000", "https://pinellas.gov/request-to-start-utilities-service-form/", "Some cities run their own water. Not sure? Call us."), GAS]),
    ("pasco", "Pasco County", [which(WREC, "Pasco has more than one electric company. You only need one, so call us if you're not sure which."), which(DUKE, "Covers other parts of Pasco."), which(TECO, "Covers a few parts of Pasco."),
                              W("Pasco County Utilities", "(813) 235-6012", "https://www.pascocountyfl.gov/services/utilities/index.php"), GAS]),
    ("other", "Somewhere else, or not sure", []),
]

JS = r"""<script>
(function(){
var D=__DATA__,ON=D.on,F=document.getElementById('mv-form'),N=document.getElementById('mv-nova'),$=function(i){return document.getElementById('mv-'+i)};
var S=[].slice.call(F.querySelectorAll('[data-s]')),T=['You','Utilities'].concat(ON.map(function(k){return D.label[k]}),['Finish']),LAST=T.length-1,END=T.length;
var A={};D.areas.forEach(function(a){A[a[0]]=a[2]});
var i=0,max=0,sent=false,done={},posted={},calls=[];
var fields=[].filter.call(F.elements,function(e){return e.id&&e.type!=='hidden'&&e.type!=='submit'&&e.type!=='button'});
var tick=function(e){return e.type==='radio'||e.type==='checkbox'};
function save(){try{localStorage.setItem('remp-move-in',JSON.stringify({i:i,max:max,sent:sent,done:done,calls:calls,v:fields.filter(function(e){return !sent||e.id==='mv-area'||e.id==='mv-date'}).map(function(e){return[e.id,tick(e)?e.checked:e.value]})}))}catch(e){}}
function pick(k){return F.elements[k].value}
function day(d){return d.toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric'})}
function list(){return A[$('area').value]||[]}
function key(u){return $('area').value+'|'+u[1]}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function utils(){
  $('list').innerHTML=list().map(function(u){return '<div class="mv-u"><h3>'+u[0]+': '+esc(u[1])+'</h3>'+(u[4]?'<p>'+esc(u[4])+'</p>':'')+'<div class="mv-row"><a class="btn btn-outline" target="_blank" rel="noopener" href="'+u[3]+'">Open '+esc(u[1])+'</a>'+(u[2]?'<span>or call <a href="tel:+1'+u[2].replace(/\D/g,'')+'">'+u[2]+'</a></span>':'')+'</div><label class="mv-done"><input type="checkbox" data-u="'+esc(key(u))+'"'+(done[key(u)]?' checked':'')+'> Done, or not needed</label></div>'}).join('')||'<div class="notice"><p>Call us at <a href="'+D.tel+'">'+D.phone+'</a> and we\'ll find the right providers for your address.</p></div>';
  var d=new Date($('date').value+'T12:00'),n=5,t=new Date();t.setHours(0,0,0,0);
  while(n){d.setDate(d.getDate()-1);if(d.getDay()%6)n--}
  $('by').textContent=d<t?'Your move-in is close, so call each provider today instead of using the website.':'Try to have these requested by '+day(d)+'. Some providers need 5 business days, and holidays add time.';
}
function marked(){return list().filter(function(u){return done[key(u)]}).map(function(u){return u[1]})}
function left(){return list().filter(function(u){return !done[key(u)]}).map(function(u){return u[1]})}
function summary(){
  var R=[['Name',$('name').value],['Contact',$('phone').value+', '+$('email').value],['New address',$('address').value],['Move-in',day(new Date($('date').value+'T12:00'))],['Utilities ticked off',marked().join(', ')||'None yet']].concat(ON.map(function(k){return[D.label[k],pick(k)==='yes'?D.call[k]?'You\'ll call '+D.co[k]+', '+D.call[k]:D.co[k]+' will contact you'+(k==='internet'?' the same day':''):"You're handling it"]}));
  $('sum').textContent='';R.forEach(function(r){['dt','dd'].forEach(function(t,n){var e=document.createElement(t);e.textContent=r[n];$('sum').appendChild(e)})});
}
function scene(){document.querySelectorAll('.mv [data-lit]').forEach(function(g){var k=g.getAttribute('data-lit');g.classList.toggle('on',k==='utilities'?marked().length>0:k==='end'?sent:pick(k)==='yes')})}
function draw(focus){
  if(i===1)utils();if(i===LAST)summary();if(i===END){var l=left().concat(calls);$('todo').textContent=l.length?'Still to do: '+l.join('; ')+'.':'';$('todo').hidden=!l.length}
  S.forEach(function(s,n){s.hidden=n!==i});$('err').textContent='';$('nav').hidden=$('steps').hidden=i===END;$('back').hidden=!i;
  $('next').textContent=i===LAST?'Send':i?'Next':"Let's start";
  $('steps').innerHTML=T.map(function(t,n){return '<button type="button" data-i="'+n+'"'+(n<max?' class="done"':'')+(n===i?' aria-current="step"':'')+(n>max?' disabled':'')+'>'+t+'</button>'}).join('');
  scene();save();
  if(focus){S[i].querySelector('h1,h2').focus({preventScroll:true});var y=$('main').getBoundingClientRect().top+scrollY-90;scrollTo(0,y)}
}
function bad(){
  if(i===0||i===LAST){
    var c=[['name',$('name').value.trim(),'Add your name.'],['phone',$('phone').value.replace(/\D/g,'').length>=10,'Add a 10-digit phone number.'],['email',/^\S+@\S+\.\S+$/.test($('email').value.trim()),'Add your email address.'],['address',$('address').value.trim(),'Add your new address.'],['date',$('date').value,'Add your move-in date.'],['area',$('area').value,'Choose your area so we can show the right providers.']];
    for(var n=0;n<c.length;n++)if(!c[n][1]){if(i){i=0;draw()}$(c[n][0]).focus();return c[n][2]}
  }
  var k=ON[i-2];return k&&!pick(k)?'Pick one of the two options to continue.':'';
}
function post(form){
  if(posted[form.id])return Promise.resolve();
  return fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(form)).toString()}).then(function(r){if(!r.ok)throw new Error(r.status);posted[form.id]=1});
}
F.addEventListener('submit',function(e){
  e.preventDefault();var m=bad();if(m){$('err').textContent=m;return}
  if(i<LAST){i++;max=Math.max(max,i);return draw(true)}
  F.elements.utilities_done.value=marked().join(', ')||'none yet';
  F.elements.consent_given.value=ON.filter(function(k){return pick(k)==='yes'&&!D.call[k]}).map(function(k){return D.consent[k]}).join(' | ')||'none';
  F.elements.subject.value='New move-in setup: '+$('name').value+', '+$('date').value;
  var nova=ON.indexOf('internet')>=0&&pick('internet')==='yes';
  if(nova){['name','phone','email','address'].forEach(function(k){N.elements[k].value=$(k).value});N.elements.move_in_date.value=$('date').value;N.elements.internet_use.value=$('use').value||'not given';N.elements.consent_given.value=D.consent.internet;N.elements['bot-field'].value=F.elements['bot-field'].value;N.elements.subject.value='REMP tenant needs internet: '+$('name').value+', moving in '+$('date').value}
  $('next').disabled=true;$('next').textContent='Sending…';
  (nova?post(N):Promise.resolve()).then(function(){return post(F)}).then(function(){calls=ON.filter(function(k){return D.call[k]&&pick(k)==='yes'}).map(function(k){return 'call '+D.co[k]+' at '+D.call[k]+' and mention Mark and REMP'});sent=true;i=END;draw(true)}).catch(function(){$('next').textContent='Send';$('err').textContent="That didn't send. Check your connection and try again, or call "+D.phone+'.'}).then(function(){$('next').disabled=false});
});
$('back').onclick=function(){i--;draw(true)};
$('again').onclick=function(){S.forEach(function(s,n){s.hidden=n!==1});utils();S[1].querySelector('h2').focus();$('again2').hidden=false};
$('again2').onclick=function(){$('again2').hidden=true;draw(true)};
$('steps').onclick=function(e){var b=e.target.closest('button');if(b){i=+b.getAttribute('data-i');draw(true)}};
F.addEventListener('input',function(e){var u=e.target.getAttribute('data-u');if(u)done[u]=e.target.checked;scene();save()});
try{var s=JSON.parse(localStorage.getItem('remp-move-in'));if(s&&s.v){sent=s.sent;done=s.done||{};calls=s.calls||[];i=sent?END:Math.min(s.i,LAST);max=Math.min(s.max,LAST);s.v.forEach(function(p){var e=document.getElementById(p[0]);if(e){if(tick(e))e.checked=p[1];else e.value=p[1]}})}}catch(e){}
F.hidden=false;draw();
})();
</script>"""


def step(k):
    label, title, _, no, intro, extra = INFO[k]
    note = "This is optional and doesn't affect your lease. REMP may be paid if you use this company."
    if k in CALL:
        tel, where = CALL[k]
        intro += f'<div class="notice"><p><strong>{{co}}</strong><br>{where}<br>Call <a href="tel:+1{"".join(c for c in tel if c.isdigit())}">{tel}</a> and mention Mark and Real Estate Management Partners. Have your new address and move-in date ready, and ask about car insurance too if you\'d like one quote for both.</p></div><br>'
        note = "You can use any insurance company you like. If your lease asks for proof of coverage, send it to us before you move in."
    return f"""<div data-s hidden><h2 tabindex="-1">{title}</h2>{intro.format(co=esc(COMPANIES[k]))}
<label class="mv-pick"><input type="radio" id="mv-{k}-y" name="{k}" value="yes"><span>{esc(consent(k))}</span></label>
<label class="mv-pick"><input type="radio" id="mv-{k}-n" name="{k}" value="no"><span>{esc(no)}</span></label>
<p class="fine">{note}</p>{extra}</div>"""


def move_in_page():
    data = {"on": ON, "label": {k: INFO[k][0] for k in ON}, "co": {k: COMPANIES[k] for k in ON}, "consent": {k: consent(k) for k in ON},
            "areas": AREAS, "call": {k: CALL[k][0] for k in CALL if k in ON}, "tel": TEL, "phone": PHONE}
    topics = ["utilities"] + [INFO[k][2] for k in ON]
    topics = " and ".join(topics) if len(topics) < 3 else ", ".join(topics[:-1]) + " and " + topics[-1]
    opts = "".join(f'<option value="{k}">{n}</option>' for k, n, _ in AREAS)
    body = CSS + f"""
<div class="mv"><div class="mv-scene"><svg viewBox="0 70 600 450" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A house that lights up as you finish each step">
<circle cx="470" cy="190" r="58" fill="#fff"/><path d="M0 370Q120 300 260 350T600 320V560H0Z" fill="#9fcdf3"/><path d="M0 420Q200 380 600 410V560H0Z" fill="#2bcdaa"/><path d="M0 492H600V560H0Z" fill="#0b2545"/>
<path d="M150 260H430V455H150Z" fill="#fff"/><path d="M345 260H430V455H345Z" fill="#dceaf4"/><path d="M125 265L290 145L455 265Z" fill="#0049ab"/><path d="M290 145L455 265H345Z" fill="#003a8a"/>
<g data-lit="utilities"><path class="win" d="M178 300H236V358H178Z"/><path class="win" d="M362 300H412V358H362Z"/><circle class="win" cx="290" cy="222" r="19"/><path d="M207 300V358M178 329H236M387 300V358M362 329H412" stroke="#fff" stroke-width="5"/></g>
<path d="M262 350H320V455H262Z" fill="#ff7a59"/><circle cx="310" cy="406" r="4" fill="#fff"/><path d="M250 455H332V466H250Z" fill="#c9dbe8"/>{"".join(ART[k] for k in ON)}
<g data-lit="end"><g class="off"><path d="M262 444H322V457H262Z" fill="#ffc531"/><path d="M262 441H322V446H262Z" fill="#fff"/></g></g></svg></div>
<div class="mv-main" id="mv-main"><div class="mv-steps" id="mv-steps" role="group" aria-label="Move-in steps"></div>
<noscript><p>This page needs JavaScript. Use our <a href="/welcome#setup">welcome guide</a> or call <a href="{TEL}">{PHONE}</a>.</p></noscript>
<form id="mv-form" name="move-in-steps" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate hidden>
<input type="hidden" name="form-name" value="move-in-steps"><input type="hidden" name="subject" value="New move-in setup"><input type="hidden" name="utilities_done"><input type="hidden" name="consent_given">
<p class="hp"><label>Leave this blank <input name="bot-field"></label></p>
<div data-s><h1 tabindex="-1">Welcome home. Let's get you set up.</h1><p>A few short steps to sort out your {topics}. And pizza is on us: a $15 gift card will be emailed to you upon move-in. One per household.</p>
<div class="field"><label for="mv-name">Name</label><input id="mv-name" name="name" autocomplete="name"></div>
<div class="field-row"><div class="field"><label for="mv-phone">Phone</label><input id="mv-phone" name="phone" type="tel" autocomplete="tel"></div><div class="field"><label for="mv-email">Email</label><input id="mv-email" name="email" type="email" autocomplete="email"></div></div>
<div class="field"><label for="mv-address">New address</label><input id="mv-address" name="address" autocomplete="off"></div>
<div class="field-row"><div class="field"><label for="mv-date">Move-in date</label><input id="mv-date" name="move_in_date" type="date"></div><div class="field"><label for="mv-area">Area</label><select id="mv-area" name="area"><option value="">Choose your area</option>{opts}</select></div></div>
<p class="fine">REMP may call, text or email you about your move-in.</p></div>
<div data-s hidden><h2 tabindex="-1">Start your utilities</h2><p>Your lease says which utilities go in your name. Open each provider, ask for service to begin on your move-in date, then come back and tick it off.</p>
<div class="notice"><p id="mv-by"></p></div><p style="margin-top:1rem"><strong>Have ready:</strong> your new address, move-in date, photo ID, Social Security number and a payment card, because some providers ask for a deposit. Give your Social Security number only to the provider, never on this page.</p>
<div id="mv-list"></div><button type="button" class="btn btn-outline" id="mv-again2" hidden>Back</button></div>
{"".join(step(k) for k in ON)}
<div data-s hidden><h2 tabindex="-1">Check it and send</h2><p>Use the steps above to change anything.</p><dl id="mv-sum"></dl><p class="fine">We share your details only with companies you asked to contact you. See our <a href="/privacy">privacy policy</a>.</p></div>
<div data-s hidden><h2 tabindex="-1">You're all set</h2><p>We have your details, and any company you asked to contact you will be in touch. Questions? Call <a href="{TEL}">{PHONE}</a>.</p><p class="notice" id="mv-todo"></p><button type="button" class="btn btn-outline" id="mv-again">See my utility list</button></div>
<p class="mv-err" id="mv-err" role="alert"></p><div class="mv-nav" id="mv-nav"><button type="button" class="btn btn-outline" id="mv-back">Back</button><button type="submit" class="btn btn-primary" id="mv-next">Let's start</button></div></form>
<form id="mv-nova" name="novalink-request" method="POST" data-netlify="true" netlify-honeypot="bot-field" hidden><input type="hidden" name="form-name" value="novalink-request"><input type="hidden" name="subject" value="REMP tenant needs internet"><input name="bot-field"><input name="name"><input name="phone"><input name="email"><input name="address"><input name="move_in_date"><input name="internet_use"><input name="consent_given"><input name="next_step" value="Please contact this tenant today, then email remprentals@gmail.com with the rep's name and the install date."></form>
</div></div>
""" + JS.replace("__DATA__", json.dumps(data).replace("</", "<\\/"))
    return "/move-in", page("/move-in", "Move-In Setup | Real Estate Management Partners", "Start utilities and internet at your new home, one step at a time.", body)
