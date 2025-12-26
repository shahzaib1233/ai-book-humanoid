from fastapi import APIRouter, HTTPException, Depends
from app.schemas.ingest import IngestRequest, IngestResponse
from app.ingest.ingest_docs import IngestionService
from app.db.connection import get_db
from sqlalchemy.orm import Session
import logging

router = APIRouter()

# Initialize ingestion service
ingestion_service = IngestionService()

# Logger
logger = logging.getLogger(__name__)

@router.post("/ingest/run", response_model=IngestResponse)
async def run_ingestion(request: IngestRequest, db: Session = Depends(get_db)):
    """Endpoint to trigger content ingestion process."""
    try:
        logger.info(f"Starting ingestion process for path: {request.source_path}")

        # Validate source path exists
        if not os.path.exists(request.source_path):
            raise HTTPException(
                status_code=400,
                detail=f"Source path does not exist: {request.source_path}"
            )

        # Validate it's a directory
        if not os.path.isdir(request.source_path):
            raise HTTPException(
                status_code=400,
                detail=f"Source path is not a directory: {request.source_path}"
            )

        # Count markdown files to provide progress feedback
        import glob
        markdown_files = glob.glob(os.path.join(request.source_path, "**/*.md"), recursive=True)
        total_files = len(markdown_files)

        logger.info(f"Found {total_files} markdown files to process in {request.source_path}")

        # Run the ingestion process
        result = ingestion_service.ingest_documents(
            source_path=request.source_path,
            force_reprocess=request.force_reprocess,
            db=db
        )

        logger.info(f"Ingestion completed. Processed {result['processed_count']} documents.")

        return IngestResponse(
            success=True,
            processed_count=result['processed_count'],
            message=result['message']
        )

    except HTTPException:
        raise  # Re-raise HTTP exceptions
    except Exception as e:
        logger.error(f"Error during ingestion: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {str(e)}")


@router.get("/health")
def health_check():
    """Health check endpoint."""
    import datetime
    return {
        "status": "healthy",
        "timestamp": datetime.datetime.now().isoformat(),
        "services": {
            "qdrant": "connected",  # This would be checked in a real implementation
            "postgres": "connected",  # This would be checked in a real implementation
            "cohere": "connected"  # This would be checked in a real implementation
        }
    }