# Lung Cancer Predictor - Setup Guide

## Prerequisites

1. **Python 3.8+** installed on your system
2. **MySQL 8.0+** server running
3. **Git** (optional, for cloning the repository)

## Quick Start

### 1. Activate Virtual Environment

```bash
# On Windows (PowerShell)
.venv\Scripts\Activate.ps1

# On Windows (Command Prompt)
.venv\Scripts\activate.bat

# On macOS/Linux
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Database

**Option A: Use the setup script (Recommended)**
```bash
python setup_database.py
```

**Option B: Manual setup**
1. Create a MySQL database named `lung_cancer_db`
2. Import the SQL file: `mysql -u root -p lung_cancer_db < database/lung_cancer_db.sql`

### 4. Configure Database Connection

Update the database credentials in `config.py` or `app.py` if needed:
- Default: `user='root'`, `password='root'`
- Change these to match your MySQL setup

### 5. Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Troubleshooting

### Common Issues

1. **"Database connection error"**
   - Make sure MySQL server is running
   - Check if credentials in `config.py` are correct
   - Verify MySQL is accessible on localhost:3306

2. **"Module not found" errors**
   - Activate your virtual environment
   - Run `pip install -r requirements.txt`

3. **Port already in use**
   - Change the port in `app.py` or stop other services using port 5000

### Database Connection Issues

If you're having trouble with MySQL:

1. **Start MySQL service:**
   ```bash
   # Windows (as Administrator)
   net start mysql80
   
   # macOS
   brew services start mysql
   
   # Linux
   sudo systemctl start mysql
   ```

2. **Reset MySQL password:**
   ```bash
   mysql -u root -p
   ALTER USER 'root'@'localhost' IDENTIFIED BY 'your_new_password';
   ```

3. **Create a new user:**
   ```bash
   mysql -u root -p
   CREATE USER 'lungcancer'@'localhost' IDENTIFIED BY 'password123';
   GRANT ALL PRIVILEGES ON lung_cancer_db.* TO 'lungcancer'@'localhost';
   FLUSH PRIVILEGES;
   ```

## Project Structure

```
Lung_Cancer_Predictor/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── setup_database.py     # Database setup script
├── requirements.txt      # Python dependencies
├── database/            # Database files
├── model/               # ML models
├── static/              # CSS, JS, images
├── templates/           # HTML templates
└── README.md           # Project documentation
```

## Features

- ✅ User authentication (register/login)
- ✅ Lung cancer risk assessment
- ✅ Medical history tracking
- ✅ Modern glassmorphism UI
- ✅ Responsive design
- ✅ Database transaction management
- ✅ Concurrency control

## Support

If you encounter any issues:
1. Check the console output for error messages
2. Verify MySQL is running and accessible
3. Ensure all dependencies are installed
4. Check the database connection settings

## License

This project is for educational purposes. Please consult healthcare professionals for actual medical advice.
