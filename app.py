from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import sqlite3
import uuid
import hashlib

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key'

# Mock data mode
MOCK_DATA_MODE = True

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize SQLite database
conn = sqlite3.connect('studyspaces.db', check_same_thread=False)
cursor = conn.cursor()

# Create tables
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS spaces (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT,
        address TEXT NOT NULL,
        latitude REAL,
        longitude REAL,
        wifi_quality INTEGER CHECK(wifi_quality BETWEEN 1 AND 5),
        noise_level INTEGER CHECK(noise_level BETWEEN 1 AND 5),
        power_outlets BOOLEAN DEFAULT FALSE,
        user_id TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS reviews (
        id TEXT PRIMARY KEY,
        space_id TEXT NOT NULL,
        user_id TEXT NOT NULL,
        rating INTEGER CHECK(rating BETWEEN 1 AND 5),
        comment TEXT,
        FOREIGN KEY (space_id) REFERENCES spaces (id),
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS photos (
        id TEXT PRIMARY KEY,
        space_id TEXT NOT NULL,
        user_id TEXT NOT NULL,
        photo_url TEXT NOT NULL,
        FOREIGN KEY (space_id) REFERENCES spaces (id),
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
''')
conn.commit()

# Mock data
if MOCK_DATA_MODE:
    cursor.execute("INSERT OR IGNORE INTO users (id, username, password_hash, email) VALUES (?, ?, ?, ?)",
                  ('1', 'user1', hashlib.sha256('password'.encode()).hexdigest(), 'user1@example.com'))
    
    cursor.execute("""
        INSERT OR IGNORE INTO spaces (id, name, description, address, latitude, longitude, wifi_quality, noise_level, power_outlets, user_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, ('1', 'University Library', 'Quiet library with Wi-Fi and power outlets.', '123 University Ave', 40.7128, -74.0060, 5, 1, True, '1'))
    
    cursor.execute("""
        INSERT OR IGNORE INTO spaces (id, name, description, address, latitude, longitude, wifi_quality, noise_level, power_outlets, user_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, ('2', 'Community Center', 'Spacious community center with Wi-Fi.', '456 Main St', 40.7128, -73.9960, 4, 3, True, '1'))
    
    cursor.execute("INSERT OR IGNORE INTO reviews (id, space_id, user_id, rating, comment) VALUES (?, ?, ?, ?, ?)",
                  ('1', '1', '1', 5, 'Perfect for studying!'))
    
    conn.commit()

# User class for Flask-Login
class User(UserMixin):
    def __init__(self, id, username, password_hash, email):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.email = email

@login_manager.user_loader
def load_user(user_id):
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    if user:
        return User(id=user[0], username=user[1], password_hash=user[2], email=user[3])
    return None

# Routes
@app.route('/')
def homepage():
    cursor.execute("SELECT * FROM spaces")
    spaces = cursor.fetchall()
    return render_template('index.html', spaces=spaces)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        cursor.execute("SELECT * FROM users WHERE username = ? AND password_hash = ?", (username, password_hash))
        user = cursor.fetchone()
        
        if user:
            user_obj = User(id=user[0], username=user[1], password_hash=user[2], email=user[3])
            login_user(user_obj)
            return redirect(url_for('homepage'))
        else:
            flash('Invalid username or password')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('homepage'))

@app.route('/add_space', methods=['GET', 'POST'])
@login_required
def add_space():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        address = request.form['address']
        latitude = request.form['latitude']
        longitude = request.form['longitude']
        wifi_quality = request.form['wifi_quality']
        noise_level = request.form['noise_level']
        power_outlets = 'power_outlets' in request.form
        
        cursor.execute("""
            INSERT INTO spaces (id, name, description, address, latitude, longitude, wifi_quality, noise_level, power_outlets, user_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (str(uuid.uuid4()), name, description, address, latitude, longitude, wifi_quality, noise_level, power_outlets, current_user.id))
        conn.commit()
        return redirect(url_for('homepage'))
    return render_template('add_space.html')

@app.route('/space/<space_id>')
def space_details(space_id):
    cursor.execute("SELECT * FROM spaces WHERE id = ?", (space_id,))
    space = cursor.fetchone()
    
    cursor.execute("SELECT * FROM reviews WHERE space_id = ?", (space_id,))
    reviews = cursor.fetchall()
    
    return render_template('space.html', space=space, reviews=reviews)

@app.route('/add_review/<space_id>', methods=['POST'])
@login_required
def add_review(space_id):
    rating = request.form['rating']
    comment = request.form['comment']
    
    cursor.execute("INSERT INTO reviews (id, space_id, user_id, rating, comment) VALUES (?, ?, ?, ?, ?)",
                  (str(uuid.uuid4()), space_id, current_user.id, rating, comment))
    conn.commit()
    return redirect(url_for('space_details', space_id=space_id))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)