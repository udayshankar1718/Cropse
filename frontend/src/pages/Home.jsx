import React from "react";
import {Link} from "react-router-dom";
import {useLanguage} from "../i18n/LanguageContext";
import ModuleCard from "../components/ModuleCard";
import VoiceAssistant from "../components/VoiceAssistant";
import PhotoPanel from "../components/PhotoPanel";

import logo from "../assets/cropse-logo.png";

export default function Home(){
 const {t,meta}=useLanguage();
 const cards=[["m1-soil.png",t.soil,"/module/soil","M1",t.soilCard],["m2-disease.png",t.disease,"/module/disease","M2",t.monitor],["m3-organic.png",t.organic,"/module/organic","M3",t.stage],["m4-chemical.png",t.chemical,"/module/chemical","M4",t.precautions]];
 const spoken=`${t.heroTitle}. ${t.heroText}. ${t.quote}.`;
 return <div className="homePage">
  <section className="heroShell"><div className="heroCopy"><div className="eyebrow"><span className="eyebrowMark"/> {t.heroKicker}</div>
   <h1>{t.heroTitle}</h1><p className="heroLead">{t.heroText}</p>
   <div className="heroActions"><Link className="primaryBtn" to="/dashboard">{t.enter}<span aria-hidden="true"> &#8599;</span></Link><a className="textAction" href="#services">{t.four}<span aria-hidden="true"> &#8595;</span></a></div>
   <div className="heroNote"><span className="statusDot"/> {t.quote}</div>
  </div>
   <div className="heroComposition" aria-label={t.soil}>
   <PhotoPanel scene="farm" label={t.farm} title={t.soil} priority/>
   <span className="heroIndex">01 &#8212; 04</span>
  </div></section>
  <section className="languageBand" aria-label={t.language}><span>{t.language}</span><div>{Object.values(meta).map(x=><span className="languagePill" key={x.name}>{x.name}</span>)}</div></section>
  <section className="section servicesSection" id="services"><div className="sectionIntro"><div><span className="kicker">CROPSE / {t.tools}</span><h2>{t.four}</h2></div><p>{t.heroText}</p></div>
   <div className="moduleGrid">{cards.map(c=><ModuleCard key={c[3]} image={c[0]} title={c[1]} path={c[2]} number={c[3]} description={c[4]}/>)}</div>
  </section>
  <section className="howSection" id="how-it-works"><div className="section howInner"><div className="howHeading"><span className="kicker">CROPSE / 03 STEPS</span><h2>{t.historyTitle}</h2><p>{t.historyText}</p><img src={logo} alt=""/></div>
   <div className="stepList"><article className="stepItem"><span>01</span><div><h3>{t.soilCard}</h3><p>{t.upload}</p></div></article><article className="stepItem"><span>02</span><div><h3>{t.crop}</h3><p>{t.target}</p></div></article><article className="stepItem"><span>03</span><div><h3>{t.results}</h3><p>{t.precautions}</p></div></article></div>
  </div></section>
  <section className="section aboutSection" id="about"><div className="aboutMark"><img src={logo} alt=""/></div><div><span className="kicker">CROPSE / {t.welcome}</span><h2>{t.quote}</h2><VoiceAssistant text={spoken}/></div></section>
  <footer className="siteFooter"><div className="footerBrand"><img src={logo} alt=""/><b>CROPSE</b><p>{t.heroText}</p></div><div className="footerLinks"><b>{t.tools}</b>{cards.map(c=><Link key={c[3]} to={c[2]}>{c[1]}</Link>)}</div><div className="footerLinks"><b>{t.farm}</b><Link to="/dashboard">{t.farm}</Link><Link to="/login">{t.login}</Link><Link to="/register">{t.register}</Link><Link to="/dashboard#history">{t.history}</Link></div><div className="footerMeta"><span>{t.language}</span><p>{Object.values(meta).map(x=>x.name).join(" &#183; ")}</p><small>Â© {new Date().getFullYear()} CROPSE</small></div></footer>
 </div>
}




