import React,{useState} from "react";
import {Link,useNavigate} from "react-router-dom";
import {api} from "../api";
import {useLanguage} from "../i18n/LanguageContext";
import logo from "../assets/cropse-logo.png";

export default function Login(){
 const {t}=useLanguage();const nav=useNavigate();const [plot,setPlot]=useState("");const [password,setPassword]=useState("");const [error,setError]=useState("");const [loading,setLoading]=useState(false);
 async function submit(e){e.preventDefault();setError("");setLoading(true);try{const d=await api.login({plot_number:plot,password});localStorage.setItem("cropseToken",d.access_token);nav("/dashboard")}catch(e){setError(e.message)}finally{setLoading(false)}}
 return <Auth title={t.login} t={t}><form className="form" onSubmit={submit}><label>{t.plot}<input autoComplete="username" maxLength="80" value={plot} onChange={e=>setPlot(e.target.value)} required/></label><label>{t.password}<input type="password" autoComplete="current-password" value={password} onChange={e=>setPassword(e.target.value)} required/></label>{error&&<div className="error" role="alert">{error}</div>}<button className="primaryBtn authSubmit" disabled={loading}>{loading?t.loading:t.login}<span aria-hidden="true"> ↗</span></button><p className="authSwitch">{t.register}? <Link to="/register">{t.register}</Link></p></form></Auth>
}
export function Auth({title,children,t}){return <div className="authPage"><section className="authStory"><img src={logo} alt=""/><span className="kicker">CROPSE / {t.farm}</span><h1>{t.heroTitle}</h1><p>{t.heroText}</p><div className="authStoryNote">{t.quote}</div></section><section className="authCard"><div className="authCardHead"><span className="kicker">CROPSE / {t.welcome}</span><h2>{title}</h2></div>{children}</section></div>}
