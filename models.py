from extensions import db

from datetime import datetime


class Uploads(db.Model):
    
    # Type hints for Pylance
    id: int
    filename: str
    created_at: datetime
    updated_at: datetime

    id = db.Column(db.Integer(), primary_key=True)
    original_filename = db.Column(db.String(100))
    filename = db.Column(db.String(100))
    bucket = db.Column(db.String(100))
    region=db.Column(db.String(100))
    created_at = db.Column(db.DateTime(), default=datetime.utcnow)
    updated_at = db.Column(db.DateTime(), onupdate=datetime.utcnow)


    def __init__(self, original_filename,filename, bucket_name, region) -> None:
        self.original_filename = original_filename #
        self.filename = filename
        self.bucket = bucket_name
        self.region = region

    def __repr__(self) -> str:
        return f"{__class__.__name__}, filename {self.filename}"  # type: ignore


    def save_file(self):
        db.session.add(self)   
        db.session.commit()   


    def delete_file(self):
      db.session.delete(self)   
      db.session.commit()     