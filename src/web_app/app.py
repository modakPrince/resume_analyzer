"""
Flask Web Application for Resume Analyzer
Main application entry point.
"""

import os
import sys
from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from werkzeug.utils import secure_filename
import uuid

# Add the src directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from nlp_engine.analyzer import ResumeAnalyzer

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), '..', '..', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Allowed file extensions
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc'}

# Initialize the resume analyzer
analyzer = ResumeAnalyzer()


def allowed_file(filename):
    """Check if the file extension is allowed."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Main page with upload form."""
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze_resume():
    """Handle resume analysis request."""
    try:
        # Check if file was uploaded
        if 'resume_file' not in request.files:
            flash('No file selected')
            return redirect(request.url)
        
        file = request.files['resume_file']
        job_description = request.form.get('job_description', '').strip()
        
        # Validate inputs
        if file.filename == '':
            flash('No file selected')
            return redirect(request.url)
        
        if not job_description:
            flash('Job description is required')
            return redirect(request.url)
        
        if not allowed_file(file.filename):
            flash('Invalid file type. Please upload PDF or DOCX files only.')
            return redirect(request.url)
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        # Ensure upload directory exists
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        file.save(file_path)
        
        try:
            # Analyze the resume
            results = analyzer.analyze_resume(file_path, job_description)
            
            # Clean up uploaded file
            if os.path.exists(file_path):
                os.remove(file_path)
            
            if results['success']:
                return render_template('results.html', 
                                     results=results,
                                     job_description=job_description)
            else:
                flash(f"Analysis failed: {results.get('error', 'Unknown error')}")
                return redirect(url_for('index'))
        
        except Exception as e:
            # Clean up uploaded file on error
            if os.path.exists(file_path):
                os.remove(file_path)
            raise e
    
    except Exception as e:
        flash(f"An error occurred: {str(e)}")
        return redirect(url_for('index'))


@app.route('/api/analyze', methods=['POST'])
def api_analyze_resume():
    """API endpoint for resume analysis."""
    try:
        # Check if file was uploaded
        if 'resume_file' not in request.files:
            return jsonify({'success': False, 'error': 'No file uploaded'})
        
        file = request.files['resume_file']
        job_description = request.form.get('job_description', '').strip()
        
        # Validate inputs
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'})
        
        if not job_description:
            return jsonify({'success': False, 'error': 'Job description is required'})
        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'error': 'Invalid file type'})
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        # Ensure upload directory exists
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        file.save(file_path)
        
        try:
            # Analyze the resume
            results = analyzer.analyze_resume(file_path, job_description)
            
            # Clean up uploaded file
            if os.path.exists(file_path):
                os.remove(file_path)
            
            return jsonify(results)
        
        except Exception as e:
            # Clean up uploaded file on error
            if os.path.exists(file_path):
                os.remove(file_path)
            raise e
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.errorhandler(413)
def too_large(e):
    """Handle file too large error."""
    flash("File is too large. Maximum size is 16MB.")
    return redirect(url_for('index'))


if __name__ == '__main__':
    # Create upload directory if it doesn't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Run the application
    app.run(debug=True, host='0.0.0.0', port=5000)
