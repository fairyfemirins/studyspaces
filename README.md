# StudySpaces

**StudySpaces** is an app for finding, creating, and reviewing study spaces at universities and local communities. Discover quiet places with Wi-Fi, power outlets, and good vibes — or add your own favorite spot for others to find.

## Features
- **Discover Study Spaces**: Browse a map or list of nearby study spaces.
- **User Reviews**: Read and write reviews with ratings for noise level, Wi-Fi, and power outlets.
- **Amenity Filters**: Filter by Wi-Fi, power outlets, quietness, and more.
- **Add New Spaces**: Contribute your favorite study spots to the community.
- **Mock Data Mode**: Test the app offline with mock data.

## Technical Architecture
- **Backend**: Python + Flask
- **Database**: SQLite
- **Frontend**: Bootstrap
- **Authentication**: Flask-Login

## Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/fairyfemirins/studyspaces.git
   cd studyspaces
   ```
2. Set up a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # OR
   venv\Scripts\activate  # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open `http://localhost:5000` in your browser.

## License
MIT