# StudySpaces - Tutorial

This tutorial guides you through setting up and using **StudySpaces**, an app for discovering and sharing study spaces at universities and local communities.

## Prerequisites
- Python 3.6+
- Flask (preinstalled or install via `pip install flask flask-login`)
- SQLite (preinstalled with Python)

## Setup
1. **Clone the repository** (or download the source code):
   ```bash
   git clone https://github.com/fairyfemirins/studyspaces.git
   cd studyspaces
   ```

2. **Run the app**:
   ```bash
   python app.py
   ```

3. **Open the app**:
   - Visit `http://localhost:5000` in your browser.

## Features
### 1. User Authentication
- **Login**: Use the mock credentials:
  - Username: `user1`
  - Password: `password`
- **Logout**: Click "Logout" in the navigation bar.

### 2. Discover Study Spaces
- Browse a list of nearby study spaces on the homepage.
- Click "View Details" to see more information about a space.

### 3. Add a Study Space
1. Click "Add a Space" on the homepage.
2. Fill in the space details (name, description, address, latitude, longitude, Wi-Fi quality, noise level, power outlets).
3. Click "Add Space".

### 4. Add a Review
1. Click "View Details" on a space listing.
2. Fill in your rating and comment.
3. Click "Add Review".

## How It Works
- **Database**: SQLite stores users, spaces, reviews, and photos.
- **Authentication**: Flask-Login manages user sessions.
- **Mock Data**: The app includes mock data for testing.

## Limitations
- **Geolocation**: Mock data for testing (no GPS integration).
- **Photos**: No cloud storage for photos (local storage only).
- **Maps**: Static map images (no interactive maps).

## Future Enhancements
- **Mobile Apps**: iOS/Android support.
- **Interactive Maps**: Google Maps or Mapbox integration.
- **Cloud Storage**: AWS S3 for photo storage.
- **Social Features**: User followings and recommendations.