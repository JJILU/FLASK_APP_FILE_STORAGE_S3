import boto3
import uuid 
import os

from flask import Blueprint, redirect, request,jsonify,render_template, url_for
from models import Uploads
from dotenv import load_dotenv

load_dotenv()  # Load .env file

user_bp = Blueprint("user_uploads",__name__)

ALLOWED_EXTENSIONS = {'png','jpg','jpeg','mp4'}

def allowed_files(filename):
    return '.' in filename and filename.rsplit('.',1)[1].lower()  in ALLOWED_EXTENSIONS

# Create S3 resource using environment variables
s3 = boto3.resource(
    "s3",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_DEFAULT_REGION")
)

BUCKET_NAME = os.getenv("BUCKET_NAME")
BUCKET_REGION = os.getenv("AWS_DEFAULT_REGION")


@user_bp.route('/upload_files', methods=["GET","POST"]) # type: ignore
def index():
    if request.method == "GET":
        files = Uploads.query.all()
        return render_template('index.html', files=files)

    # extract uploaded file
    uploaded_file = request.files.get('file')

    
    if not uploaded_file:
        return "No file part found in the request.", 400

    # check if file is allowed
    if not allowed_files(uploaded_file.filename):
        return "FILE NOT ALLOWED"
    
    s3 = boto3.resource("s3")

    new_filename = uuid.uuid4().hex + '.' + uploaded_file.filename.rsplit('.',1)[1].lower() 

    #  upload to s3
    s3.Bucket(BUCKET_NAME).upload_fileobj(uploaded_file, new_filename)


    # save to database
    file = Uploads(original_filename=uploaded_file.filename, filename=new_filename,bucket_name=BUCKET_NAME, region=BUCKET_REGION)
    file.save_file()

    
    return redirect(url_for('user_uploads.index'))

