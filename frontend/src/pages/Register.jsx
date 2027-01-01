import React,{useEffect,useState} from "react";
import {Link,useNavigate} from "react-router-dom";
import {api} from "../api";
import {useLanguage} from "../i18n/LanguageContext";
import {Auth} from "./Login";

export default function Register(){
 const {t,language}=useLanguage();const nav=useNavigate();const [f,setF]=useState({name:"",plot_number:"",password:"",language});const [error,setError]=useState("");const [loading,setLoading]=useState(false);
 useEffect(()=>setF(x=>({...x,language})),[language]);const set=(k,v)=>setF(x=>({...x,[k]:v}));
 async function submit(e){e.preventDefault();setError("");setLoading(true);try{const d=await api.register(f);localStorage.setItem("cropseToken",d.access_token);nav("/dashboard")}catch(e){setError(e.message)}finally{setLoading(false)}}
 return <Auth title={t.register} t={t}><form className="form" onSubmit={submit}><label>{t.name}<input autoComplete="name" maxLength="120" value={f.name} onChange={e=>set("name",e.target.value)} required/></label><label>{t.plot}<input autoComplete="username" maxLength="80" value={f.plot_number} onChange={e=>set("plot_number",e.target.value)} required/></label><label>{t.password}<input type="password" autoComplete="new-password" minLength="8" maxLength="72" value={f.password} onChange={e=>set("password",e.target.value)} required/></label>{error&&<div className="error" role="alert">{error}</div>}<button className="primaryBtn authSubmit" disabled={loading}>{loading?t.loading:t.register}<span aria-hidden="true"> ↗</span></button><p className="authSwitch">{t.login}? <Link to="/login">{t.login}</Link></p></form></Auth>
}
