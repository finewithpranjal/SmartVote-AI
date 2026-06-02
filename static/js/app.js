// ---- Bilingual translation system ----
const translations = {
  en: {
    brand:"Smart Voting Portal", nav_register:"Register", nav_vote:"Vote", nav_admin:"Admin",
    hero_title:"Secure Smart Voting System", hero_sub:"Vote with confidence — verified by your face.",
    cta_start:"Start Voting", step1:"Register", step2:"Select Party", step3:"Face Verification", step4:"Vote Success",
    reg_title:"Voter Registration", reg_help:"Enter your Aadhaar and EPIC number to begin.",
    lbl_aadhaar:"Enter Aadhaar Number", lbl_epic:"EPIC Number (Voter ID)", lbl_email:"Email (optional)",
    btn_register:"Register & Continue",
    vote_title:"Cast Your Vote", vote_help:"Select a party, then verify your face to submit your vote.",
    btn_verify:"Verify Face & Vote", opening_cam:"Opening webcam…",
    success_title:"Vote Successfully Submitted", back_home:"Back to Home",
    err_title:"Something went wrong", btn_rereg:"Re-Register Face",
    admin_title:"Admin Dashboard", stat_users:"Registered users", stat_votes:"Total votes", stat_turnout:"Turnout",
    party_results:"Party-wise results", recent_voters:"Recent voters", th_party:"Party", th_when:"Registered",
    footer:"Prototype for academic demonstration only. © Smart Voting Portal",
  },
  hi: {
    brand:"स्मार्ट वोटिंग पोर्टल", nav_register:"पंजीकरण", nav_vote:"मतदान", nav_admin:"एडमिन",
    hero_title:"सुरक्षित स्मार्ट मतदान प्रणाली", hero_sub:"अपने चेहरे से सत्यापित होकर विश्वास के साथ मतदान करें।",
    cta_start:"मतदान शुरू करें", step1:"पंजीकरण करें", step2:"पार्टी चुनें", step3:"चेहरा सत्यापन", step4:"मतदान सफल",
    reg_title:"मतदाता पंजीकरण", reg_help:"शुरू करने के लिए अपना आधार और EPIC नंबर दर्ज करें।",
    lbl_aadhaar:"आधार नंबर दर्ज करें", lbl_epic:"EPIC नंबर (मतदाता पहचान)", lbl_email:"ईमेल (वैकल्पिक)",
    btn_register:"पंजीकरण करें और जारी रखें",
    vote_title:"अपना वोट डालें", vote_help:"पार्टी चुनें, फिर चेहरा सत्यापित कर वोट जमा करें।",
    btn_verify:"चेहरा सत्यापित करें और वोट जमा करें", opening_cam:"वेबकैम खुल रहा है…",
    success_title:"वोट सफलतापूर्वक जमा हुआ", back_home:"मुख्य पृष्ठ पर लौटें",
    err_title:"कुछ गलत हो गया", btn_rereg:"चेहरा पुनः पंजीकृत करें",
    admin_title:"एडमिन डैशबोर्ड", stat_users:"पंजीकृत उपयोगकर्ता", stat_votes:"कुल वोट", stat_turnout:"मतदान प्रतिशत",
    party_results:"पार्टी-वार परिणाम", recent_voters:"हाल के मतदाता", th_party:"पार्टी", th_when:"पंजीकरण",
    footer:"केवल शैक्षणिक प्रदर्शन हेतु प्रोटोटाइप। © स्मार्ट वोटिंग पोर्टल",
  }
};

function applyLang(lang){
  document.querySelectorAll("[data-i18n]").forEach(el=>{
    const k = el.dataset.i18n;
    if(translations[lang] && translations[lang][k]) el.textContent = translations[lang][k];
  });
  localStorage.setItem("lang", lang);
  const btn = document.getElementById("lang-toggle");
  if(btn) btn.textContent = lang === "en" ? "हिन्दी" : "English";
}
const saved = localStorage.getItem("lang") || "en";
document.addEventListener("DOMContentLoaded",()=>{
  applyLang(saved);
  const btn = document.getElementById("lang-toggle");
  if(btn) btn.addEventListener("click",()=>applyLang(localStorage.getItem("lang")==="en"?"hi":"en"));

  const form = document.getElementById("vote-form");
  if(form){
    form.addEventListener("submit",()=>{
      document.getElementById("spinner").classList.remove("d-none");
      document.getElementById("vote-btn").disabled = true;
    });
  }
});
