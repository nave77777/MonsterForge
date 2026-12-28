const $ = (id) => document.getElementById(id);
const r = window.MF_RELEASE;

// [file in img/, English name, Hebrew name]
const PARTS = [
  ['mf_arm_076', 'Kraken Arm', 'זרוע קראקן'],
  ['mf_head_113', 'Vampire Count Head', 'ראש הרוזן הערפד'],
  ['mf_fin_062', 'Bonsai Garden Crest', 'רעמת גן בונסאי'],
  ['mf_body_072', 'Chimera Body', 'גוף כימרה'],
  ['mf_spike_060', 'Tomato Pin Cushion', 'כרית סיכות עגבנייה'],
  ['mf_wing_062', 'Pirate Flag Wing', 'כנף דגל פיראטים'],
  ['mf_leg_075', 'Grandfather Clock Leg', 'רגל שעון סבא'],
  ['mf_ear_072', 'Tentacle Curl Ear', 'אוזן זרוע תמנון'],
  ['mf_armor_082', 'Log Stump Pauldron', 'כתפיית גזע עץ'],
  ['mf_tail_083', 'Chimera Serpent Goat Tail', 'זנב כימרה'],
  ['mf_eyes_001', 'Dragon Slit Eye', 'עין דרקון'],
  ['mf_horn_010', 'Coral Horn', 'קרן אלמוג'],
  ['mf_mouth_004', 'Shark Maw', 'לוע כריש'],
  ['mf_special_048', 'Twin Jet Thrusters', 'מנועי סילון'],
  ['mf_eyes_034', 'Hypnotic Eye', 'עין מהפנטת'],
  ['mf_horn_019', 'Toadstool Horn', 'קרן פטרייה'],
  ['mf_arm_021', 'Branchwood Arm', 'זרוע עץ'],
  ['mf_special_056', 'Lightning Coil', 'סליל ברקים'],
  ['mf_eyes_018', 'Stalk Bouquet', 'עיניים על גבעולים'],
  ['mf_fin_004', 'Lionfish Rays', 'סנפיר זהרון'],
  ['mf_mouth_020', 'Vertical Maw', 'לוע אנכי'],
  ['mf_special_047', 'Beanie Propeller', 'כובע מדחף'],
  ['mf_head_041', 'Elephant Head', 'ראש פיל'],
  ['mf_body_036', 'Walking Hut Body', 'גוף בקתה'],
  ['mf_arm_032', 'Excavator Arm', 'זרוע מחפר'],
  ['mf_wing_036', 'Stained Glass Wing', 'כנף ויטראז׳'],
  ['mf_leg_050', 'Geta Sandal Leg', 'רגל בסנדל גטה'],
  ['mf_special_082', 'Napping Cat', 'חתול מנמנם'],
  ['mf_spike_032', 'Crayon Spikes', 'קוצי צבעי שעווה'],
  ['mf_armor_052', 'Deep Diver Helmet', 'קסדת צולל'],
];

const https = (u) => (/^https:\/\//.test(u) ? u : '');
if (https(r.download)) {
  $('download').href = r.download;
  $('download').hidden = false;
  $('soon').hidden = true;
}
if (https(r.source)) {
  $('source').href = r.source;
  $('source').hidden = $('sourceStep').hidden = false;
}
if (r.sha256) {
  $('cmd').textContent = `Get-FileHash .\\MonsterForge-Setup-${r.version}.exe -Algorithm SHA256`;
  $('hash').textContent = r.sha256;
  $('hashStep').hidden = false;
}

const texts = [...document.querySelectorAll('[data-he]')].map((el) => ({ el, en: el.innerHTML, he: el.dataset.he }));
const shot = document.querySelector('.shot');
const altEn = shot.alt;

function show(lang) {
  const he = lang === 'he';
  document.documentElement.lang = lang;
  document.documentElement.dir = he ? 'rtl' : 'ltr';
  for (const t of texts) t.el.innerHTML = he ? t.he : t.en;
  shot.alt = he ? shot.dataset.heAlt : altEn;
  $('lang').textContent = he ? 'English' : 'עברית';
  $('lang').lang = he ? 'en' : 'he';
  $('version').textContent = `${he ? 'גרסה' : 'Version'} ${r.version}${r.sizeMB ? `, \u2066${r.sizeMB} MB\u2069` : ''}.`;
  $('grid').replaceChildren(
    ...PARTS.map(([id, en, heb]) => {
      const f = document.createElement('figure');
      const img = Object.assign(new Image(), { src: `img/${id}.jpg`, alt: '', loading: 'lazy', width: 450, height: 450 });
      const c = document.createElement('figcaption');
      c.textContent = he ? heb : en;
      f.append(img, c);
      return f;
    }),
  );
}
$('lang').onclick = () => {
  const next = document.documentElement.lang === 'he' ? 'en' : 'he';
  history.replaceState(null, '', next === 'he' ? '?lang=he' : location.pathname);
  show(next);
};
// GitHub Pages can't send anti-framing headers, so a page that puts this one in a frame gets nothing to click.
if (window.top !== window.self) document.body.replaceChildren();
// English for everyone; Hebrew only through the button or ?lang=he.
show(new URLSearchParams(location.search).get('lang') === 'he' ? 'he' : 'en');
