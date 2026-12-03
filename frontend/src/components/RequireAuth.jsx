import { Navigate, useLocation } from "react-router-dom";
import { BookOpen } from "lucide-react";
import { useAuth } from "../context/AuthContext";

export default function RequireAuth({ children }) {
  const { user, loading } = useAuth();
  const location = useLocation();

  if (loading) {
    return (
      <div className="min-h-[60vh] flex flex-col items-center justify-center gap-3">
        <div className="w-12 h-12 rounded-2xl bg-warm-orange text-white flex items-center justify-center animate-bounce">
          <BookOpen className="w-6 h-6" />
        </div>
        <p className="font-display text-lg font-bold text-navy">
          Checking your KIDSCAPE library pass...
        </p>
      </div>
    );
  }

  if (!user) {
    return (
      <Navigate
        to="/auth"
        replace
        state={{
          from: location.pathname + location.search,
          notice:
            "Please sign in (or create an account first and then sign in) to read and explore all KIDSCAPE comics.",
        }}
      />
    );
  }

  return children;
}
