import React,{useEffect,useState} from "react";
import {Link,useLocation} from "react-router-dom";
import {useLanguage} from "../i18n/LanguageContext";
import logo from "../assets/cropse-logo.png";

export default function TopBar(){
 const {language,setLanguage,t,meta}=useLanguage();const location=useLocation();const [role,setRole]=useState("");const [open,setOpen]=useState(false);
 useEffect(()=>{const token=localStorage.getItem("cropseToken");if(!token){setRole("");return;}fetch("/api/auth/me",{headers:{Authorization:`Bearer ${token}`}}).then(r=>r.ok?r.json():null).then(u=>setRole(u?.role||"")).catch(()=>setRole(""));},[location.pathname]);
 useEffect(()=>setOpen(false),[location.pathname]);
 const section=(id,label)=><a href={location.pathname==="/"?`#${id}`:`/#${id}`} onClick={()=>setOpen(false)}>{label}</a>;
 return <header className="topbar"><Link to="/" className="brand" aria-label="CROPSE home"><img src={logo} alt=""/><span><b>CROPSE</b><small>FARM KNOWLEDGE, CONNECTED</small></span></Link><nav className={`mainNav ${open?"isOpen":""}`} aria-label="Main navigation"><Link to="/">{t.home}</Link>{section("services",t.tools)}{section("how-it-works",t.four)}{section("about",t.welcome)}<Link to="/dashboard">{t.farm}</Link><Link to="/login">{t.login}</Link><Link to="/register">{t.register}</Link>{role==="admin"&&<Link to="/admin">Admin</Link>}</nav><div className="topActions"><label className="languageControl"><span className="srOnly">{t.language}</span><select value={language} onChange={e=>setLanguage(e.target.value)} aria-label={t.language}>{Object.entries(meta).map(([k,v])=><option key={k} value={k}>{v.name}</option>)}</select></label><Link className="navAction secondaryAction desktopAuth" to="/login">{t.login}</Link><Link className="navAction primaryAction desktopAuth" to="/register">{t.register}</Link><button className="menuToggle" aria-label={open?"Close navigation":"Open navigation"} aria-expanded={open} onClick={()=>setOpen(v=>!v)}><span/><span/><span/></button></div></header>
}
