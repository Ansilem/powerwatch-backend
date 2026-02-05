from fastapi import APIRouter

router = APIRouter()

@router.get("/news")
async def get_news():
    return [
        {"id": 1, "title": "Maintenance at Hwange", "content": "Unit 7 is undergoing routine checks."},
        {"id": 2, "title": "Grid Update", "content": "Load shedding reduced in Bulawayo today."}
    ]