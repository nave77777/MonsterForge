/**
 * MonsterForge Privacy & Legal Center — web module entry point.
 * The main app imports routes and the global consent banner from here only.
 */
import { lazy } from 'react';
import { Route } from 'react-router-dom';
import { RequireAuth } from './pages/AuthPages';

const Auth = () => import('./pages/AuthPages');
const LoginPage = lazy(() => Auth().then((m) => ({ default: m.LoginPage })));
const SignupPage = lazy(() => Auth().then((m) => ({ default: m.SignupPage })));
const ForgotPasswordPage = lazy(() => Auth().then((m) => ({ default: m.ForgotPasswordPage })));
const ResetPasswordPage = lazy(() => Auth().then((m) => ({ default: m.ResetPasswordPage })));
const SettingsPage = lazy(() => import('./pages/SettingsPage').then((m) => ({ default: m.SettingsPage })));
const LegalCenterPage = lazy(() => import('./pages/LegalPages').then((m) => ({ default: m.LegalCenterPage })));
const LegalDocPage = lazy(() => import('./pages/LegalPages').then((m) => ({ default: m.LegalDocPage })));
const CommunityPage = lazy(() => import('./pages/CommunityPages').then((m) => ({ default: m.CommunityPage })));
const CreatorPage = lazy(() => import('./pages/CommunityPages').then((m) => ({ default: m.CreatorPage })));
const ReportPage = lazy(() => import('./pages/CommunityPages').then((m) => ({ default: m.ReportPage })));
const AdminPage = lazy(() => import('./pages/AdminPage').then((m) => ({ default: m.AdminPage })));

/** Full-screen auth routes (outside the site shell). */
export const authRoutes = [
  <Route key="login" path="/login" element={<LoginPage />} />,
  <Route key="signup" path="/signup" element={<SignupPage />} />,
  <Route key="forgot" path="/forgot-password" element={<ForgotPasswordPage />} />,
  <Route key="reset" path="/reset-password" element={<ResetPasswordPage />} />,
];

/** Routes rendered inside the site shell. */
export const shellRoutes = [
  <Route key="settings" path="/settings/:tab?" element={<RequireAuth><SettingsPage /></RequireAuth>} />,
  <Route key="legal" path="/legal" element={<LegalCenterPage />} />,
  <Route key="legal-doc" path="/legal/:slug" element={<LegalDocPage />} />,
  <Route key="legal-ver" path="/legal/:slug/v/:versionId" element={<LegalDocPage />} />,
  <Route key="community" path="/community" element={<CommunityPage />} />,
  <Route key="creator" path="/u/:username" element={<CreatorPage />} />,
  <Route key="report" path="/report" element={<ReportPage />} />,
  <Route key="admin" path="/admin/:tab?" element={<RequireAuth><AdminPage /></RequireAuth>} />,
];

export { CookieBanner } from './components/CookieBanner';
export { RequireAuth } from './pages/AuthPages';
export { useAuth } from './services/auth';
export { useConsent } from './consent/useConsent';
export { PublishDialog, ReportDialog } from './components/Dialogs';
