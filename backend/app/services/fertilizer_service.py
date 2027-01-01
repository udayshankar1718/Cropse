import csv
import json
import re
from functools import lru_cache
from pathlib import Path
GFR_PATH=Path(__file__).resolve().parents[3]/"datasets"/"validated"/"fertilizer"/"district_gfr_ap_ts_2026.csv"
GFR_SOURCE="https://iiss.res.in/downloads/2026/GFR_Rice_Wheat_maize_Sugarcane.pdf"
ORGANIC_EXAMPLES=json.loads((Path(__file__).resolve().parents[1]/"data"/"organic_input_examples.json").read_text(encoding="utf-8"))
PRODUCT_COMPOSITION={
 "organic":[
  {"name":"Well-decomposed farmyard manure (FYM)","nutrients":"N 0.5%, P2O5 0.2%, K2O 0.5% (average)","range":"Material composition varies with feed, bedding, moisture and storage. Use batch analysis when available.","basis":"TNAU sugarcane nutrient guidance","source_url":"https://www.agritech.tnau.ac.in/expert_system/sugar/nutrientmanagement.html"},
  {"name":"Bulky FYM / compost (general reference)","nutrients":"N 0.5-1.0%, P2O5 0.2-0.5%, K2O 0.5-1.0%","range":"Published general reference range. Actual material can fall outside it. Ask for analysis of the supplied batch.","basis":"TNAU-hosted soil science reference","source_url":"https://agritech.tnau.ac.in/agriculture/pdf/Fundamental%20of%20Soil%20Sci%20by%20ISSS-1.pdf"},
  {"name":"Green manure biomass","nutrients":"Daincha about 0.62% N; sunhemp about 0.75% N, 0.12% P2O5, 0.51% K2O","range":"Plant material composition varies by growth stage and dry matter.","basis":"TNAU sugarcane nutrient guidance","source_url":"https://www.agritech.tnau.ac.in/expert_system/sugar/nutrientmanagement.html"}],
 "chemical":[
  {"name":"Urea","nutrients":"46% N","range":"Read guaranteed analysis on the bag. Standard grade reference.","basis":"Fertiliser Control Order specification","source_url":"https://odishaagrilicense.nic.in/public/actsRules/Fertiliser_Control_Order_1985.pdf"},
  {"name":"DAP","nutrients":"18% N, 46% P2O5, 0% K2O (18-46-0)","range":"Read guaranteed analysis on the bag. Fortified grades can differ.","basis":"FCO standard grade reference","source_url":"https://odishaagrilicense.nic.in/public/actsRules/Fertiliser_Control_Order_1985.pdf"},
  {"name":"MOP","nutrients":"0% N, 0% P2O5, 60% K2O (0-0-60)","range":"Read guaranteed analysis on the bag.","basis":"FCO standard grade reference","source_url":"https://odishaagrilicense.nic.in/public/actsRules/Fertiliser_Control_Order_1985.pdf"},
  {"name":"SSP","nutrients":"16% P2O5 reference grade, with calcium and sulphur","range":"Check label guaranteed P2O5, sulphur and calcium because grades vary.","basis":"FCO fertilizer specification reference","source_url":"https://odishaagrilicense.nic.in/public/actsRules/Fertiliser_Control_Order_1985.pdf"}]
}
ACRE_TO_HA=0.40468564224

def _norm(value):
    return re.sub(r"[^a-z0-9]+","",str(value).casefold())

@lru_cache(maxsize=1)
def _gfr_rows():
    if not GFR_PATH.is_file(): return ()
    with GFR_PATH.open("r",encoding="utf-8-sig",newline="") as file:
        return tuple(row for row in csv.DictReader(file)
                     if str(row.get("is_synthetic","")).strip().casefold() not in {"true","1","yes"}
                     and row.get("source_url") and row.get("source_basis"))

def fertilizer_catalog():
    rows=_gfr_rows()
    return {"states":sorted({r["state"] for r in rows}),
            "districts":{state:sorted({r["district"] for r in rows if r["state"]==state}) for state in sorted({r["state"] for r in rows})},
            "crops":["Rice","Maize","Sugarcane"],"crops_by_state":{"Andhra Pradesh":["Rice","Maize"],"Telangana":["Rice","Maize"],"Tamil Nadu":["Rice","Maize","Sugarcane"]},"seasons":["Kharif","Rabi"],"source_url":GFR_SOURCE,
            "product_composition":PRODUCT_COMPOSITION,"organic_input_examples":ORGANIC_EXAMPLES}

def district_nutrient_plan(state,district,crop,season,area_acres,fym_applied_t_ha=0):
    rows=_gfr_rows()
    if not rows: return {"status":"dataset_unavailable","recommendations":[],"warnings":["District-level ICAR recommendation data is missing from this installation."]}
    state_key=_norm(state);district_key=_norm(district)
    aliases={"andhrapradesh":"andhrapradesh","telangana":"telangana"}
    state_key=aliases.get(state_key,state_key)
    row=next((r for r in rows if _norm(r["state"])==state_key and _norm(r["district"])==district_key),None)
    if row is None:
        return {"status":"location_not_supported","recommendations":[],"available_locations":fertilizer_catalog()["districts"],"warnings":["No district match. Select a district exactly as listed; the service does not substitute another district."]}
    crop_key=_norm(crop);season_key=_norm(season)
    if crop_key in {"rice","paddy"}:
        if row["state"]=="Tamil Nadu" and season_key=="rabi": prefix="rice_rabi";season_note="Source column: Tamil Nadu Rice-Rabi."
        else: prefix="rice";season_note="Source rice recommendation."
        crop_name="Rice"
    elif crop_key in {"maize","corn"}:
        if season_key not in {"kharif","rabi"}:
            return {"status":"season_required","recommendations":[],"warnings":["Choose Kharif or Rabi. The district recommendation differs by maize season."]}
        prefix=f"{season_key}_maize";crop_name="Maize";season_note=f"Source column: {season.title()} maize."
    elif crop_key=="sugarcane":
        prefix="sugarcane";crop_name="Sugarcane";season_note="Source column: district sugarcane."
    else:
        return {"status":"crop_not_supported","recommendations":[],"supported_crops":fertilizer_catalog()["crops_by_state"].get(row["state"],[]),"warnings":["No source-backed rate is available for this crop and location. No substitute rate is used."]}
    keys=[f"{prefix}_n_kg_ha",f"{prefix}_p2o5_kg_ha",f"{prefix}_k2o_kg_ha"]
    if any(row.get(column) in (None,"") for column in keys):
        return {"status":"source_value_unavailable","recommendations":[],"warnings":[f"The source does not publish a {crop_name} value for this district and season. No substitute rate was used."],"state":row["state"],"district":row["district"]}
    values={"N":float(row[keys[0]]),"P2O5":float(row[keys[1]]),"K2O":float(row[keys[2]])}
    offsets={"N":0.0,"P2O5":0.0,"K2O":0.0}
    organic_note=None
    if abs(float(fym_applied_t_ha)-5.0)<1e-6:
        if row["state"]=="Andhra Pradesh" and crop_name=="Rice":
            offsets={"N":24.0,"P2O5":8.0,"K2O":7.0}
            organic_note="The source states that 5 t/ha FYM can reduce chemical nutrients by these amounts for Andhra Pradesh rice."
        elif row["state"]=="Telangana" and crop_name=="Maize":
            offsets={"N":25.0,"P2O5":5.0,"K2O":20.0}
            organic_note="The source states that 5 t/ha FYM can reduce chemical nutrients by these amounts for Telangana maize."
        elif row["state"]=="Tamil Nadu" and crop_name=="Maize":
            offsets={"N":25.0,"P2O5":8.0,"K2O":20.0}
            organic_note="The source states that 5 t/ha FYM can reduce chemical nutrients by these amounts for Tamil Nadu maize."
        elif row["state"]=="Tamil Nadu" and crop_name=="Sugarcane":
            offsets={"N":25.0,"P2O5":13.0,"K2O":25.0}
            organic_note="The source states that 5 t/ha FYM can reduce chemical nutrients by these amounts for Tamil Nadu sugarcane."
    adjusted={k:max(0.0,v-offsets[k]) for k,v in values.items()}
    area_ha=float(area_acres)*ACRE_TO_HA
    recommendations=[{"nutrient":k,"source_rate_kg_per_ha":v,"source_rate_kg_per_acre":round(v*ACRE_TO_HA,2),
                      "fym_offset_kg_per_ha":offsets[k],"adjusted_nutrient_target_kg_per_ha":adjusted[k],
                      "estimated_total_nutrient_kg_for_entered_area":round(adjusted[k]*area_ha,2),
                      "unit_convention":"N, P2O5 and K2O nutrients; not fertilizer product mass"} for k,v in values.items()]
    dap=adjusted["P2O5"]/0.46
    dap_n=dap*0.18
    remaining_n=adjusted["N"]-dap_n
    products=[]
    if remaining_n>=-0.01:
        urea=max(0,remaining_n)/0.46
        mop=adjusted["K2O"]/0.60
        products=[{"product":"DAP (18-46-0)","kg_per_ha":round(dap,1),"estimated_total_kg":round(dap*area_ha,1),"nutrient_note":f"Supplies about {round(dap_n,1)} kg N and {round(adjusted['P2O5'],1)} kg P2O5/ha"},{"product":"Urea (46% N)","kg_per_ha":round(urea,1),"estimated_total_kg":round(urea*area_ha,1),"nutrient_note":f"Supplies the remaining {round(max(0,remaining_n),1)} kg N/ha"},{"product":"MOP (60% K2O)","kg_per_ha":round(mop,1),"estimated_total_kg":round(mop*area_ha,1),"nutrient_note":f"Supplies about {round(adjusted['K2O'],1)} kg K2O/ha"}]
    organic_example={"status":"source_supported_fym_credit","fym_rate_t_ha":5,"estimated_total_tonnes":round(5*area_ha,2),"nutrient_credit_kg_ha":offsets,"note":"This is the source-listed FYM scenario. Confirm the manure batch analysis and local crop guidance."} if organic_note else {"status":"no_source_rate","note":"A validated organic manure dose is not available for this crop and district. Use a tested, well-decomposed material and confirm its rate with local extension guidance."}
    crop_guidance=[]
    if row["state"]=="Tamil Nadu" and crop_name=="Rice":
        crop_guidance.append({"title":"Tamil Nadu rice growth-stage example","text":"TNAU advises a 3% Panchagavya spray at tillering and booting for coarse rice varieties, and at booting for fine varieties. Confirm the variety and stage before using this timing.","source_url":"https://agritech.tnau.ac.in/org_farm/orgfarm_prac_agri_paddy_bio.html"})
    elif row["state"]=="Tamil Nadu" and crop_name=="Sugarcane":
        crop_guidance.append({"title":"Tamil Nadu sugarcane planting example","text":"TNAU describes soaking sugarcane setts in 3% Panchagavya for 30 minutes before planting. This is a planting-material treatment, not a soil nutrient replacement.","source_url":"https://www.agritech.tnau.ac.in/org_farm/orgfarm_panchakavya.html"})
    if organic_note:
        crop_guidance.append({"title":"Source-listed FYM nutrient credit","text":organic_note,"source_url":row["source_url"]})
    chemical_stage_guidance=[]
    if row["state"]=="Tamil Nadu" and crop_name=="Rice":
        chemical_stage_guidance.append({"text":"TNAU guidance for transplanted puddled lowland rice splits N and K across basal, tillering, panicle initiation and heading. Use variety and soil-test guidance for the actual quantities.","source_url":"https://www.agritech.tnau.ac.in/agriculture/agri_cropproduction_cereals_rice_tranpudlow_mainfield_nutrient_mgmt_inorganic.html"})
    elif row["state"]=="Tamil Nadu" and crop_name=="Sugarcane":
        chemical_stage_guidance.append({"text":"TNAU plant-crop guidance places P at basal and splits N/K through 30-45, 75-90 and 120-135 days after planting. Confirm the crop type and local schedule before applying.","source_url":"https://www.agritech.tnau.ac.in/expert_system/sugar/nutrientmanagement.html"})
    warnings=["These are general nutrient targets, not a plot-specific soil-test calculation.",
              "The product quantities shown are an approximate nutrient-equivalent example using standard grades. They do not give application timing. Check the actual packet analysis and a local crop schedule before buying or applying products.",
              "Confirm current Soil Health Card results, crop variety, irrigation, season and local extension advice before applying nutrients."]
    if organic_note: warnings.append(organic_note)
    elif fym_applied_t_ha:
        warnings.append("No matching FYM reduction rule is published in this source for this state/crop combination; no organic offset was applied.")
    return {"status":"source_based_district_nutrient_plan","crop":crop_name,"season":season.title() if crop_name=="Maize" or (crop_name=="Rice" and row["state"]=="Tamil Nadu") else "not separated in source",
            "state":row["state"],"district":row["district"],"area_acres":float(area_acres),"area_hectares":round(area_ha,4),
            "fym_applied_t_ha":float(fym_applied_t_ha),"recommendations":recommendations,"illustrative_chemical_products":products,"organic_example":organic_example,"crop_guidance":crop_guidance,"chemical_stage_guidance":chemical_stage_guidance,
            "source":{"organization":"ICAR - Indian Institute of Soil Science","title":"District-wise General Fertilizer Recommendations for Major Crops in India",
                      "published":"2026-06-03","url":row["source_url"],"basis":row["source_basis"]},
            "decision_trace":[f"Matched {row['state']} / {row['district']} in the cited recommendation source.",f"Selected {crop_name}; {season_note}",f"Converted the source kg/ha nutrient rates to the user's entered area of {round(area_ha,4)} ha.","Applied an FYM offset only for the explicitly documented state/crop condition at exactly 5 t/ha."],
            "warnings":warnings}
