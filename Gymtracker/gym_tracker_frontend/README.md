# GymTracker Frontend

A modern React-based web application for the GymTracker gym membership and wellness platform.

## Features

- **Authentication**: Secure login and registration with JWT tokens
- **Dashboard**: Role-specific dashboards for members and gym owners
- **Workout Tracking**: Log and monitor workout sessions
- **Goal Management**: Set and track fitness goals
- **Membership Management**: Handle gym memberships and subscriptions
- **Analytics**: Visual progress tracking and statistics
- **Responsive Design**: Works seamlessly on desktop and mobile devices

## Tech Stack

- **Framework**: React 18.x with Vite
- **Routing**: React Router DOM
- **Styling**: Tailwind CSS
- **UI Components**: shadcn/ui
- **Icons**: Lucide React
- **Charts**: Recharts
- **State Management**: React Context API
- **HTTP Client**: Fetch API

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd gym_tracker_frontend
```

2. Install dependencies:
```bash
pnpm install
# or
npm install
```

3. Start the development server:
```bash
pnpm run dev --host
# or
npm run dev -- --host
```

The application will be available at `http://localhost:5173`

## Project Structure

```
src/
├── components/          # Reusable UI components
│   ├── ui/             # shadcn/ui components
│   ├── auth/           # Authentication components
│   ├── Layout.jsx      # Main layout component
│   └── ProtectedRoute.jsx
├── hooks/              # Custom React hooks
│   └── useAuth.jsx     # Authentication hook
├── lib/                # Utility functions
│   └── api.jsx         # API client
├── pages/              # Page components
│   └── Dashboard.jsx   # Main dashboard
├── App.jsx             # Main app component
├── App.css             # Global styles
└── main.jsx            # Entry point
```

## Key Components

### Authentication
- **LoginForm**: User login with email/password
- **RegisterForm**: User registration with role selection
- **useAuth Hook**: Authentication state management
- **ProtectedRoute**: Route protection based on authentication

### Layout
- **Responsive Navigation**: Desktop sidebar and mobile menu
- **User Profile**: Avatar and dropdown menu
- **Role-based Menu**: Different navigation for members vs gym owners

### Dashboard
- **Statistics Cards**: Key metrics and progress indicators
- **Recent Activity**: Latest workouts and achievements
- **Quick Actions**: Common tasks and shortcuts
- **Goal Progress**: Visual progress tracking

## API Integration

The frontend communicates with the Flask backend API through the `apiClient` utility:

```javascript
import { apiClient } from '../lib/api.jsx';

// Example usage
const response = await apiClient.login({
  email: 'user@example.com',
  password: 'password123'
});
```

## Environment Configuration

Create a `.env` file in the root directory:

```env
VITE_API_BASE_URL=http://localhost:5000/api
```

## User Roles

### Member
- View personal dashboard with workout stats
- Log workout sessions and exercises
- Set and track fitness goals
- Manage gym memberships
- View progress analytics

### Gym Owner
- Manage gym business information
- View and manage gym members
- Access member analytics
- Handle membership subscriptions
- Create workout programs

### Trainer
- View assigned members
- Create workout plans
- Track member progress
- Communicate with members

## Responsive Design

The application is fully responsive and optimized for:
- **Desktop**: Full sidebar navigation and multi-column layouts
- **Tablet**: Collapsible navigation and adaptive layouts
- **Mobile**: Bottom navigation and single-column layouts

## Development

### Available Scripts

- `pnpm run dev` - Start development server
- `pnpm run build` - Build for production
- `pnpm run preview` - Preview production build
- `pnpm run lint` - Run ESLint

### Code Style

The project uses:
- ESLint for code linting
- Prettier for code formatting
- Tailwind CSS for styling
- Component-based architecture

## Building for Production

1. Build the application:
```bash
pnpm run build
```

2. The built files will be in the `dist/` directory

3. Deploy the `dist/` directory to your hosting platform

## Deployment Options

### Static Hosting
- Vercel
- Netlify
- GitHub Pages
- AWS S3 + CloudFront

### Full-Stack Deployment
- Copy built files to Flask backend's `static/` directory
- Deploy as a single application

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.

