import { useState, useEffect } from 'react';
import { useAuth } from '../hooks/useAuth.jsx';
import { apiClient } from '../lib/api.jsx';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { Progress } from '@/components/ui/progress';
import { 
  Users, 
  Dumbbell, 
  Target, 
  TrendingUp, 
  Calendar,
  Activity,
  Award,
  Clock
} from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line } from 'recharts';

const Dashboard = () => {
  const { user, isGymOwner, isMember } = useAuth();
  const [stats, setStats] = useState(null);
  const [workouts, setWorkouts] = useState([]);
  const [goals, setGoals] = useState([]);
  const [memberships, setMemberships] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      setLoading(true);
      
      if (isMember) {
        // Load member dashboard data
        const [workoutStats, recentWorkouts, userGoals, userMemberships] = await Promise.all([
          apiClient.getWorkoutStats(),
          apiClient.getWorkouts({ limit: 5 }),
          apiClient.getFitnessGoals(),
          apiClient.getMemberships(),
        ]);
        
        setStats(workoutStats.stats);
        setWorkouts(recentWorkouts.workouts || []);
        setGoals(userGoals.goals || []);
        setMemberships(userMemberships.memberships || []);
      } else if (isGymOwner) {
        // Load gym owner dashboard data
        const [gyms] = await Promise.all([
          apiClient.getGyms(),
        ]);
        
        // For now, just set basic data
        setStats({ total_members: 0, total_revenue: 0 });
      }
    } catch (error) {
      console.error('Failed to load dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString();
  };

  const getGoalProgress = (goal) => {
    if (!goal.target_value || !goal.current_value) return 0;
    return Math.min((goal.current_value / goal.target_value) * 100, 100);
  };

  if (loading) {
    return (
      <div className="space-y-6">
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          {[...Array(4)].map((_, i) => (
            <Card key={i} className="animate-pulse">
              <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <div className="h-4 bg-muted rounded w-20"></div>
                <div className="h-4 w-4 bg-muted rounded"></div>
              </CardHeader>
              <CardContent>
                <div className="h-8 bg-muted rounded w-16 mb-2"></div>
                <div className="h-3 bg-muted rounded w-24"></div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Welcome Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">
            Welcome back, {user?.first_name}!
          </h1>
          <p className="text-muted-foreground">
            {isGymOwner ? 'Manage your gym and track member progress' : 'Track your fitness journey and achieve your goals'}
          </p>
        </div>
        <div className="flex items-center space-x-2">
          <Badge variant="secondary" className="capitalize">
            {user?.role?.replace('_', ' ')}
          </Badge>
        </div>
      </div>

      {/* Stats Cards */}
      {isMember && stats && (
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Total Workouts</CardTitle>
              <Dumbbell className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stats.total_workouts || 0}</div>
              <p className="text-xs text-muted-foreground">
                Last 30 days
              </p>
            </CardContent>
          </Card>
          
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Total Duration</CardTitle>
              <Clock className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{Math.round((stats.total_duration_minutes || 0) / 60)}h</div>
              <p className="text-xs text-muted-foreground">
                {stats.total_duration_minutes || 0} minutes total
              </p>
            </CardContent>
          </Card>
          
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Calories Burned</CardTitle>
              <Activity className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stats.total_calories_burned || 0}</div>
              <p className="text-xs text-muted-foreground">
                Avg: {Math.round(stats.average_calories || 0)} per workout
              </p>
            </CardContent>
          </Card>
          
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Active Goals</CardTitle>
              <Target className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{goals.filter(g => g.status === 'active').length}</div>
              <p className="text-xs text-muted-foreground">
                {goals.filter(g => g.status === 'completed').length} completed
              </p>
            </CardContent>
          </Card>
        </div>
      )}

      <div className="grid gap-6 md:grid-cols-2">
        {/* Recent Workouts */}
        {isMember && (
          <Card>
            <CardHeader>
              <CardTitle>Recent Workouts</CardTitle>
              <CardDescription>Your latest training sessions</CardDescription>
            </CardHeader>
            <CardContent>
              {workouts.length > 0 ? (
                <div className="space-y-4">
                  {workouts.slice(0, 5).map((workout) => (
                    <div key={workout.id} className="flex items-center justify-between p-3 border rounded-lg">
                      <div>
                        <p className="font-medium">{workout.name}</p>
                        <p className="text-sm text-muted-foreground">
                          {formatDate(workout.date)} • {workout.duration_minutes || 0} min
                        </p>
                      </div>
                      <Badge variant="outline" className="capitalize">
                        {workout.workout_type}
                      </Badge>
                    </div>
                  ))}
                  <Button variant="outline" className="w-full">
                    View All Workouts
                  </Button>
                </div>
              ) : (
                <div className="text-center py-6">
                  <Dumbbell className="h-12 w-12 text-muted-foreground mx-auto mb-4" />
                  <p className="text-muted-foreground">No workouts yet</p>
                  <Button className="mt-2">Log Your First Workout</Button>
                </div>
              )}
            </CardContent>
          </Card>
        )}

        {/* Fitness Goals */}
        {isMember && (
          <Card>
            <CardHeader>
              <CardTitle>Fitness Goals</CardTitle>
              <CardDescription>Track your progress towards your targets</CardDescription>
            </CardHeader>
            <CardContent>
              {goals.length > 0 ? (
                <div className="space-y-4">
                  {goals.filter(g => g.status === 'active').slice(0, 3).map((goal) => (
                    <div key={goal.id} className="space-y-2">
                      <div className="flex items-center justify-between">
                        <p className="font-medium capitalize">{goal.goal_type.replace('_', ' ')}</p>
                        <span className="text-sm text-muted-foreground">
                          {Math.round(getGoalProgress(goal))}%
                        </span>
                      </div>
                      <Progress value={getGoalProgress(goal)} className="h-2" />
                      <p className="text-xs text-muted-foreground">
                        {goal.current_value || 0} / {goal.target_value || 0}
                        {goal.target_date && ` • Due ${formatDate(goal.target_date)}`}
                      </p>
                    </div>
                  ))}
                  <Button variant="outline" className="w-full">
                    View All Goals
                  </Button>
                </div>
              ) : (
                <div className="text-center py-6">
                  <Target className="h-12 w-12 text-muted-foreground mx-auto mb-4" />
                  <p className="text-muted-foreground">No goals set yet</p>
                  <Button className="mt-2">Set Your First Goal</Button>
                </div>
              )}
            </CardContent>
          </Card>
        )}

        {/* Memberships */}
        {isMember && (
          <Card>
            <CardHeader>
              <CardTitle>Your Memberships</CardTitle>
              <CardDescription>Active gym memberships</CardDescription>
            </CardHeader>
            <CardContent>
              {memberships.length > 0 ? (
                <div className="space-y-4">
                  {memberships.map((membership) => (
                    <div key={membership.id} className="flex items-center justify-between p-3 border rounded-lg">
                      <div>
                        <p className="font-medium">{membership.gym?.name || 'Gym'}</p>
                        <p className="text-sm text-muted-foreground">
                          {membership.membership_type} • ${membership.monthly_fee}/month
                        </p>
                      </div>
                      <Badge 
                        variant={membership.status === 'active' ? 'default' : 'secondary'}
                        className="capitalize"
                      >
                        {membership.status}
                      </Badge>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="text-center py-6">
                  <Users className="h-12 w-12 text-muted-foreground mx-auto mb-4" />
                  <p className="text-muted-foreground">No active memberships</p>
                  <Button className="mt-2">Find a Gym</Button>
                </div>
              )}
            </CardContent>
          </Card>
        )}

        {/* Quick Actions */}
        <Card>
          <CardHeader>
            <CardTitle>Quick Actions</CardTitle>
            <CardDescription>Common tasks and shortcuts</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid gap-2">
              {isMember && (
                <>
                  <Button className="justify-start" variant="ghost">
                    <Dumbbell className="mr-2 h-4 w-4" />
                    Log Workout
                  </Button>
                  <Button className="justify-start" variant="ghost">
                    <Target className="mr-2 h-4 w-4" />
                    Set New Goal
                  </Button>
                  <Button className="justify-start" variant="ghost">
                    <Calendar className="mr-2 h-4 w-4" />
                    Schedule Session
                  </Button>
                </>
              )}
              {isGymOwner && (
                <>
                  <Button className="justify-start" variant="ghost">
                    <Users className="mr-2 h-4 w-4" />
                    Manage Members
                  </Button>
                  <Button className="justify-start" variant="ghost">
                    <TrendingUp className="mr-2 h-4 w-4" />
                    View Analytics
                  </Button>
                  <Button className="justify-start" variant="ghost">
                    <Award className="mr-2 h-4 w-4" />
                    Create Program
                  </Button>
                </>
              )}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

export default Dashboard;

