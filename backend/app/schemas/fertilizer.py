from pydantic import BaseModel,Field,model_validator
class FertilizerIn(BaseModel):
    crop_name:str=Field(min_length=2,max_length=100)
    crop_age_days:int=Field(default=0,ge=0,le=3650)
    area_acres:float=Field(gt=0,le=100000)
    state:str|None=Field(default=None,max_length=80)
    district:str|None=Field(default=None,max_length=100)
    season:str|None=Field(default=None,max_length=20)
    fym_applied_t_ha:float=Field(default=0,ge=0,le=100)
    material_kg_ha:float|None=Field(default=None,gt=0,le=100000)
    material_n_percent:float|None=Field(default=None,ge=0,le=100)
    material_p2o5_percent:float|None=Field(default=None,ge=0,le=100)
    material_k2o_percent:float|None=Field(default=None,ge=0,le=100)
    product_grade:str|None=Field(default=None,pattern="^(Urea|DAP|MOP|SSP|Custom)$")
    nutrient_basis:str|None=Field(default=None,pattern="^(N|P2O5|K2O)$")
    product_n_percent:float|None=Field(default=None,ge=0,le=100)
    product_p2o5_percent:float|None=Field(default=None,ge=0,le=100)
    product_k2o_percent:float|None=Field(default=None,ge=0,le=100)

    @model_validator(mode="after")
    def validate_packet_grade(self):
        if self.product_grade=="Custom":
            values=(self.product_n_percent,self.product_p2o5_percent,self.product_k2o_percent)
            if any(value is None for value in values):
                raise ValueError("Enter all three guaranteed analysis values from the custom packet label.")
            if sum(values)<=0:
                raise ValueError("A custom packet grade must contain at least one nutrient.")
            if sum(values)>100:
                raise ValueError("The N, P2O5 and K2O percentages cannot total more than 100%.")
        batch_values=(self.material_n_percent,self.material_p2o5_percent,self.material_k2o_percent)
        if all(value is not None for value in batch_values) and sum(batch_values)>100:
            raise ValueError("The batch N, P2O5 and K2O percentages cannot total more than 100%.")
        return self
