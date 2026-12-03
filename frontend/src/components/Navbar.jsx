import { useState } from "react";
import { Link, NavLink, useNavigate } from "react-router-dom";
import {
  BookOpen,
  Compass,
  Grid,
  Users,
  Bookmark,
  ShieldCheck,
  Menu,
  X,
  LogOut,
  Sparkles,
} from "lucide-react";
import { useAuth } from "../context/AuthContext";

const NAV_ITEMS = [
  { to: "/", label: "Home", icon: Sparkles },
  { to: "/explore", label: "Explore Comics", icon: Compass },
  { to: "/categories", label: "Categories", icon: Grid },
  { to: "/characters", label: "Characters", icon: Users },
  { to: "/library", label: "My Library", icon: Bookmark },
  { to: "/parent", label: "Parent Account", icon: ShieldCheck },
];

export default function Navbar() {
  const { user, logout } = useAuth();
  const [mobileOpen, setMobileOpen] = useState(false);
  const navigate = useNavigate();

  return (
    <header className="sticky top-0 z-40 bg-cream/90 backdrop-blur-md border-b border-[#EDE4D3]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between gap-4">
        {/* Brand Logo */}
        <Link
          to="/"
          className="flex items-center gap-2.5 group shrink-0"
          aria-label="KIDSCAPE Home"
        >
          <div className="w-11 h-11 rounded-2xl bg-warm-orange text-white flex items-center justify-center shadow-pill group-hover:scale-105 transition-transform">
            <BookOpen className="w-6 h-6" strokeWidth={2.3} />
          </div>
          <div>
            <span className="font-display text-2xl font-bold tracking-tight text-navy block leading-none">
              KIDSCAPE
            </span>
            <span className="text-[11px] font-semibold uppercase tracking-widest text-muted-purple">
              Digital Comics
            </span>
          </div>
        </Link>

        {/* Desktop Links */}
        <nav className="hidden lg:flex items-center gap-1">
          {NAV_ITEMS.map(({ to, label }) => (
            <NavLink
              key={to}
              to={to}
              end={to === "/"}
              className={({ isActive }) =>
                `px-3.5 py-2 rounded-full text-sm font-semibold transition-all ${
                  isActive
                    ? "bg-navy text-white shadow-sm"
                    : "text-navy-soft hover:bg-cream-deep hover:text-navy"
                }`
              }
            >
              {label}
            </NavLink>
          ))}
        </nav>

        {/* Account Controls */}
        <div className="hidden lg:flex items-center gap-2.5 shrink-0">
          {user ? (
            <div className="flex items-center gap-2.5">
              {user.role === "admin" && (
                <Link
                  to="/admin"
                  className="px-3.5 py-1.5 rounded-full bg-warm-orange text-white text-xs font-bold shadow-pill hover:bg-orange-hover"
                >
                  Admin Studio
                </Link>
              )}
              <Link
                to={
                  user.role === "admin"
                    ? "/admin"
                    : user.role === "parent"
                    ? "/parent"
                    : "/library"
                }
                className="flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-soft-lavender border border-lavender-mid text-navy text-sm font-semibold hover:bg-lavender-mid/60 transition-colors"
              >
                <span className="w-6 h-6 rounded-full bg-muted-purple text-white text-xs font-bold flex items-center justify-center">
                  {user.name.charAt(0).toUpperCase()}
                </span>
                <span>{user.name}</span>
                <span className="text-[10px] uppercase tracking-wider px-2 py-0.5 rounded-full bg-white/80 text-muted-purple">
                  {user.role}
                </span>
              </Link>
              <button
                onClick={() => {
                  logout();
                  navigate("/");
                }}
                className="p-2 rounded-full text-ink-muted hover:text-navy hover:bg-cream-deep transition-colors"
                title="Sign out"
              >
                <LogOut className="w-4 h-4" />
              </button>
            </div>
          ) : (
            <Link
              to="/auth"
              className="px-5 py-2 rounded-full text-sm font-bold text-white bg-warm-orange hover:bg-orange-hover shadow-pill transition-colors"
            >
              Sign In
            </Link>
          )}
        </div>

        {/* Mobile Toggle */}
        <button
          onClick={() => setMobileOpen((prev) => !prev)}
          className="lg:hidden p-2.5 rounded-2xl bg-white border border-[#E7DEC8] text-navy"
          aria-label="Toggle menu"
        >
          {mobileOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
        </button>
      </div>

      {/* Mobile Drawer */}
      {mobileOpen && (
        <div className="lg:hidden border-t border-[#EDE4D3] bg-cream px-4 py-4 space-y-2">
          {NAV_ITEMS.map(({ to, label, icon: Icon }) => (
            <NavLink
              key={to}
              to={to}
              end={to === "/"}
              onClick={() => setMobileOpen(false)}
              className={({ isActive }) =>
                `flex items-center gap-3 px-4 py-3 rounded-2xl text-sm font-semibold ${
                  isActive
                    ? "bg-navy text-white"
                    : "bg-white/80 text-navy-soft hover:bg-white"
                }`
              }
            >
              <Icon className="w-4 h-4" />
              {label}
            </NavLink>
          ))}
          <div className="pt-2 border-t border-[#EDE4D3] flex flex-col gap-2">
            {user ? (
              <button
                onClick={() => {
                  logout();
                  setMobileOpen(false);
                }}
                className="w-full py-2.5 rounded-2xl bg-cream-deep text-navy font-semibold text-sm"
              >
                Sign Out ({user.name})
              </button>
            ) : (
              <Link
                to="/auth"
                onClick={() => setMobileOpen(false)}
                className="w-full py-2.5 rounded-2xl bg-warm-orange text-white text-center font-bold text-sm"
              >
                Sign In / Create Account
              </Link>
            )}
          </div>
        </div>
      )}
    </header>
  );
}
