import { useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { BookOpen, CheckCircle2 } from "lucide-react";
import { useAuth } from "../context/AuthContext";

export default function AuthPage() {
  const { login, register } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();

  const redirectNotice = location.state?.notice || "";
  const redirectPath = location.state?.from || "";

  const [mode, setMode] = useState("login"); // login | register
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [role, setRole] = useState("child");
  const [error, setError] = useState("");
  const [successMsg, setSuccessMsg] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [fieldsUnlocked, setFieldsUnlocked] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setSuccessMsg("");
    setSubmitting(true);
    try {
      if (mode === "register") {
        await register({ name, email, password, role, child_name: name });
        setMode("login");
        setPassword("");
        setName("");
        setSuccessMsg(
          "Account created! Please sign in with your email and password to unlock all comics."
        );
      } else {
        const user = await login(email, password);
        if (redirectPath && !redirectPath.startsWith("/auth")) {
          navigate(redirectPath, { replace: true });
        } else {
          navigate(
            user.role === "admin"
              ? "/admin"
              : user.role === "parent"
              ? "/parent"
              : "/explore"
          );
        }
      }
    } catch (err) {
      setError(err.message || "Authentication failed.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="max-w-lg mx-auto px-4 py-12 sm:py-16">
      <div className="bg-white rounded-4xl border border-[#EDE4D3] shadow-book p-6 sm:p-10 space-y-6">
        <div className="text-center space-y-2">
          <div className="w-12 h-12 rounded-2xl bg-warm-orange text-white mx-auto flex items-center justify-center shadow-pill">
            <BookOpen className="w-6 h-6" />
          </div>
          <h1 className="font-display text-3xl font-bold text-navy">
            {mode === "login" ? "Sign In to KIDSCAPE" : "Create Your Account"}
          </h1>
          <p className="text-sm text-navy-soft">
            {mode === "login"
              ? "Sign in with your account to explore, read, and download comics."
              : "Create an account first, then sign in to unlock the full comic library."}
          </p>
        </div>

        {redirectNotice && !successMsg && !error && (
          <div className="p-3.5 rounded-2xl bg-sky-soft border border-[#C6E2F9] text-xs font-semibold text-navy">
            {redirectNotice}
          </div>
        )}

        {successMsg && (
          <div className="p-3.5 rounded-2xl bg-[#DCF5E8] border border-emerald-200 text-xs font-semibold text-emerald-900 flex items-start gap-2">
            <CheckCircle2 className="w-4 h-4 text-emerald-700 shrink-0 mt-0.5" />
            <span>{successMsg}</span>
          </div>
        )}

        {/* Toggle Tabs */}
        <div className="grid grid-cols-2 bg-cream-deep p-1 rounded-full">
          <button
            type="button"
            onClick={() => {
              setMode("login");
              setEmail("");
              setPassword("");
              setError("");
            }}
            className={`py-2 rounded-full text-sm font-bold transition-colors ${
              mode === "login" ? "bg-white text-navy shadow-sm" : "text-ink-muted"
            }`}
          >
            Sign In
          </button>
          <button
            type="button"
            onClick={() => {
              setMode("register");
              setEmail("");
              setPassword("");
              setError("");
              setSuccessMsg("");
            }}
            className={`py-2 rounded-full text-sm font-bold transition-colors ${
              mode === "register" ? "bg-white text-navy shadow-sm" : "text-ink-muted"
            }`}
          >
            Create Account
          </button>
        </div>

        {error && (
          <div className="p-3.5 rounded-2xl bg-red-50 border border-red-200 text-xs font-semibold text-red-700">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} autoComplete="off" className="space-y-4">
          {mode === "register" && (
            <>
              <div className="space-y-1">
                <label className="text-xs font-bold text-navy-soft">Name</label>
                <input
                  type="text"
                  required
                  autoComplete="off"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  placeholder="Reader or Parent name"
                  className="w-full px-4 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-medium text-navy"
                />
              </div>

              <div className="space-y-1">
                <label className="text-xs font-bold text-navy-soft">
                  Account Type
                </label>
                <select
                  value={role}
                  onChange={(e) => setRole(e.target.value)}
                  className="w-full px-4 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-semibold text-navy"
                >
                  <option value="child">Child Reader Account</option>
                  <option value="parent">Parent / Guardian Account</option>
                </select>
              </div>
            </>
          )}

          <div className="space-y-1">
            <label className="text-xs font-bold text-navy-soft">Email</label>
            <input
              type="email"
              name="kidscape_login_email"
              required
              autoComplete="off"
              readOnly={!fieldsUnlocked}
              onFocus={() => setFieldsUnlocked(true)}
              onPointerDown={() => setFieldsUnlocked(true)}
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="Enter your email"
              className="w-full px-4 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-medium text-navy"
            />
          </div>

          <div className="space-y-1">
            <label className="text-xs font-bold text-navy-soft">Password</label>
            <input
              type="password"
              name="kidscape_login_password"
              required
              minLength={6}
              autoComplete="new-password"
              readOnly={!fieldsUnlocked}
              onFocus={() => setFieldsUnlocked(true)}
              onPointerDown={() => setFieldsUnlocked(true)}
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Enter your password"
              className="w-full px-4 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-medium text-navy"
            />
          </div>

          <button
            type="submit"
            disabled={submitting}
            className="w-full py-3.5 rounded-full bg-warm-orange hover:bg-orange-hover text-white font-bold text-sm shadow-pill transition-colors disabled:opacity-50"
          >
            {submitting
              ? "Please wait..."
              : mode === "login"
              ? "Sign In"
              : "Create KIDSCAPE Account"}
          </button>
        </form>
      </div>
    </div>
  );
}
