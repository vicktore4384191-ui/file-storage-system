from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship with files
    files = db.relationship('File', backref='owner', lazy=True, cascade='all, delete-orphan')
    # Relationship with history
    history = db.relationship('History', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<User {self.username}>'

class File(db.Model):
    __tablename__ = 'files'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    stored_filename = db.Column(db.String(255), nullable=False, unique=True)
    file_hash = db.Column(db.String(64), nullable=False, unique=True, index=True)
    file_size = db.Column(db.Integer, nullable=False)
    upload_time = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship with blocks
    blocks = db.relationship('Block', backref='file', lazy=True)
    
    def __repr__(self):
        return f'<File {self.original_filename}>'

class Block(db.Model):
    __tablename__ = 'blocks'
    
    id = db.Column(db.Integer, primary_key=True)
    index = db.Column(db.Integer, nullable=False, unique=True)
    timestamp = db.Column(db.DateTime, nullable=False)
    file_hash = db.Column(db.String(64), nullable=False, index=True)
    previous_hash = db.Column(db.String(64), nullable=False)
    hash = db.Column(db.String(64), nullable=False, unique=True, index=True)
    data = db.Column(db.Text, nullable=True)  # JSON string of additional data
    
    # Foreign key to files table (optional, can be null for genesis block)
    file_id = db.Column(db.Integer, db.ForeignKey('files.id'), nullable=True)
    
    def __repr__(self):
        return f'<Block #{self.index}>'

class History(db.Model):
    __tablename__ = 'history'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    action = db.Column(db.String(50), nullable=False)  # USER_REGISTRATION, USER_LOGIN, FILE_UPLOAD, etc.
    details = db.Column(db.Text, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    ip_address = db.Column(db.String(45), nullable=True)  # IPv6 compatible
    
    def __repr__(self):
        return f'<History {self.action} by User {self.user_id}>'
