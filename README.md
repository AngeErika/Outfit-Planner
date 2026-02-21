# Outfit Planner 🎀

A full-stack web application for managing personal wardrobes, creating outfit combinations, and organizing clothing items. Built with Flask (Python) backend and vanilla JavaScript frontend.

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [Database Configuration](#database-configuration)
- [Frontend Documentation](#frontend-documentation)
- [Backend API Documentation](#backend-api-documentation)
  - [Users API](#users-api)
  - [Clothes API](#clothes-api)
  - [Outfits API](#outfits-api)
  - [Wardrobe API](#wardrobe-api)
  - [Outfit Items API](#outfit-items-api)
- [Database Schema](#database-schema)
- [Usage Guide](#usage-guide)
- [Technologies Used](#technologies-used)

## Overview

Outfit Planner is a web-based application that helps users organize their clothing items, build their virtual wardrobe, and create outfit combinations. The application features user authentication, clothing management, automatic outfit generation, and a personalized wardrobe system.

## Features

### User Management
- ✅ User registration and login system
- ✅ User profile with name, email, birth date, and gender
- ✅ User account management (create, update, delete)
- ✅ Session-based authentication

### Clothing Management
- ✅ View all available clothing items
- ✅ Detailed clothing information (name, category, subcategory, color, brand)
- ✅ Search and filter clothing by multiple criteria
- ✅ Delete clothing items

### Wardrobe System
- ✅ Personal wardrobe for each user
- ✅ Add clothing items to personal wardrobe
- ✅ Remove items from wardrobe
- ✅ View wardrobe items

### Outfit Creation
- ✅ Automatic outfit generation from available clothing
- ✅ View saved outfits
- ✅ Outfit details with all clothing items
- ✅ Save generated outfits to wardrobe
- ✅ Delete outfits
- ✅ Search and filter outfits by style and season

## Project Structure

```
OutfitPlannerpy/
├── OutfitplannerBackend/
│   └── OutfitPlannerApp.py          # Flask backend application
├── OutfitPlannerFrontend/
│   ├── static/
│   │   ├── OPScript.js              # Frontend JavaScript
│   │   └── OPStyle.css              # Styling and layout
│   └── templates/
│       └── OPIndex.html             # Main HTML page
├── OutfitPlannerEnvironment/        # Python virtual environment
├── OPInerpreter/                    # Python interpreter
└── README.md                        # This file
```

## Setup & Installation

### Quick Start (Automated Setup)

For a quick automated setup, run:
```bash
chmod +x setup.sh
./setup.sh
```

Then follow the on-screen instructions.

### Prerequisites
- **Python 3.x** - Backend runtime
- **MySQL Server** - Database (localhost:3306)
- **pip** - Python package manager
- **Git** - Version control (for cloning from GitHub)
- **Modern web browser** - For the frontend interface

### Installation Steps

1. **Clone or navigate to the project directory:**
```bash
cd OutfitPlannerpy
```

2. **Set up Python virtual environment (optional but recommended):**
```bash
python3 -m venv OutfitPlannerEnvironment
source OutfitPlannerEnvironment/bin/activate  # On Windows: OutfitPlannerEnvironment\Scripts\activate
```

3. **Install required Python packages:**
```bash
pip install flask flask-cors pymysql
```

4. **Configure your MySQL database** (see [Database Configuration](#database-configuration))

5. **Create the database and tables** (see [Database Schema](#database-schema))

6. **Update database credentials** in `OutfitplannerBackend/OutfitPlannerApp.py`:
```python
def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="your_password",  # Change this!
        database="OutfitPlanner",
        port=3306
    )
```

7. **Run the application:**
```bash
python OutfitplannerBackend/OutfitPlannerApp.py
```

8. **Access the application:**
   - Open your browser and navigate to: `http://localhost:5001`
   - The server runs on `http://0.0.0.0:5001` (accessible on all network interfaces)

## Database Configuration

Update the database connection details in `OutfitplannerBackend/OutfitPlannerApp.py`:

```python
def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="your_password",  # Change this to your MySQL password
        database="OutfitPlanner",
        port=3306,
        cursorclass=pymysql.cursors.DictCursor
    )
```

## Frontend Documentation

The frontend is a Single Page Application (SPA) with multiple views managed by JavaScript.

### File Structure

#### `OPIndex.html` - Main HTML Template
Contains 5 main sections:
1. **Home** - Login/logout, quick actions
2. **Clothing** - Browse all clothing items
3. **Wardrobe** - User's personal wardrobe
4. **Outfits** - Generate and view outfits
5. **Users** - User management

#### `OPScript.js` - Frontend JavaScript
**Key Functions:**

**Page Management:**
- `showPage(pageId, button)` - Navigate between pages
- Automatically loads data when switching pages

**User Management:**
- `loadUsersForLogin()` - Populate user dropdown
- `loginUser()` - Handle user login
- `logoutUser()` - Handle user logout
- `fetchUsers()` - Load all users
- `addUser()` - Create new user account
- `deleteUser(userId)` - Delete user account
- `toggleUserList()` - Show/hide users list

**Clothing Management:**
- `fetchClothes()` - Load all clothing items
- `deleteClothing(id)` - Remove clothing item
- `addToWardrobe(clothingId)` - Add item to user's wardrobe

**Wardrobe Management:**
- `fetchWardrobe()` - Load user's wardrobe
- Requires user to be logged in

**Outfit Management:**
- `generateOutfit()` - Create random outfit from available items
- `saveOutfit(outfitId)` - Save outfit items to wardrobe
- `fetchSavedOutfits()` - Load all saved outfits
- `viewOutfit(outfitNo)` - View outfit details
- `deleteOutfit(outfitNo)` - Delete outfit

**Global Variables:**
- `currentUser` - Currently logged in user ID
- `currentUserName` - Current user's name
- `isLoggedIn` - Login status
- `allUsers` - Array of all users

#### `OPStyle.css` - Styling
**Design Features:**
- Gradient background (peach to pink)
- Pink-themed color scheme (#ffafcc)
- Responsive grid layout for cards
- Rounded corners and soft shadows
- Hover effects on buttons
- Mobile-friendly design

**Key Classes:**
- `.page` / `.active-page` - Page visibility control
- `.card` - White content containers
- `.clothing-grid` / `.outfit-grid` - Grid layouts
- `.clothing-card` / `.outfit-card` / `.user-card` - Item cards
- `.user-forms` - Form styling
- `.loading` / `.error` - Status messages

### User Flow

1. **First Visit:**
   - User sees Home page with login form
   - Can select existing user or create new account

2. **After Login:**
   - Welcome message displayed
   - Quick action buttons enabled
   - Wardrobe becomes accessible

3. **Browse Clothing:**
   - View all available clothing items
   - See details (category, color, brand)
   - Delete items (if needed)

4. **Manage Wardrobe:**
   - Add items from clothing catalog
   - View personal collection
   - Remove items

5. **Create Outfits:**
   - Generate random outfit combinations
   - View generated outfit details
   - Save outfit items to wardrobe
   - Browse saved outfits
   - View/delete outfit details

## Backend API Documentation

The backend provides RESTful API endpoints for managing users, clothing, outfits, and wardrobes.

**Base URL:** `http://localhost:5001`

### Users API

#### Get All Users
```http
GET /users
```

**Response:**
```json
[
  {
    "userId": 1,
    "userName": "John Doe",
    "userEmail": "john@example.com",
    "birthDate": "1990-01-15",
    "gender": "Male"
  }
]
```

#### Add User
```http
POST /users
Content-Type: application/json
```

**Request Body:**
```json
{
  "userName": "Jane Smith",
  "userEmail": "jane@example.com",
  "birthDate": "1995-03-20",
  "gender": "Female"
}
```

**Response:**
```json
{
  "message": "A new bomb shell enters the villa!"
}
```

#### Update User
```http
PUT /users/{user_id}
Content-Type: application/json
```

**Request Body:**
```json
{
  "userName": "Jane Doe",
  "userEmail": "jane.doe@example.com",
  "birthDate": "1995-03-20",
  "gender": "Female"
}
```

**Response:**
```json
{
  "message": "Bombshell updated successfully!"
}
```

#### Delete User
```http
DELETE /users/{user_id}
```

**Response:**
```json
{
  "message": "Bye-bye loser!"
}
```

#### Search/Filter Users
```http
GET /users/search?q={keyword}&gender={gender}
```

**Query Parameters:**
- `q` (optional): Search keyword (searches in userName and gender)
- `gender` (optional): Filter by gender

**Example:**
```
GET /users/search?q=john&gender=Male
```

---

### Clothes API

#### Get All Clothes
```http
GET /clothes
```

**Response:**
```json
[
  {
    "clothingId": 1,
    "clothingName": "Blue Jeans",
    "category": "Jeans",
    "subCategory": "Skinny",
    "color": "Blue",
    "brand": "Levi's"
  }
]
```

#### Get Categories
```http
GET /categories
```

**Response:**
```json
["T-shirt", "Jeans", "Dress", "Shoes", "Bag", "Jumper"]
```

#### Add Clothing Item
```http
POST /clothes
Content-Type: application/json
```

**Request Body:**
```json
{
  "clothingName": "Black Leather Jacket",
  "category": "Jacket",
  "subCategory": "Leather",
  "color": "Black",
  "brand": "Zara"
}
```

**Response:**
```json
{
  "message": "Clothing item added successfully!"
}
```

#### Update Clothing Item
```http
PUT /clothes/{clothing_id}
Content-Type: application/json
```

**Request Body:**
```json
{
  "clothingName": "Updated Name",
  "category": "Updated Category",
  "subCategory": "Updated SubCategory",
  "color": "Updated Color",
  "brand": "Updated Brand"
}
```

**Response:**
```json
{
  "message": "Clothing item updated successfully!"
}
```

#### Delete Clothing Item
```http
DELETE /clothes/{clothing_id}
```

**Response:**
```json
{
  "message": "the item was ugly anyway."
}
```

#### Search/Filter Clothes
```http
GET /clothes/search?q={keyword}&category={category}&color={color}&brand={brand}
```

**Query Parameters:**
- `q` (optional): Search keyword (searches across all fields)
- `category` (optional): Filter by category
- `color` (optional): Filter by color
- `brand` (optional): Filter by brand

**Example:**
```
GET /clothes/search?q=blue&category=Jeans
```

---

### Outfits API

#### Get All Outfits
```http
GET /outfits
```

**Response:**
```json
[
  {
    "outfitNo": 1,
    "outfitName": "Summer Casual",
    "created_date": "2026-02-21 10:30:00"
  }
]
```

#### Get Outfit Details
```http
GET /outfits/{outfit_no}
```

**Response:**
```json
{
  "outfitNo": 1,
  "outfitName": "Summer Casual",
  "style": "Casual",
  "season": "Summer",
  "created_date": "2026-02-21 10:30:00",
  "items": [
    {
      "clothingId": 1,
      "clothingName": "White T-shirt",
      "category": "T-shirt",
      "subCategory": "Basic",
      "color": "White",
      "brand": "H&M"
    }
  ]
}
```

#### Get User's Outfits
```http
GET /users/{user_id}/outfits
```

**Response:**
```json
[
  {
    "outfitNo": 1,
    "outfitName": "Summer Look",
    "style": "Casual",
    "season": "Summer",
    "created_date": "2026-02-21 10:30:00"
  }
]
```

#### Create Outfit
```http
POST /outfits
Content-Type: application/json
```

**Request Body:**
```json
{
  "outfitName": "Evening Wear",
  "style": "Formal",
  "season": "Winter"
}
```

**Response:**
```json
{
  "message": "Outfit created successfully!",
  "outfitNo": 5
}
```

#### Generate Random Outfit
```http
POST /generate-outfit
```

Automatically creates an outfit with random items from categories: T-shirt, Jumper, Jeans, Dress, Bag, Shoes.

**Response:**
```json
{
  "message": "Outfit created!",
  "outfit_id": 5,
  "items": {
    "T-shirt": {...},
    "Jeans": {...}
  }
}
```

#### Update Outfit
```http
PUT /outfits/{outfit_no}
Content-Type: application/json
```

**Request Body:**
```json
{
  "outfitName": "Updated Name",
  "style": "Smart Casual",
  "season": "Spring"
}
```

**Response:**
```json
{
  "message": "that outfit is pretty gorg!"
}
```

#### Save Outfit
```http
POST /save-outfit/{outfit_id}
```

**Response:**
```json
{
  "message": "Outfit saved successfully!"
}
```

#### Delete Outfit
```http
DELETE /outfits/{outfit_no}
```

Deletes the outfit and all associated outfit items.

**Response:**
```json
{
  "message": "that outfit was ugly anyway."
}
```

#### Search/Filter Outfits
```http
GET /outfits/search?q={keyword}&season={season}&style={style}
```

**Query Parameters:**
- `q` (optional): Search keyword (searches in outfitName, style, season)
- `season` (optional): Filter by season
- `style` (optional): Filter by style

**Example:**
```
GET /outfits/search?season=Summer&style=Casual
```

---

### Wardrobe API

Manages the many-to-many relationship between users and clothing items.

#### Get User's Wardrobe
```http
GET /wardrobe/{user_id}
```

**Response:**
```json
[
  {
    "clothingId": 1,
    "clothingName": "Blue Jeans",
    "category": "Jeans",
    "color": "Blue"
  }
]
```

#### Add Item to Wardrobe
```http
POST /wardrobe
Content-Type: application/json
```

**Request Body:**
```json
{
  "userId": 1,
  "clothingId": 5
}
```

**Response:**
```json
{
  "message": "Clothing added to wardrobe!"
}
```

**Error Responses:**
- 400: Missing userId or clothingId
- 404: User or clothing item not found

#### Remove Item from Wardrobe
```http
DELETE /wardrobe
Content-Type: application/json
```

**Request Body:**
```json
{
  "userId": 1,
  "clothingId": 5
}
```

**Response:**
```json
{
  "message": "Clothing removed from wardrobe."
}
```

---

### Outfit Items API

Manages the many-to-many relationship between outfits and clothing items.

#### Get Outfit Items
```http
GET /outfitItems/{outfit_no}
```

**Response:**
```json
[
  {
    "clothingId": 1,
    "clothingName": "White T-shirt",
    "category": "T-shirt",
    "color": "White"
  }
]
```

#### Add Item to Outfit
```http
POST /outfitItems
Content-Type: application/json
```

**Request Body:**
```json
{
  "outfitNo": 1,
  "clothingId": 3
}
```

**Response:**
```json
{
  "message": "Clothing added to outfit!"
}
```

#### Remove Item from Outfit
```http
DELETE /outfitItems
Content-Type: application/json
```

**Request Body:**
```json
{
  "outfitNo": 1,
  "clothingId": 3
}
```

**Response:**
```json
{
  "message": "Clothing removed from outfit."
}
```

---

## Error Handling

### Common HTTP Status Codes

- `200 OK`: Successful GET request
- `201 Created`: Successful POST request (resource created)
- `400 Bad Request`: Missing or invalid data
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Database or server error

### Error Response Format

```json
{
  "error": "Error message description"
}
```

---

## Database Schema

### Tables

#### userProfile
```sql
CREATE TABLE userProfile (
    userId INT PRIMARY KEY AUTO_INCREMENT,
    userName VARCHAR(255) NOT NULL,
    userEmail VARCHAR(255) NOT NULL UNIQUE,
    birthDate DATE NOT NULL,
    gender VARCHAR(50)
);
```

#### clothingItem
```sql
CREATE TABLE clothingItem (
    clothingId INT PRIMARY KEY AUTO_INCREMENT,
    clothingName VARCHAR(255) NOT NULL,
    category VARCHAR(100),
    subCategory VARCHAR(100),
    color VARCHAR(50),
    brand VARCHAR(100)
);
```

#### outfit
```sql
CREATE TABLE outfit (
    outfitNo INT PRIMARY KEY AUTO_INCREMENT,
    outfitName VARCHAR(255),
    style VARCHAR(100),
    season VARCHAR(50),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### wardrobe (junction table)
```sql
CREATE TABLE wardrobe (
    userId INT,
    clothingId INT,
    PRIMARY KEY (userId, clothingId),
    FOREIGN KEY (userId) REFERENCES userProfile(userId) ON DELETE CASCADE,
    FOREIGN KEY (clothingId) REFERENCES clothingItem(clothingId) ON DELETE CASCADE
);
```

#### outfitItem (junction table)
```sql
CREATE TABLE outfitItem (
    outfitNo INT,
    clothingId INT,
    PRIMARY KEY (outfitNo, clothingId),
    FOREIGN KEY (outfitNo) REFERENCES outfit(outfitNo) ON DELETE CASCADE,
    FOREIGN KEY (clothingId) REFERENCES clothingItem(clothingId) ON DELETE CASCADE
);
```

---

## Usage Guide

### Getting Started

1. **Start the Backend Server:**
   ```bash
   python OutfitplannerBackend/OutfitPlannerApp.py
   ```
   Server will run on `http://localhost:5001`

2. **Access the Application:**
   - Open browser: `http://localhost:5001`
   - You'll see the home page with login options

3. **Create Your First Account:**
   - Click "Create New Account" button
   - Fill in the form with:
     - Pseudo (username)
     - Email
     - Birth date
     - Gender
   - Click "Add User"

4. **Login:**
   - Select your username from dropdown
   - Click "Login"
   - You're now logged in!

### Using the Application

#### Viewing Clothing
1. Click "Clothing" in navigation
2. Browse all available clothing items
3. See details like category, color, and brand

#### Managing Your Wardrobe
1. Click "Wardrobe" in navigation
2. View items you've added to your personal collection
3. Add items from the Clothing page
4. Remove items you no longer want

#### Creating Outfits
1. Click "Outfits" in navigation
2. Click "Generate Outfit" button
3. System randomly selects items from different categories:
   - T-shirt, Jumper, Jeans, Dress, Bag, Shoes
4. Review the generated outfit
5. Click "Save This Outfit" to add items to your wardrobe
6. View all saved outfits below

#### Managing Users
1. Click "Users" in navigation
2. Click "Show Users" to see all accounts
3. Create new users or delete existing ones
4. Only administrators should access this section

### Tips
- Always login before accessing wardrobe features
- Generate multiple outfits to find the perfect combination
- The system automatically checks for duplicate items in wardrobe
- Use the search/filter features in the API for advanced queries

---

## GitHub Deployment

### Cloning from GitHub

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/OutfitPlannerpy.git
   cd OutfitPlannerpy
   ```

2. **Run the setup script:**
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

3. **Configure database:**
   - Edit `config.py` with your credentials
   - Import the schema:
     ```bash
     mysql -u root -p < schema.sql
     ```

4. **Start the application:**
   ```bash
   source venv/bin/activate
   python OutfitplannerBackend/OutfitPlannerApp.py
   ```

### Publishing to GitHub

1. **Initialize Git repository:**
   ```bash
   git init
   ```

2. **Add files:**
   ```bash
   git add .
   git commit -m "Initial commit: Outfit Planner application"
   ```

3. **Create repository on GitHub** (via web interface)

4. **Connect and push:**
   ```bash
   git remote add origin https://github.com/yourusername/OutfitPlannerpy.git
   git branch -M main
   git push -u origin main
   ```

### Repository Structure

The repository includes:
- ✅ `.gitignore` - Excludes sensitive files and dependencies
- ✅ `README.md` - Complete documentation
- ✅ `requirements.txt` - Python dependencies
- ✅ `LICENSE` - MIT License
- ✅ `CONTRIBUTING.md` - Contribution guidelines
- ✅ `schema.sql` - Database schema with sample data
- ✅ `config.example.py` - Configuration template
- ✅ `setup.sh` - Automated setup script
- ✅ `.github/workflows/ci.yml` - GitHub Actions CI/CD

### GitHub Actions CI/CD

The project includes automated testing via GitHub Actions:
- Runs on push to `main` or `develop` branches
- Runs on pull requests
- Sets up MySQL service
- Installs dependencies
- Runs database setup
- Lints code with flake8
- Checks formatting with black

---

## Technologies Used

### Backend
- **Flask 2.x** - Python web framework
- **Flask-CORS** - Cross-Origin Resource Sharing support
- **PyMySQL** - MySQL database connector
- **Python 3.x** - Programming language

### Frontend
- **HTML5** - Page structure
- **CSS3** - Styling and layout
  - Gradients and animations
  - Responsive grid layout
  - Flexbox for alignment
- **Vanilla JavaScript (ES6+)** - Frontend logic
  - Async/Await for API calls
  - Fetch API for HTTP requests
  - DOM manipulation
  - Event handling

### Database
- **MySQL 8.0+** - Relational database
  - InnoDB storage engine
  - Foreign key constraints
  - CASCADE delete operations
  - AUTO_INCREMENT primary keys

### Development Tools
- **PyCharm / VS Code** - IDE
- **MySQL Workbench** - Database management
- **Postman** - API testing
- **Chrome DevTools** - Frontend debugging

---

## CORS Configuration

CORS is enabled for all routes to allow frontend-backend communication:
```python
CORS(app, resources={
    r"/static/*": {"origins": "*"},
    r"/api/*": {"origins": "*"}
})
```

**Note:** In production, restrict origins to your specific domain.

---

## Running in Production

For production deployment, consider these improvements:

### Security
1. Change `debug=False` in Flask app
2. Use environment variables for database credentials:
   ```python
   import os
   password = os.getenv('DB_PASSWORD')
   ```
3. Restrict CORS to specific domains
4. Implement proper authentication with JWT or sessions
5. Add input validation and sanitization
6. Enable HTTPS with SSL certificates
7. Use password hashing for user accounts

### Performance
1. Use a production WSGI server:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5001 OutfitPlannerApp:app
   ```
2. Enable database connection pooling
3. Add caching (Redis, Memcached)
4. Minify CSS and JavaScript
5. Use CDN for static assets

### Reliability
1. Set up database backups
2. Implement error logging (e.g., Sentry)
3. Add health check endpoints
4. Use Docker for containerization
5. Set up monitoring and alerts

---

## API Testing

You can test the API using curl or Postman:

```bash
# Get all users
curl http://localhost:5001/users

# Create a user
curl -X POST http://localhost:5001/users \
  -H "Content-Type: application/json" \
  -d '{"userName":"Test","userEmail":"test@example.com","birthDate":"2000-01-01","gender":"Female"}'

# Get all clothes
curl http://localhost:5001/clothes

# Generate outfit
curl -X POST http://localhost:5001/generate-outfit

# Search clothes
curl "http://localhost:5001/clothes/search?q=blue&category=Jeans"
```

---

## Troubleshooting

### Database Connection Error
- Check MySQL server is running: `mysql.server status`
- Verify credentials in `get_db_connection()`
- Ensure database `OutfitPlanner` exists
- Check port 3306 is available

### CORS Errors
- Check Flask-CORS is installed
- Verify CORS configuration in `OutfitPlannerApp.py`
- Clear browser cache

### Static Files Not Loading
- Verify paths in Flask app configuration
- Check `static_folder` and `template_folder` paths
- Ensure files exist in correct directories

### Frontend Not Updating
- Hard refresh browser (Cmd+Shift+R or Ctrl+Shift+R)
- Check browser console for JavaScript errors
- Verify API endpoints are responding

---

## Future Enhancements

Potential features to add:
- 🔐 Password-based authentication
- 📸 Image upload for clothing items
- 🎨 Color matching algorithm
- 🌤️ Weather-based outfit suggestions
- 👥 Social sharing of outfits
- 📊 Wardrobe statistics and analytics
- 🏷️ Tags and favorites system
- 📱 Mobile app (React Native / Flutter)
- 🔍 Advanced search with filters
- 💬 User reviews and ratings

---

## License

This project is for educational purposes (VTYS devoir - Database Systems course).

---

## Contact & Support

For questions or issues, please contact the development team.

**Project:** Outfit Planner  
**Course:** Veri Tabanı Sistemleri (Database Systems)  
**Year:** 2025-2026
