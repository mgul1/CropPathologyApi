from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client
from dotenv import load_dotenv
import os

# load environment variables
load_dotenv()

# create an instance of FastAPI application
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("CROP_PATHOLOGY_WEB")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

# create Supabase client to fetch data
supabase: Client = create_client(url, key)

# the following functions return option values for select

@app.get("/api/crops")
def get_crops():
    response = (
        supabase.table("crop")
        .select("*")
        .execute()
    )
    return response.data

# @app.get("/api/crop/{crop_id}/cropVarieties")
# def get_crop_varieties(crop_id: int):
#     response = (
#         supabase.table("crop_variety")
#         .select("id, name")
#         .eq("crop_id", crop_id)
#         .execute()
#     )
#     return response.data

@app.get("/api/pathogenTypes")
def get_pathogen_types():
    response = (
        supabase.table("pathogen_type")
        .select("*")
        .execute()
    )
    return response.data

# @app.get("/api/pathogenTypes/{pathogen_type_id}/pathogens")
# def get_pathogens(pathogen_type_id: int):
#     response = (
#         supabase.table("pathogen")
#         .select("id, name")
#         .eq("pathogen_type_id", pathogen_type_id)
#         .execute()
#     )
#     return response.data

@app.get("/api/locations")
def get_location():
    response = (
        supabase.table("location")
        .select("*")
        .execute()
    )
    return response.data

# the following functions return filtered data

@app.get("/api/crop/{crop_id}/pathogenType/{pathogen_type_id}/location/{location_id}")
def filter_by_all(crop_id: int, pathogen_type_id: int, location_id: int):
    response = (
        supabase.table("main")
        .select("id, crop(*), crop_variety(id, name), pathogen_type(*), pathogen(id, name), disease, symptoms, location(*), year_of_report, reference")
        .eq("crop_id", crop_id)
        .eq("pathogen_type_id", pathogen_type_id)
        .eq("location_id", location_id)
        .execute()
    )
    return response.data

@app.get("/api/crop/{crop_id}/pathogenType/{pathogen_type_id}")
def filter_by_crop_and_pathogen_type(crop_id: int, pathogen_type_id: int):
    response = (
        supabase.table("main")
        .select("id, crop(*), crop_variety(id, name), pathogen_type(*), pathogen(id, name), disease, symptoms, location(*), year_of_report, reference")
        .eq("crop_id", crop_id)
        .eq("pathogen_type_id", pathogen_type_id)
        .execute()
    )
    return response.data

@app.get("/api/crop/{crop_id}/location/{location_id}")
def filter_by_crop_and_location(crop_id: int, location_id: int):
    response = (
        supabase.table("main")
        .select("id, crop(*), crop_variety(id, name), pathogen_type(*), pathogen(id, name), disease, symptoms, location(*), year_of_report, reference")
        .eq("crop_id", crop_id)
        .eq("location_id", location_id)
        .execute()
    )
    return response.data

@app.get("/api/pathogenType/{pathogen_type_id}/location/{location_id}")
def filter_by_pathogen_type_and_location(pathogen_type_id: int, location_id: int):
    response = (
        supabase.table("main")
        .select("id, crop(*), crop_variety(id, name), pathogen_type(*), pathogen(id, name), disease, symptoms, location(*), year_of_report, reference")
        .eq("pathogen_type_id", pathogen_type_id)
        .eq("location_id", location_id)
        .execute()
    )
    return response.data

@app.get("/api/crop/{crop_id}")
def filter_by_crop(crop_id: int):
    response = (
        supabase.table("main")
        .select("id, crop(*), crop_variety(id, name), pathogen_type(*), pathogen(id, name), disease, symptoms, location(*), year_of_report, reference")
        .eq("crop_id", crop_id)
        .execute()
    )
    return response.data

@app.get("/api/pathogenType/{pathogen_type_id}")
def filter_by_pathogen_type(pathogen_type_id: int):
    response = (
        supabase.table("main")
        .select("id, crop(*), crop_variety(id, name), pathogen_type(*), pathogen(id, name), disease, symptoms, location(*), year_of_report, reference")
        .eq("pathogen_type_id", pathogen_type_id)
        .execute()
    )
    return response.data

@app.get("/api/location/{location_id}")
def filter_by_location(location_id: int):
    response = (
        supabase.table("main")
        .select("id, crop(*), crop_variety(id, name), pathogen_type(*), pathogen(id, name), disease, symptoms, location(*), year_of_report, reference")
        .eq("location_id", location_id)
        .execute()
    )
    return response.data