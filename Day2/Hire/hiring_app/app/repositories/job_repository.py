# Job repository

from app.models.job import Job


class JobRepository:

    def __init__(self, db):
        self.db = db

    def create(self, job):
        self.db.add(job)
        self.db.flush()
        return job

    def get_by_id(self, job_id):
        return self.db.query(Job).filter(Job.id == job_id).first()

    def get_all(self, skip: int = 0, limit: int = 10):
        return self.db.query(Job).offset(skip).limit(limit).all()

    def delete(self, job):
        self.db.delete(job)