import { lazy, Suspense, useEffect } from 'react';
import { BrowserRouter, Link, Route, Routes } from 'react-router-dom';
import { Skull } from 'lucide-react';
import { AppShell } from './components/AppShell';
import { EmptyState, Spinner, Toaster } from './components/ui';
import { HomePage } from './pages/HomePage';
import { authRoutes, CookieBanner, RequireAuth, shellRoutes, useAuth } from './privacy';

const ForgePage = lazy(() => import('./pages/ForgePage').then((m) => ({ default: m.ForgePage })));
const VaultPage = lazy(() => import('./pages/VaultPage').then((m) => ({ default: m.VaultPage })));
const PartsPage = lazy(() => import('./pages/PartsPage').then((m) => ({ default: m.PartsPage })));
const WorkshopPage = lazy(() => import('./pages/WorkshopPage').then((m) => ({ default: m.WorkshopPage })));

const Loading = () => (
  <div className="page-center">
    <Spinner />
  </div>
);

function NotFound() {
  return (
    <div className="page-center">
      <EmptyState icon={Skull} title="This passage leads nowhere" action={<Link className="btn btn--primary" to="/">Back to the workshop</Link>}>
        The page you were looking for has wandered off.
      </EmptyState>
    </div>
  );
}

export function App() {
  const refresh = useAuth((s) => s.refresh);
  useEffect(() => {
    void refresh();
  }, [refresh]);
  return (
    <BrowserRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <Suspense fallback={<Loading />}>
        <Routes>
          <Route path="/forge" element={<ForgePage />} />
          <Route path="/forge/:id" element={<ForgePage />} />
          {authRoutes}
          <Route element={<AppShell />}>
            <Route index element={<HomePage />} />
            <Route path="/vault" element={<RequireAuth><VaultPage /></RequireAuth>} />
            <Route path="/parts" element={<PartsPage />} />
            <Route path="/workshop" element={<RequireAuth><WorkshopPage /></RequireAuth>} />
            {shellRoutes}
            <Route path="*" element={<NotFound />} />
          </Route>
        </Routes>
      </Suspense>
      <Toaster />
      <CookieBanner />
    </BrowserRouter>
  );
}
