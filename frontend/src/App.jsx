import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { AuthProvider } from "./auth/AuthContext";
import ProtectedRoute from "./components/ProtectedRoute";

import Register from "./pages/Register";
import Login from "./pages/Login";
import ForgotPassword from "./pages/ForgotPassword";
import ResetPassword from "./pages/ResetPassword";
import Dashboard from "./pages/Dashboard";
import GoogleCallback from "./auth/GoogleCallback";
import SideBar from "./components/SideBar";
import Home from "./pages/Home";
import AudioList from "./pages/AudioList";
import VideoList from "./pages/VideoList";
import DocumentList from "./pages/DocumentList";
import Header from "./components/Header";
import Footer from "./components/Footer";

export default function App() {
  return (
    <><Header />
      <main className="max-w-7xl mx-auto px-6 py-8 grid grid-cols-1 md:grid-cols-4 gap-6 min-h-96">

        <SideBar />
        <Routes>
          {/* <Route path="/" element={<Navigate to="/dashboard" replace />} /> */}
          <Route path="/" element={<Home />} />
          <Route path="/register" element={<AuthProvider><Register /></AuthProvider>} />
          <Route path="/login" element={<AuthProvider><Login /></AuthProvider>} />
          <Route path="/forgot-password" element={<AuthProvider><ForgotPassword /></AuthProvider>} />
          <Route path="/reset-password/:token" element={<AuthProvider><ResetPassword /></AuthProvider>} />
          <Route path="/auth/callback" element={<AuthProvider><GoogleCallback /></AuthProvider>} />
          <Route path="/audios" element={<AudioList />}></Route>
          <Route path="/videos" element={<VideoList />}></Route>
          <Route path="/documents" element={<DocumentList />}></Route>
          <Route
            path="/dashboard"
            element={<AuthProvider>
              <ProtectedRoute>
                <Dashboard />
              </ProtectedRoute>
            </AuthProvider>} />
        </Routes>
      </main>
      <Footer />
    </>
  );
}
