from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine

# import models so SQLAlchemy registers tables
from app.models import user, project, analysis, file, upgrade, report, job

from app.api import auth, projects, analysis, upgrade, reports, jobs, dashboard, upload, ai, analysis_files, admin, export_code, pdf

from app.core.bootstrap_admin import ensure_primary_admin
from app.core.database import SessionLocal


Base.metadata.create_all(bind=engine)

with SessionLocal() as db:
    ensure_primary_admin(db)
    
app = FastAPI(title="Cognitive Code Upgrader")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "running"}

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(upload.router, prefix="/upload", tags=["upload"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
app.include_router(analysis_files.router, prefix="/analysis", tags=["analysis"])
app.include_router(ai.router, prefix="/ai", tags=["ai"])
app.include_router(upgrade.router, prefix="/upgrade", tags=["upgrade"])
app.include_router(reports.router, prefix="/reports", tags=["reports"])
app.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
app.include_router(dashboard.router,prefix="/dashboard", tags=["Dashboard"])
app.include_router(admin.router,prefix="/admin", tags=["Admin"])
app.include_router(export_code.router, prefix="/export", tags=["Export"])
app.include_router(pdf.router, prefix="/pdf", tags=["PDF"])
