# File Storage System Using Blockchain

A comprehensive blockchain-based file storage system with SHA-256 hashing, secure authentication, and immutable ledger technology.

## 🌟 Features

### 🔐 Security Features
- **SHA-256 Cryptographic Hashing**: Every file is protected with military-grade encryption
- **Blockchain Technology**: Immutable ledger prevents tampering and ensures data integrity
- **Secure Authentication**: Password hashing and secure session management
- **File Integrity Verification**: Automatic hash verification before download
- **Tamper Detection**: Blockchain validation detects any unauthorized modifications

### 📱 User Interface
- **Modern Dark Yellow & White Theme**: Professional enterprise-grade design
- **Glassmorphism Effects**: Beautiful frosted glass UI components
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- **Animated Elements**: Smooth transitions and hover effects
- **Dashboard Layout**: Comprehensive user management interface

### 🚀 Core Functionality
- **File Upload**: Drag-and-drop interface with progress tracking
- **Blockchain Explorer**: View and verify entire blockchain
- **Secure Download**: Hash-based file access with verification
- **Activity History**: Permanent audit trail of all operations
- **User Management**: Registration, login, and profile management

## 🛠 Technology Stack

### Frontend
- **HTML5**: Semantic markup structure
- **CSS3**: Custom styling with animations and glassmorphism
- **JavaScript ES6**: Modern client-side functionality
- **Bootstrap 5**: Responsive framework and components
- **Font Awesome**: Professional icon library

### Backend
- **Python**: Core programming language
- **Flask**: Lightweight web framework
- **Flask-Login**: User session management
- **Flask-SQLAlchemy**: Database ORM
- **SQLite**: Database storage engine

### Blockchain
- **Custom Implementation**: Python-based blockchain
- **SHA-256 Hashing**: Cryptographic security
- **Immutable Blocks**: Linked through previous hash references
- **Chain Validation**: Automatic integrity checking

## 📋 Requirements

- Python 3.8 or higher
- pip package manager
- Modern web browser
- 16MB file upload limit

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd "File Storage System Using Blockchain"
```

### 2. Create Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize Database
```bash
python app.py
```
The database will be automatically created on first run.

### 5. Run the Application
```bash
python app.py
```

### 6. Access the Application
Open your web browser and navigate to:
```
http://localhost:5000
```

## 📖 Usage Guide

### 1. User Registration
1. Click "Get Started" on the home page
2. Fill in username, email, and password
3. Accept terms and conditions
4. Click "Create Account"

### 2. File Upload
1. Login to your account
2. Navigate to Dashboard → Upload File
3. Drag and drop file or click to browse
4. System automatically generates SHA-256 hash
5. File is stored and hash is added to blockchain

### 3. Blockchain Explorer
1. Access from sidebar navigation
2. View all blocks in the blockchain
3. Validate chain integrity
4. Search blocks by hash or index
5. Export blockchain data

### 4. Secure Download
1. Navigate to Download Files
2. Enter the 64-character SHA-256 hash
3. System verifies blockchain integrity
4. Confirms file integrity
5. Downloads file only if verification passes

### 5. Activity History
1. View permanent audit trail
2. Filter by action type or date
3. Export history data
4. Monitor all system activities

## 🔧 Configuration

### Security Settings
- Change `SECRET_KEY` in `app.py` for production
- Configure file upload limits in app configuration
- Set up proper file permissions for upload directory

### Database Configuration
- Default: SQLite database (`blockchain_storage.db`)
- Can be configured for PostgreSQL or MySQL
- Database automatically creates tables on first run

## 🏗 Project Structure

```
File Storage System Using Blockchain/
├── app.py                 # Main Flask application
├── blockchain.py          # Custom blockchain implementation
├── models.py              # Database models
├── requirements.txt        # Python dependencies
├── README.md             # Project documentation
├── static/
│   ├── css/
│   │   └── style.css      # Custom styling
│   ├── js/                # JavaScript files
│   └── uploads/           # File storage directory
└── templates/
    ├── auth/              # Authentication pages
    │   ├── login.html
    │   └── register.html
    └── main/              # Main application pages
        ├── home.html
        ├── dashboard.html
        ├── upload.html
        ├── blockchain.html
        ├── download.html
        └── history.html
```

## 🔒 Security Features Explained

### Blockchain Security
- **Immutable Ledger**: Once a block is added, it cannot be modified
- **Cryptographic Links**: Each block contains the hash of the previous block
- **Tamper Detection**: Any modification invalidates the entire chain
- **Distributed Verification**: Chain integrity can be verified independently

### File Security
- **SHA-256 Hashing**: Unique fingerprint for each file
- **Hash Verification**: Files are verified before download
- **Secure Storage**: Files stored with unique names
- **Access Control**: Only authorized users can access files

### User Security
- **Password Hashing**: Secure password storage
- **Session Management**: Secure user sessions
- **Activity Logging**: Complete audit trail
- **Input Validation**: Prevents malicious inputs

## 🎯 Use Cases

### Educational
- **Final Year Project**: Perfect for cybersecurity/blockchain courses
- **Demo Purposes**: Comprehensive feature showcase
- **Resume Building**: Enterprise-grade project experience

### Practical
- **Secure File Storage**: For sensitive documents
- **Data Integrity**: For important files
- **Audit Trail**: For compliance requirements
- **Blockchain Learning**: Understanding distributed ledger technology

## 🐛 Troubleshooting

### Common Issues

1. **Database Error**: Delete `blockchain_storage.db` and restart
2. **Upload Failed**: Check file size (max 16MB)
3. **Hash Verification Failed**: File may be corrupted
4. **Login Issues**: Check username/password combination

### Debug Mode
The application runs in debug mode by default. For production:
```python
app.run(debug=False)
```

## 📞 Support

This is a final-year project demonstration. For educational purposes and project showcases.

## 📄 License

Educational Project - For demonstration and learning purposes.

## 🏆 Project Highlights

- **Complete Implementation**: Full-stack application with all features
- **Enterprise-Grade UI**: Professional dark yellow and white theme
- **Blockchain Integration**: Custom blockchain with SHA-256
- **Security Focused**: Multiple layers of security implementation
- **User-Friendly**: Intuitive interface with comprehensive features
- **Production Ready**: Proper error handling and validation
- **Documentation**: Complete setup and usage instructions

---

**Final Year Project - Cybersecurity & Blockchain Major**  
*Suitable for college submission, project demo, and resume showcase*
