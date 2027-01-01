from fastapi import APIRouter,Depends,HTTPException
from app.dependencies import current_user
from app.models.user import User
from app.schemas.fertilizer import FertilizerIn
from app.services.fertilizer_service import district_nutrient_plan,fertilizer_catalog

router=APIRouter()
@router.get("/catalog")
def catalog(user:User=Depends(current_user)):
    return fertilizer_catalog()

def _plan(kind,data):
    if not data.state or not data.district:
        raise HTTPException(422,"Select a supported state and district to get source-based guidance.")
    result=district_nutrient_plan(data.state,data.district,data.crop_name,data.season or "",data.area_acres,data.fym_applied_t_ha)
    result.setdefault("area_acres",float(data.area_acres))
    result.setdefault("area_hectares",round(data.area_acres*0.40468564224,4))
    result["module"]=kind
    if kind=="chemical" and data.product_grade and data.nutrient_basis and result.get("recommendations"):
        grades={"Urea":{"N":46,"P2O5":0,"K2O":0},"DAP":{"N":18,"P2O5":46,"K2O":0},"MOP":{"N":0,"P2O5":0,"K2O":60},"SSP":{"N":0,"P2O5":16,"K2O":0}}
        grade=({"N":data.product_n_percent or 0,"P2O5":data.product_p2o5_percent or 0,"K2O":data.product_k2o_percent or 0} if data.product_grade=="Custom" else grades.get(data.product_grade))
        target=next((x["adjusted_nutrient_target_kg_per_ha"] for x in result["recommendations"] if x["nutrient"]==data.nutrient_basis),None)
        if grade and grade[data.nutrient_basis]>0 and target is not None:
            rate=target/(grade[data.nutrient_basis]/100)
            result["selected_product_example"]={"product":"Custom packet grade" if data.product_grade=="Custom" else data.product_grade,"grade":grade,"basis":data.nutrient_basis,"target_kg_ha":target,"kg_per_ha":round(rate,1),"estimated_total_kg":round(rate*result["area_hectares"],1),"note":"This single-product equivalent meets only the selected nutrient target. Other nutrients it supplies may exceed or fall short of crop targets."}
        elif grade and target is not None:
            product_name="entered packet grade" if data.product_grade=="Custom" else data.product_grade
            result["selected_product_warning"]=f"{product_name} contains 0% {data.nutrient_basis}. Choose a nutrient present in this grade or select another packet grade. No quantity was calculated."
    if kind=="organic" and data.material_kg_ha and all(x is not None for x in [data.material_n_percent,data.material_p2o5_percent,data.material_k2o_percent]):
        area_hectares=result.get("area_hectares",round(data.area_acres*0.40468564224,4))
        area_kg=data.material_kg_ha*area_hectares
        result["batch_analysis"]={"material_kg_ha":data.material_kg_ha,"material_total_kg":round(area_kg,1),"nutrients_kg_ha":{"N":round(data.material_kg_ha*data.material_n_percent/100,2),"P2O5":round(data.material_kg_ha*data.material_p2o5_percent/100,2),"K2O":round(data.material_kg_ha*data.material_k2o_percent/100,2)},"nutrients_total_kg":{"N":round(area_kg*data.material_n_percent/100,2),"P2O5":round(area_kg*data.material_p2o5_percent/100,2),"K2O":round(area_kg*data.material_k2o_percent/100,2)},"note":"Calculated from the nutrient percentages entered from the material label or lab analysis. Organic material release and availability vary. This is not a crop recommendation."}
    elif kind=="organic" and any(x is not None for x in [data.material_kg_ha,data.material_n_percent,data.material_p2o5_percent,data.material_k2o_percent]):
        result["batch_analysis_status"]={"complete":False,"missing_fields":[name for name,value in (("application rate",data.material_kg_ha),("N percentage",data.material_n_percent),("P2O5 percentage",data.material_p2o5_percent),("K2O percentage",data.material_k2o_percent)) if value is None]}
    if kind=="organic":
        has_credit=any(item.get("fym_offset_kg_per_ha",0)>0 for item in result.get("recommendations",[]))
        result["module_notice"]=("The source documents an FYM nutrient credit for this state/crop case." if has_credit else
                                 "The source does not provide a validated organic manure dose for this state/crop case. No organic dose has been estimated.")
    return result

@router.post("/organic")
def organic(data:FertilizerIn,user:User=Depends(current_user)):
    return _plan("organic",data)
@router.post("/chemical")
def chemical(data:FertilizerIn,user:User=Depends(current_user)):
    return _plan("chemical",data)
