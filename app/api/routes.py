import logging

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.core.config import settings
from app.schemas.response import RemoveBackgroundResponse
from app.services.background import BackgroundRemover

router = APIRouter(tags=["background-removal"])
logger = logging.getLogger(__name__)


@router.post("/remove-background", response_model=RemoveBackgroundResponse)
async def remove_background(files: list[UploadFile] = File(...)) -> RemoveBackgroundResponse:
    if not files:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one file is required.",
        )

    if len(files) > settings.max_files:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Maximum {settings.max_files} files are allowed.",
        )

    processed_files: list[str] = []

    for file in files:
        logger.info("Processing file: %s", file.filename)
        await BackgroundRemover.remove_background(file)
        processed_files.append(file.filename or "unknown")

    logger.info("Processed %d files", len(processed_files))
    return RemoveBackgroundResponse(processed_files=processed_files)
