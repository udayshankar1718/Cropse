import React from "react";
import {Link} from "react-router-dom";
import {useLanguage} from "../i18n/LanguageContext";
import soilImage from "../assets/m1-soil.png";
import diseaseImage from "../assets/m2-disease.png";
import organicImage from "../assets/m3-organic.png";
import chemicalImage from "../assets/m4-chemical.png";

const images={"m1-soil.png":soilImage,"m2-disease.png":diseaseImage,"m3-organic.png":organicImage,"m4-chemical.png":chemicalImage};
export default function ModuleCard({image,title,path,number,description}){
 const {t}=useLanguage();
 const src=images[image]||soilImage;
 return <Link to={path} className={`moduleCard moduleCard--${number.toLowerCase()}`}>
  <div className="moduleCardTop"><span className="moduleNumber">{number}</span><span className="cardArrow" aria-hidden="true">↗</span></div>
  <div className="moduleArt"><img src={src} alt="" loading="lazy"/></div>
  <div className="moduleText"><h3>{title}</h3>{description&&<p>{description}</p>}<span className="textLink">{t.analyze} <span aria-hidden="true">→</span></span></div>
 </Link>
}
