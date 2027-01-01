import React,{useEffect,useState} from "react";
import {Routes,Route,Navigate} from "react-router-dom";
import TopBar from "./components/TopBar";
import Home from "./pages/Home";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import ModulePage from "./pages/ModulePage";
import Admin from "./pages/Admin";
import {api} from "./api";

export default function App(){
 const [ready,setReady]=useState(false);
 useEffect(()=>{let active=true;const open=localStorage.getItem("cropseToken")?api.me():api.guestSession();open.catch(()=>api.guestSession()).catch(()=>{}).finally(()=>{if(active)setReady(true)});return()=>{active=false}},[]);
 if(!ready)return <div className="sessionStarting" role="status">Opening CROPSE…</div>;
 return <><TopBar/><main><Routes>
  <Route path="/" element={<Home/>}/><Route path="/login" element={<Login/>}/><Route path="/register" element={<Register/>}/>
  <Route path="/dashboard" element={<Dashboard/>}/><Route path="/module/:type" element={<ModulePage/>}/>
  <Route path="/admin" element={<Admin/>}/>
  <Route path="*" element={<Navigate to="/"/>}/>
 </Routes></main></>
}
