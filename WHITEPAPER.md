# StudySpaces - Technical Whitepaper

## 1. Problem Statement
Students, remote workers, and digital nomads struggle to find suitable study spaces outside of libraries and cafes. Existing solutions like Google Maps or Yelp lack **community-driven curation** and **study-specific filters** (e.g., noise level, Wi-Fi quality, power outlets).

## 2. Solution
**StudySpaces** is an app for discovering, creating, and reviewing study spaces. It focuses on:
- **Community-Driven Reviews**: Users share their experiences and rate spaces.
- **Study-Specific Filters**: Filter by noise level, Wi-Fi, power outlets, and more.
- **Local Focus**: Prioritize non-commercial spaces like university study rooms, community centers, and quiet parks.

## 3. Technical Design
### 3.1. Backend
- **Framework**: Flask (Python)
- **Database**: SQLite (for storing users, spaces, reviews, and photos)
- **Authentication**: Flask-Login

### 3.2. Frontend
- **Framework**: Bootstrap (HTML/CSS/JS)
- **Pages**:
  - **Homepage**: Map and list of nearby study spaces.
  - **Space Details**: View space details, reviews, and photos.
  - **Add Space**: Form to add a new study space.
  - **Dashboard**: User profile and contributions.

### 3.3. Database Schema
```sql
CREATE TABLE users (
    id TEXT PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
);

CREATE TABLE spaces (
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
);

CREATE TABLE reviews (
    id TEXT PRIMARY KEY,
    space_id TEXT NOT NULL,
    user_id TEXT NOT NULL,
    rating INTEGER CHECK(rating BETWEEN 1 AND 5),
    comment TEXT,
    FOREIGN KEY (space_id) REFERENCES spaces (id),
    FOREIGN KEY (user_id) REFERENCES users (id)
);

CREATE TABLE photos (
    id TEXT PRIMARY KEY,
    space_id TEXT NOT NULL,
    user_id TEXT NOT NULL,
    photo_url TEXT NOT NULL,
    FOREIGN KEY (space_id) REFERENCES spaces (id),
    FOREIGN KEY (user_id) REFERENCES users (id)
);
```

### 3.4. Amenity Filters
- **Approach**: Store amenities as integer/boolean fields in the `spaces` table.
- **Fallback**: Mock data mode for offline testing.

## 4. Implementation
### 4.1. Backend Logic
```python
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import sqlite3
import uuid

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key'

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

# Routes
@app.route('/')
def homepage():
    cursor.execute("SELECT * FROM spaces")
    spaces = cursor.fetchall()
    return render_template('index.html', spaces=spaces)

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
```

### 4.2. Frontend Templates
- **Homepage (`templates/index.html`)**: Map and list of nearby study spaces.
- **Space Details (`templates/space.html`)**: View space details, reviews, and photos.
- **Add Space (`templates/add_space.html`)**: Form to add a new study space.
- **Dashboard (`templates/dashboard.html`)**: User profile and contributions.

## 5. Limitations
- **Geolocation**: Mock data for testing (no GPS integration).
- **Photos**: No cloud storage for photos (local storage only).
- **Maps**: Static map images (no interactive maps).

## 6. Future Work
- **Mobile Apps**: iOS/Android support.
- **Interactive Maps**: Google Maps or Mapbox integration.
- **Cloud Storage**: AWS S3 for photo storage.
- **Social Features**: User followings and recommendations.