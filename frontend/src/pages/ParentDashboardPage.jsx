import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  Award,
  BookCheck,
  Clock,
  Database,
  HardDrive,
  Lock,
  Save,
  ShieldCheck,
  Sparkles,
} from "lucide-react";
import { api } from "../services/api";
import { useAuth } from "../context/AuthContext";
import { useLibrary } from "../context/LibraryContext";
import AchievementBadge from "../components/AchievementBadge";

export default function ParentDashboardPage() {
  const { user, refreshUser } = useAuth();
  const { showToast } = useLibrary();

  const [overview, setOverview] = useState(null);
  const [storageStatus, setStorageStatus] = useState(null);
  const [loading, setLoading] = useState(false);

  const [childName, setChildName] = useState("");
  const [dailyGoal, setDailyGoal] = useState(20);
  const [narrationEnabled, setNarrationEnabled] = useState(true);
  const [safeModeOnly, setSafeModeOnly] = useState(true);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    api.getStorageStatus().then(setStorageStatus).catch(() => {});
  }, []);

  useEffect(() => {
    if (!user || (user.role !== "parent" && user.role !== "admin")) return;
    setLoading(true);
    api
      .getParentOverview()
      .then((data) => {
        setOverview(data);
        setChildName(data.parent.child_name || "Young Reader");
        setDailyGoal(data.parent.daily_goal_minutes || 20);
        setNarrationEnabled(Boolean(data.parent.narration_enabled));
        setSafeModeOnly(Boolean(data.parent.safe_mode_only));
      })
      .finally(() => setLoading(false));
  }, [user]);

  const handleSaveSettings = async (e) => {
    e.preventDefault();
    setSaving(true);
    try {
      await api.updateParentSettings({
        child_name: childName,
        daily_goal_minutes: Number(dailyGoal),
        narration_enabled: narrationEnabled,
        safe_mode_only: safeModeOnly,
      });
      await refreshUser();
      showToast("Parent & privacy settings saved!", "success");
    } catch (err) {
      showToast(err.message || "Failed to update settings", "warning");
    } finally {
      setSaving(false);
    }
  };

  if (!user || (user.role !== "parent" && user.role !== "admin")) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-16 text-center space-y-6">
        <div className="w-16 h-16 rounded-3xl bg-sky-soft text-navy mx-auto flex items-center justify-center">
          <Lock className="w-8 h-8" />
        </div>
        <h1 className="font-display text-3xl sm:text-4xl font-bold text-navy">
          Parent Account Area
        </h1>
        <p className="text-navy-soft">
          {user && user.role === "child"
            ? "This section is protected for parents and guardians. Sign in with a Parent Account to manage reading goals and privacy controls."
            : "Sign in with a Parent Account to view reading duration, completed stories, favourite genres, and safety controls."}
        </p>
        <div className="flex flex-wrap items-center justify-center gap-3">
          <Link
            to="/auth"
            className="px-7 py-3.5 rounded-full bg-navy hover:bg-navy-soft text-white font-bold shadow-card"
          >
            Sign In with Parent Account
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-10">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <span className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-emerald-700">
            <ShieldCheck className="w-4 h-4" /> Parent & Family Controls
          </span>
          <h1 className="font-display text-3xl sm:text-4xl font-bold text-navy mt-1">
            Parent Dashboard
          </h1>
          <p className="text-sm text-navy-soft">
            Tracking reading progress and privacy preferences for{" "}
            <strong className="text-navy">{childName || "Young Reader"}</strong>.
          </p>
        </div>

        {storageStatus && (
          <div className="flex flex-wrap gap-2">
            <span className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white border border-[#EDE4D3] text-xs font-bold text-navy">
              <Database className="w-3.5 h-3.5 text-muted-purple" />
              DB:{" "}
              {storageStatus.database_backend === "supabase_postgresql"
                ? "Supabase PostgreSQL"
                : "Local SQLite Dev"}
            </span>
            <span className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-white border border-[#EDE4D3] text-xs font-bold text-navy">
              <HardDrive className="w-3.5 h-3.5 text-warm-orange" />
              Storage:{" "}
              {storageStatus.storage_backend === "cloudflare_r2"
                ? "Cloudflare R2"
                : "Local Static Dev"}
            </span>
          </div>
        )}
      </div>

      {loading || !overview ? (
        <div className="grid grid-cols-1 sm:grid-cols-4 gap-4">
          {[1, 2, 3, 4].map((i) => (
            <div
              key={i}
              className="h-28 rounded-3xl bg-white border border-[#EDE4D3] animate-pulse"
            />
          ))}
        </div>
      ) : (
        <>
          {/* Summary Stats */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
            <StatCard
              icon={Clock}
              label="Total Reading Time"
              value={`${overview.stats.total_minutes_read} mins`}
              bg="bg-sky-soft"
              color="text-sky-accent"
            />
            <StatCard
              icon={BookCheck}
              label="Completed Comics"
              value={`${overview.stats.completed_comics_count} / ${overview.stats.total_catalog_comics}`}
              bg="bg-[#DCF5E8]"
              color="text-emerald-700"
            />
            <StatCard
              icon={Sparkles}
              label="Stories in Progress"
              value={String(overview.stats.in_progress_count)}
              bg="bg-soft-lavender"
              color="text-muted-purple"
            />
            <StatCard
              icon={Award}
              label="Earned Badges"
              value={String(overview.stats.achievements_count)}
              bg="bg-sun-soft"
              color="text-warm-orange"
            />
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
            {/* Reading Activity & Categories */}
            <div className="lg:col-span-7 space-y-6">
              <div className="bg-white rounded-3xl border border-[#EDE4D3] shadow-card p-6 space-y-4">
                <h2 className="font-display text-xl font-bold text-navy">
                  Reading Activity by Comic
                </h2>
                {overview.reading_progress.length === 0 ? (
                  <p className="text-sm text-navy-soft">
                    No reading sessions recorded yet.
                  </p>
                ) : (
                  <div className="space-y-4">
                    {overview.reading_progress.map((item) => {
                      const pct = Math.round(
                        (item.current_page / (item.comic?.page_count || 18)) * 100
                      );
                      return (
                        <div
                          key={item.id}
                          className="p-4 rounded-2xl bg-cream border border-[#EDE4D3] space-y-2"
                        >
                          <div className="flex items-center justify-between gap-2">
                            <div>
                              <h3 className="font-display font-bold text-navy">
                                {item.comic?.title}
                              </h3>
                              <p className="text-xs text-ink-muted">
                                {item.comic?.category} · {item.minutes_read} mins read
                              </p>
                            </div>
                            <span
                              className={`text-xs font-bold px-3 py-1 rounded-full ${
                                item.completed
                                  ? "bg-[#DCF5E8] text-emerald-800"
                                  : "bg-soft-yellow text-navy"
                              }`}
                            >
                              {item.completed
                                ? "Completed"
                                : `Page ${item.current_page}/${item.comic?.page_count}`}
                            </span>
                          </div>
                          <div className="h-2 bg-[#EAE0CE] rounded-full overflow-hidden">
                            <div
                              className="h-full bg-warm-orange rounded-full"
                              style={{ width: `${pct}%` }}
                            />
                          </div>
                        </div>
                      );
                    })}
                  </div>
                )}
              </div>

              <div className="bg-white rounded-3xl border border-[#EDE4D3] shadow-card p-6 space-y-4">
                <h2 className="font-display text-xl font-bold text-navy">
                  Favourite Categories
                </h2>
                {overview.favourite_categories.length === 0 ? (
                  <p className="text-sm text-navy-soft">
                    Categories will appear as your child explores stories.
                  </p>
                ) : (
                  <div className="flex flex-wrap gap-2.5">
                    {overview.favourite_categories.map((cat) => (
                      <div
                        key={cat.category}
                        className="px-4 py-2 rounded-2xl bg-soft-lavender text-navy text-sm font-bold flex items-center gap-2"
                      >
                        <span>{cat.category}</span>
                        <span className="px-2 py-0.5 rounded-full bg-white text-xs text-muted-purple">
                          {cat.score}
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>

            {/* Settings & Privacy Controls */}
            <div className="lg:col-span-5 space-y-6">
              <form
                onSubmit={handleSaveSettings}
                className="bg-white rounded-3xl border border-[#EDE4D3] shadow-card p-6 space-y-5"
              >
                <h2 className="font-display text-xl font-bold text-navy">
                  Account & Privacy Controls
                </h2>

                <div className="space-y-1.5">
                  <label className="text-xs font-bold text-navy-soft uppercase tracking-wider">
                    Child Reader Name
                  </label>
                  <input
                    type="text"
                    value={childName}
                    onChange={(e) => setChildName(e.target.value)}
                    className="w-full px-4 py-2.5 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-semibold text-navy"
                  />
                </div>

                <div className="space-y-1.5">
                  <label className="text-xs font-bold text-navy-soft uppercase tracking-wider">
                    Daily Reading Goal ({dailyGoal} minutes)
                  </label>
                  <input
                    type="range"
                    min={10}
                    max={60}
                    step={5}
                    value={dailyGoal}
                    onChange={(e) => setDailyGoal(Number(e.target.value))}
                    className="w-full accent-warm-orange"
                  />
                </div>

                <label className="flex items-center justify-between gap-3 p-3.5 rounded-2xl bg-cream border border-[#EDE4D3] cursor-pointer">
                  <div>
                    <p className="text-sm font-bold text-navy">
                      Enable Audio Narration
                    </p>
                    <p className="text-xs text-ink-muted">
                      Allow read-aloud speech playback inside the 3D reader
                    </p>
                  </div>
                  <input
                    type="checkbox"
                    checked={narrationEnabled}
                    onChange={(e) => setNarrationEnabled(e.target.checked)}
                    className="w-5 h-5 accent-warm-orange"
                  />
                </label>

                <label className="flex items-center justify-between gap-3 p-3.5 rounded-2xl bg-cream border border-[#EDE4D3] cursor-pointer">
                  <div>
                    <p className="text-sm font-bold text-navy">
                      Child-Safe Mode Only
                    </p>
                    <p className="text-xs text-ink-muted">
                      Restricts catalog to curated ages 5–13 stories with zero external ads
                    </p>
                  </div>
                  <input
                    type="checkbox"
                    checked={safeModeOnly}
                    onChange={(e) => setSafeModeOnly(e.target.checked)}
                    className="w-5 h-5 accent-warm-orange"
                  />
                </label>

                <button
                  type="submit"
                  disabled={saving}
                  className="w-full inline-flex items-center justify-center gap-2 py-3 rounded-full bg-navy hover:bg-navy-soft text-white font-bold text-sm transition-colors disabled:opacity-50"
                >
                  <Save className="w-4 h-4" />
                  {saving ? "Saving..." : "Save Preferences"}
                </button>
              </form>

              {overview.achievements.length > 0 && (
                <div className="bg-white rounded-3xl border border-[#EDE4D3] shadow-card p-6 space-y-3">
                  <h3 className="font-display text-lg font-bold text-navy">
                    Recently Earned Badges
                  </h3>
                  <div className="space-y-2.5">
                    {overview.achievements.map((b) => (
                      <AchievementBadge key={b.id} badge={b} />
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        </>
      )}
    </div>
  );
}

function StatCard({ icon: Icon, label, value, bg, color }) {
  return (
    <div className="bg-white rounded-3xl border border-[#EDE4D3] shadow-card p-5 flex items-center gap-4">
      <div
        className={`w-12 h-12 rounded-2xl ${bg} ${color} flex items-center justify-center shrink-0`}
      >
        <Icon className="w-6 h-6" />
      </div>
      <div>
        <p className="font-display text-2xl font-bold text-navy">{value}</p>
        <p className="text-xs font-semibold text-ink-muted">{label}</p>
      </div>
    </div>
  );
}
