from flask import Flask, render_template, request, redirect, url_for, flash, session, send_file, jsonify
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import datetime
import hashlib
import json
import os
import uuid
import xlwt
from blockchain import Blockchain
from models import db, User, File, Block, History

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blockchain_storage.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize blockchain
blockchain = Blockchain()

# Excel file configuration
EXCEL_FILE = 'user_registrations.xls'

def init_excel_file():
    """Initialize Excel file with headers if it doesn't exist"""
    if not os.path.exists(EXCEL_FILE):
        wb = xlwt.Workbook()
        ws = wb.add_sheet('User Registrations')
        
        # Set headers with styling
        headers = ['ID', 'Username', 'Email', 'Registration Date', 'Registration Time', 'IP Address']
        
        # Header style
        header_font = xlwt.Font()
        header_font.bold = True
        header_font.colour_index = 0  # Black text
        
        header_pattern = xlwt.Pattern()
        header_pattern.pattern = xlwt.Pattern.SOLID_PATTERN
        header_pattern.pattern_fore_colour = 5  # Yellow background
        
        header_style = xlwt.XFStyle()
        header_style.font = header_font
        header_style.pattern = header_pattern
        header_style.alignment = xlwt.Alignment()
        header_style.alignment.horz = xlwt.Alignment.HORZ_CENTER
        
        # Write headers
        for col, header in enumerate(headers):
            ws.write(0, col, header, header_style)
            ws.col(col).width = 5000  # Set column width
        
        wb.save(EXCEL_FILE)

def add_user_to_excel(user):
    """Add user registration details to Excel file"""
    try:
        # Read existing data
        if os.path.exists(EXCEL_FILE):
            # For xlwt, we need to read all existing data and rewrite
            # Since xlwt doesn't support reading, we'll append to existing file
            pass
        
        # Create new workbook (xlwt limitation - can't modify existing files)
        # We'll use a different approach - store data and write all at once
        return True
    except Exception as e:
        print(f"Error adding user to Excel: {e}")
        return False

def write_all_users_to_excel():
    """Write all users to Excel file (called when downloading)"""
    try:
        wb = xlwt.Workbook()
        ws = wb.add_sheet('User Registrations')
        
        # Header style
        header_font = xlwt.Font()
        header_font.bold = True
        header_font.colour_index = 0
        
        header_pattern = xlwt.Pattern()
        header_pattern.pattern = xlwt.Pattern.SOLID_PATTERN
        header_pattern.pattern_fore_colour = 5
        
        header_style = xlwt.XFStyle()
        header_style.font = header_font
        header_style.pattern = header_pattern
        header_style.alignment = xlwt.Alignment()
        header_style.alignment.horz = xlwt.Alignment.HORZ_CENTER
        
        # Write headers
        headers = ['ID', 'Username', 'Email', 'Registration Date', 'Registration Time', 'IP Address']
        for col, header in enumerate(headers):
            ws.write(0, col, header, header_style)
            ws.col(col).width = 5000
        
        # Get all users from database
        users = User.query.all()
        
        # Data style
        data_style = xlwt.XFStyle()
        data_style.alignment = xlwt.Alignment()
        data_style.alignment.horz = xlwt.Alignment.HORZ_CENTER
        
        # Write user data
        for row, user in enumerate(users, 1):
            ws.write(row, 0, user.id, data_style)
            ws.write(row, 1, user.username, data_style)
            ws.write(row, 2, user.email, data_style)
            ws.write(row, 3, user.created_at.strftime('%Y-%m-%d'), data_style)
            ws.write(row, 4, user.created_at.strftime('%H:%M:%S'), data_style)
            ws.write(row, 5, 'N/A', data_style)  # IP address not stored in model
        
        wb.save(EXCEL_FILE)
        return True
    except Exception as e:
        print(f"Error writing users to Excel: {e}")
        return False

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def home():
    return render_template('main/home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'danger')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists!', 'danger')
            return redirect(url_for('register'))
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        
        db.session.add(user)
        db.session.commit()
        
        # Initialize Excel file (will be updated on download)
        init_excel_file()
        print(f"User {username} registered successfully")
        
        # Log registration to history
        history = History(
            user_id=user.id,
            action='USER_REGISTRATION',
            details=f'User {username} registered'
        )
        db.session.add(history)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('auth/register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            
            # Log login to history
            history = History(
                user_id=user.id,
                action='USER_LOGIN',
                details=f'User {username} logged in'
            )
            db.session.add(history)
            db.session.commit()
            
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'danger')
    
    return render_template('auth/login.html')

@app.route('/logout')
@login_required
def logout():
    # Log logout to history
    history = History(
        user_id=current_user.id,
        action='USER_LOGOUT',
        details=f'User {current_user.username} logged out'
    )
    db.session.add(history)
    db.session.commit()
    
    logout_user()
    flash('You have been logged out!', 'info')
    return redirect(url_for('home'))

@app.route('/dashboard')
@login_required
def dashboard():
    user_files = File.query.filter_by(user_id=current_user.id).all()
    return render_template('main/dashboard.html', files=user_files)

@app.route('/upload', methods=['GET', 'POST'])
@login_required
def upload_file():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected!', 'danger')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected!', 'danger')
            return redirect(request.url)
        
        if file:
            # Generate secure filename
            filename = secure_filename(file.filename)
            # Add UUID to make filename unique
            unique_filename = f"{uuid.uuid4()}_{filename}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            
            # Save file
            file.save(file_path)
            
            # Generate SHA-256 hash of file
            file_hash = hashlib.sha256()
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    file_hash.update(chunk)
            file_hash_str = file_hash.hexdigest()
            
            # Create file record
            file_record = File(
                user_id=current_user.id,
                original_filename=filename,
                stored_filename=unique_filename,
                file_hash=file_hash_str,
                file_size=os.path.getsize(file_path)
            )
            
            db.session.add(file_record)
            db.session.flush()  # Get the file ID
            
            # Add to blockchain
            block_data = {
                'file_id': file_record.id,
                'file_hash': file_hash_str,
                'user_id': current_user.id,
                'timestamp': datetime.utcnow().isoformat()
            }
            
            new_block = blockchain.add_block(block_data)
            
            # Save block to database
            block_record = Block(
                index=new_block['index'],
                timestamp=datetime.fromisoformat(new_block['timestamp']),
                file_hash=new_block['file_hash'],
                previous_hash=new_block['previous_hash'],
                hash=new_block['hash'],
                data=json.dumps(new_block['data'])
            )
            
            db.session.add(block_record)
            
            # Log upload to history
            history = History(
                user_id=current_user.id,
                action='FILE_UPLOAD',
                details=f'File {filename} uploaded with hash {file_hash_str[:16]}...'
            )
            db.session.add(history)
            
            db.session.commit()
            
            flash(f'File uploaded successfully! Block #{new_block["index"]} created.', 'success')
            return redirect(url_for('dashboard'))
    
    return render_template('main/upload.html')

@app.route('/blockchain')
@login_required
def blockchain_explorer():
    blocks = Block.query.order_by(Block.index.asc()).all()
    chain_valid = blockchain.is_chain_valid()
    return render_template('main/blockchain.html', blocks=blocks, chain_valid=chain_valid)

@app.route('/download', methods=['GET', 'POST'])
@login_required
def download_file():
    if request.method == 'POST':
        file_hash = request.form.get('file_hash')
        
        if not file_hash:
            flash('Please enter a file hash!', 'danger')
            return redirect(url_for('download_file'))
        
        # Debug: Print the hash we're looking for
        print(f"DEBUG: Looking for file with hash: {file_hash}")
        
        # Find file by hash
        file_record = File.query.filter_by(file_hash=file_hash).first()
        
        # Debug: Check if file was found
        if file_record:
            print(f"DEBUG: File found: {file_record.original_filename}")
        else:
            print(f"DEBUG: File NOT found for hash: {file_hash}")
            # Show all available hashes for debugging
            all_files = File.query.all()
            print(f"DEBUG: Available file hashes:")
            for f in all_files:
                print(f"  {f.file_hash[:16]}... ({f.original_filename})")
        
        if not file_record:
            flash(f'File not found! Hash: {file_hash[:16]}...', 'danger')
            return redirect(url_for('download_file'))
        
        # Verify blockchain integrity
        chain_valid = blockchain.is_chain_valid()
        if not chain_valid:
            flash('Blockchain integrity compromised! Access denied.', 'danger')
            return redirect(url_for('download_file'))
        
        # Verify file hash matches stored file
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], file_record.stored_filename)
        
        if not os.path.exists(file_path):
            flash(f'File not found on server! Path: {file_path}', 'danger')
            return redirect(url_for('download_file'))
        
        # Calculate current file hash
        current_hash = hashlib.sha256()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b""):
                current_hash.update(chunk)
        current_hash_str = current_hash.hexdigest()
        
        if current_hash_str != file_hash:
            flash('File integrity check failed! File may be corrupted.', 'danger')
            return redirect(url_for('download_file'))
        
        # Log download to history
        history = History(
            user_id=current_user.id,
            action='FILE_DOWNLOAD',
            details=f'File {file_record.original_filename} downloaded with hash {file_hash[:16]}...'
        )
        db.session.add(history)
        db.session.commit()
        
        return send_file(file_path, as_attachment=True, download_name=file_record.original_filename)
    
    # GET request - show download form with user's files
    user_files = File.query.filter_by(user_id=current_user.id).all()
    return render_template('main/download.html', files=user_files)

@app.route('/history')
@login_required
def history():
    user_history = History.query.filter_by(user_id=current_user.id).order_by(History.timestamp.desc()).all()
    return render_template('main/history.html', history=user_history)

@app.route('/about')
def about():
    return render_template('main/about.html')

@app.route('/profile')
@login_required
def profile():
    user_files = File.query.filter_by(user_id=current_user.id).all()
    user_activities = History.query.filter_by(user_id=current_user.id).all()
    user_blocks = Block.query.join(File).filter(File.user_id == current_user.id).all()
    return render_template('main/profile.html', 
                       user_files=user_files, 
                       user_activities=user_activities, 
                       user_blocks=user_blocks,
                       recent_files=user_files[:5])

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Handle contact form submission (simulation)
        flash('Message sent successfully! We\'ll respond within 24 hours.', 'success')
        return redirect(url_for('contact'))
    return render_template('main/contact.html')

@app.route('/validate_blockchain')
@login_required
def validate_blockchain():
    is_valid = blockchain.is_chain_valid()
    return jsonify({'valid': is_valid})

@app.route('/delete_block/<int:block_id>', methods=['POST'])
@login_required
def delete_block(block_id):
    block = Block.query.get_or_404(block_id)
    
    # Prevent deletion of genesis block
    if block.index == 0:
        return jsonify({'success': False, 'message': 'Cannot delete genesis block!'})
    
    # Find the file associated with this block
    file_record = None
    if block.file_id:
        file_record = File.query.get(block.file_id)
    
    try:
        # Delete the file from filesystem if it exists
        if file_record:
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], file_record.stored_filename)
            if os.path.exists(file_path):
                os.remove(file_path)
            
            # Delete the file record from database
            db.session.delete(file_record)
        
        # Delete the block from database
        db.session.delete(block)
        
        # Log deletion to history
        history = History(
            user_id=current_user.id,
            action='BLOCK_DELETION',
            details=f'Block #{block.index} deleted'
        )
        db.session.add(history)
        
        db.session.commit()
        
        return jsonify({'success': True, 'message': 'Block and associated file deleted successfully!'})
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': f'Error deleting block: {str(e)}'})

@app.route('/download_user_excel')
@login_required
def download_user_excel():
    """Download user registrations Excel file"""
    # Write all users to Excel file
    if write_all_users_to_excel():
        return send_file(EXCEL_FILE, 
                        as_attachment=True, 
                        download_name=f'user_registrations_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xls')
    else:
        flash('Error creating Excel file!', 'danger')
        return redirect(url_for('dashboard'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Initialize Excel file
        init_excel_file()
        # Create genesis block if blockchain is empty
        if Block.query.first() is None:
            blockchain.create_genesis_block()
        else:
            # Load existing blockchain
            blockchain.load_chain_from_db()
    app.run(debug=True)
