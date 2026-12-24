import React, { Suspense, lazy } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout';

const DashboardPage = lazy(() => import('./pages/DashboardPage'));
const JobsPage = lazy(() => import('./pages/JobsPage'));
const JobDetailsPage = lazy(() => import('./pages/JobDetailsPage'));
const SimulationPage = lazy(() => import('./pages/SimulationPage'));
const ProfilePage = lazy(() => import('./pages/ProfilePage'));
const FeedbackPage = lazy(() => import('./pages/FeedbackPage'));
const LoginPage = lazy(() => import('./pages/LoginPage'));
const SignupPage = lazy(() => import('./pages/SignupPage'));
const LandingPage = lazy(() => import('./pages/LandingPage'));
const LevelOverviewPage = lazy(() => import('./pages/LevelOverviewPage'));
const NotificationsPage = lazy(() => import('./pages/NotificationsPage'));
const ForgotPasswordPage = lazy(() => import('./pages/ForgotPasswordPage'));
const ResetPasswordPage = lazy(() => import('./pages/ResetPasswordPage'));
const CodeExplanationPage = lazy(() => import('./pages/CodeExplanationPage'));
const SanitizeSimulation = lazy(() => import('./components/simulation/SanitizeSimulation'));
const ToDoFeatureSimulation = lazy(() => import('./components/simulation/ToDoFeatureSimulation'));
const RestApiSimulation = lazy(() => import('./components/simulation/RestApiSimulation'));
const DBSimulation = lazy(() => import('./components/simulation/DBSimulation'));
const SystemDesignSimulation = lazy(() => import('./components/simulation/SystemDesignSimulation'));
const AboutPage = lazy(() => import('./pages/AboutPage'));
const TermsPage = lazy(() => import('./pages/TermsPage'));
const PrivacyPage = lazy(() => import('./pages/PrivacyPage'));
const SupportPage = lazy(() => import('./pages/SupportPage'));

const PageLoader = () => (
  <div className="min-h-screen flex items-center justify-center bg-slate-50 dark:bg-navy">
    <div className="w-10 h-10 border-4 border-primary/20 border-t-primary rounded-full animate-spin" />
  </div>
);

function App() {
  return (
    <Router>
      <Suspense fallback={<PageLoader />}>
        <Routes>
          {/* Public Routes */}
          <Route path="/" element={<LandingPage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/signup" element={<SignupPage />} />
          <Route path="/forgot-password" element={<ForgotPasswordPage />} />
          <Route path="/reset-password" element={<ResetPasswordPage />} />
          <Route path="/about" element={<AboutPage />} />
          <Route path="/terms" element={<TermsPage />} />
          <Route path="/privacy" element={<PrivacyPage />} />
          <Route path="/support" element={<SupportPage />} />

          {/* Protected Routes (App Layout) */}
          <Route element={<Layout />}>
            <Route path="/dashboard" element={<DashboardPage />} />
            <Route path="/jobs" element={<JobsPage />} />
            <Route path="/jobs/:jobId" element={<JobDetailsPage />} />
            <Route path="/jobs/:jobId/:level/overview" element={<LevelOverviewPage />} />
            {/* Specialized Simulation Routes (Must come before generic) */}
            <Route path="/simulation/:jobId/:level/explanation" element={<CodeExplanationPage />} />
            <Route path="/simulation/:jobId/:level/sanitize" element={<SanitizeSimulation />} />
            <Route path="/simulation/:jobId/:level/todo-feature" element={<ToDoFeatureSimulation />} />
            <Route path="/simulation/:jobId/:level/rest-api" element={<RestApiSimulation />} />
            <Route path="/simulation/:jobId/:level/db-simulation" element={<DBSimulation />} />
            <Route path="/simulation/:jobId/:level/system-design" element={<SystemDesignSimulation />} />

            {/* Generic Simulation Routes */}
            <Route path="/simulation/:simId/:level/feedback" element={<FeedbackPage />} />
            <Route path="/simulation/:simId/:level" element={<SimulationPage />} />
            <Route path="/simulation/:simId/feedback" element={<FeedbackPage />} />
            <Route path="/profile" element={<ProfilePage />} />
            <Route path="/notifications" element={<NotificationsPage />} />
          </Route>
        </Routes>
      </Suspense>
    </Router>
  );
}


export default App;
