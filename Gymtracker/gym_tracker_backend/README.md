# GymTracker Backend API

A comprehensive Flask-based REST API for the GymTracker gym membership and wellness application.

## Features

- **User Authentication**: JWT-based authentication with role-based access control
- **Gym Management**: Create and manage gym businesses
- **Membership Tracking**: Handle gym memberships and subscriptions
- **Workout Logging**: Track workout sessions and exercises
- **Fitness Goals**: Set and monitor fitness objectives
- **Analytics**: Workout statistics and progress tracking

## Tech Stack

- **Framework**: Flask 3.x
- **Database**: SQLite (development) / PostgreSQL (production)
- **Authentication**: JWT tokens with Flask-JWT-Extended
- **Password Hashing**: bcrypt
- **CORS**: Flask-CORS for cross-origin requests
- **ORM**: SQLAlchemy

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd gym_tracker_backend
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python src/main.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/auth/profile` - Get user profile
- `PUT /api/auth/profile` - Update user profile
- `POST /api/auth/change-password` - Change password

### Gym Management
- `GET /api/gyms` - Get user's gyms
- `POST /api/gyms` - Create new gym (gym owners only)
- `GET /api/gyms/{id}` - Get gym details
- `PUT /api/gyms/{id}` - Update gym (gym owners only)
- `GET /api/gyms/{id}/members` - Get gym members (gym owners only)

### Memberships
- `GET /api/memberships` - Get user memberships
- `POST /api/gyms/{id}/memberships` - Create membership
- `PUT /api/memberships/{id}` - Update membership

### Workouts
- `GET /api/workouts` - Get user workouts
- `POST /api/workouts` - Create workout session
- `GET /api/workouts/{id}` - Get workout details
- `PUT /api/workouts/{id}` - Update workout
- `DELETE /api/workouts/{id}` - Delete workout
- `GET /api/stats` - Get workout statistics

### Fitness Goals
- `GET /api/goals` - Get user fitness goals
- `POST /api/goals` - Create fitness goal
- `PUT /api/goals/{id}` - Update fitness goal

## Database Models

### User
- Authentication and profile information
- Role-based access (member, gym_owner, trainer, admin)
- Social login support (Google, Facebook)

### Gym
- Gym business information
- Owner relationship
- Member management

### Membership
- User-gym relationships
- Subscription details and status
- Payment tracking

### WorkoutSession
- Workout logging
- Exercise tracking
- Performance metrics

### FitnessGoal
- Goal setting and tracking
- Progress monitoring
- Achievement milestones

## Environment Variables

Create a `.env` file in the root directory:

```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
DATABASE_URL=sqlite:///app.db
FLASK_ENV=development
```

## Development

The application uses SQLite for development. The database file is created automatically at `src/database/app.db`.

For production deployment, update the `DATABASE_URL` environment variable to use PostgreSQL or another production database.

## Security Features

- Password hashing with bcrypt
- JWT token authentication
- CORS protection
- Input validation and sanitization
- Role-based access control

## Testing

Run the development server and test endpoints using curl or a tool like Postman:

```bash
# Health check
curl http://localhost:5000/api/health

# Register user
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "password": "password123"}'
```

## Deployment

1. Update `requirements.txt` with all dependencies:
```bash
pip freeze > requirements.txt
```

2. Configure production database
3. Set environment variables for production
4. Deploy to your preferred hosting platform

## License

This project is licensed under the MIT License.

