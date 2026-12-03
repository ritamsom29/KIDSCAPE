import { Link } from "react-router-dom";
import {
  Award,
  Bookmark,
  BookOpen,
  CheckCircle2,
  Clock,
  Heart,
  History,
  Play,
  Sparkles,
  Trash2,
} from "lucide-react";
import { api, resolveAssetUrl } from "../services/api";
import { useAuth } from "../context/AuthContext";
import { useLibrary } from "../context/LibraryContext";
import ComicCard from "../components/ComicCard";
import AchievementBadge from "../components/AchievementBadge";

const ALL_BADGES = [
  {
    code: "first_story",
    name: "First Story",
    description: "Completed your very first comic adventure!",
    icon: "Sparkles",
  },
  {
    code: "adventure_explorer",
    name: "Adventure Explorer",
    description: "Explored three or more comic worlds!",
    icon: "Compass",
  },
  {
    code: "story_collector",
    name: "Story Collector",
    description: "Completed all five magical KIDSCAPE stories!",
    icon: "BookOpenCheck",
  },
  {
    code: "super_reader",
    name: "Super Reader",
    description: "Read over 30 minutes across your library!",
    icon: "Trophy",
  },
  {
    code: "bookmark_buddy",
    name: "Bookmark Buddy",
    description: "Saved a favourite moment with a page bookmark.",
    icon: "BookmarkCheck",
  },
  {
    code: "heart_keeper",
    name: "Heart Keeper",
    description: "Added three comics to your Favourites shelf.",
    icon: "Heart",
  },
];

export default function MyLibraryPage() {
  const { user } = useAuth();
  const { summary, refreshLibrary, showToast } = useLibrary();

  if (!user) {
    return (
      <div className="max-w-3xl mx-auto px-4 py-16 text-center space-y-6">
        <div className="w-16 h-16 rounded-3xl bg-soft-lavender text-muted-purple mx-auto flex items-center justify-center">
          <BookOpen className="w-8 h-8" />
        </div>
        <h1 className="font-display text-3xl sm:text-4xl font-bold text-navy">
          Your Personal Comic Shelf Awaits
        </h1>
        <p className="text-navy-soft max-w-lg mx-auto">
          Sign in or create an account to save favourite comics, resume unfinished
          stories from your last page, bookmark fun scenes, and collect badges.
        </p>
        <div className="flex flex-wrap items-center justify-center gap-3">
          <Link
            to="/auth"
            className="px-7 py-3.5 rounded-full bg-warm-orange hover:bg-orange-hover text-white font-bold shadow-pill"
          >
            Sign In / Create Account
          </Link>
        </div>
      </div>
    );
  }

  const earnedCodes = new Set(
    (summary.achievements || []).map((a) => a.achievement_code)
  );

  const handleDeleteBookmark = async (bookmarkId) => {
    await api.deleteBookmark(bookmarkId);
    showToast("Bookmark removed", "info");
    refreshLibrary();
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-14">
      {/* Header */}
      <div className="bg-white rounded-4xl border border-[#EDE4D3] shadow-card p-6 sm:p-8 flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div className="space-y-1.5">
          <span className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-warm-orange">
            <Sparkles className="w-3.5 h-3.5" /> {user.name}'s Reading Space
          </span>
          <h1 className="font-display text-3xl sm:text-4xl font-bold text-navy">
            My Comic Library
          </h1>
          <p className="text-sm text-navy-soft">
            Pick up unfinished stories, revisit bookmarks, and track your earned
            badges.
          </p>
        </div>

        <div className="grid grid-cols-3 gap-3 sm:gap-4 shrink-0">
          <div className="rounded-2xl bg-sky-soft px-4 py-3 text-center">
            <p className="font-display text-2xl font-bold text-navy">
              {summary.currently_reading.length}
            </p>
            <p className="text-[11px] font-bold text-navy-soft">Reading</p>
          </div>
          <div className="rounded-2xl bg-[#DCF5E8] px-4 py-3 text-center">
            <p className="font-display text-2xl font-bold text-navy">
              {summary.completed_comics.length}
            </p>
            <p className="text-[11px] font-bold text-navy-soft">Completed</p>
          </div>
          <div className="rounded-2xl bg-sun-soft px-4 py-3 text-center">
            <p className="font-display text-2xl font-bold text-navy">
              {summary.achievements.length}
            </p>
            <p className="text-[11px] font-bold text-navy-soft">Badges</p>
          </div>
        </div>
      </div>

      {/* Continue / Currently Reading */}
      <section className="space-y-5">
        <h2 className="font-display text-2xl font-bold text-navy flex items-center gap-2">
          <Play className="w-5 h-5 text-warm-orange fill-warm-orange" />{" "}
          Currently Reading
        </h2>
        {summary.currently_reading.length === 0 ? (
          <div className="bg-white rounded-3xl p-8 border border-[#EDE4D3] flex flex-col sm:flex-row items-center justify-between gap-4">
            <p className="text-sm text-navy-soft">
              No comics in progress right now. Open any story to begin!
            </p>
            <Link
              to="/explore"
              className="px-5 py-2.5 rounded-full bg-warm-orange text-white text-sm font-bold"
            >
              Explore Comics
            </Link>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            {summary.currently_reading.map((item) => (
              <div
                key={item.id}
                className="bg-white rounded-3xl border border-[#EDE4D3] shadow-card p-5 flex items-center gap-4"
              >
                <img
                  src={resolveAssetUrl(item.comic?.cover_url)}
                  alt={item.comic?.title}
                  className="w-24 h-32 rounded-2xl object-cover shrink-0"
                />
                <div className="flex-1 min-w-0 space-y-2.5">
                  <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-soft-lavender text-muted-purple">
                    {item.comic?.category}
                  </span>
                  <h3 className="font-display text-xl font-bold text-navy truncate">
                    {item.comic?.title}
                  </h3>
                  <div className="w-full h-2 bg-cream-deep rounded-full overflow-hidden">
                    <div
                      className="h-full bg-warm-orange rounded-full"
                      style={{
                        width: `${Math.round(
                          (item.current_page / (item.comic?.page_count || 18)) * 100
                        )}%`,
                      }}
                    />
                  </div>
                  <div className="flex items-center justify-between pt-1">
                    <span className="text-xs font-semibold text-ink-muted">
                      Page {item.current_page} of {item.comic?.page_count}
                    </span>
                    <Link
                      to={`/read/${item.comic?.slug}?page=${item.current_page}`}
                      className="px-4 py-2 rounded-full bg-warm-orange text-white text-xs font-bold hover:bg-orange-hover"
                    >
                      Continue Reading
                    </Link>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </section>

      {/* Favourites */}
      <section className="space-y-5">
        <h2 className="font-display text-2xl font-bold text-navy flex items-center gap-2">
          <Heart className="w-5 h-5 text-warm-orange fill-warm-orange" />{" "}
          Favourite Comics
        </h2>
        {summary.favourites.length === 0 ? (
          <p className="text-sm text-navy-soft bg-white rounded-3xl p-6 border border-[#EDE4D3]">
            Tap the heart icon on any comic cover to keep your favourites here.
          </p>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {summary.favourites.map((c, idx) => (
              <ComicCard key={c.id} comic={c} index={idx} />
            ))}
          </div>
        )}
      </section>

      {/* Bookmarked Pages */}
      <section className="space-y-5">
        <h2 className="font-display text-2xl font-bold text-navy flex items-center gap-2">
          <Bookmark className="w-5 h-5 text-muted-purple" /> Bookmarked Pages
        </h2>
        {summary.bookmarks.length === 0 ? (
          <p className="text-sm text-navy-soft bg-white rounded-3xl p-6 border border-[#EDE4D3]">
            Use the Bookmark button inside the 3D reader to save your favourite scenes.
          </p>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {summary.bookmarks.map((bm) => (
              <div
                key={bm.id}
                className="bg-white rounded-3xl border border-[#EDE4D3] shadow-card p-4 flex items-center justify-between gap-3"
              >
                <div className="min-w-0">
                  <p className="font-display font-bold text-navy truncate">
                    {bm.comic?.title}
                  </p>
                  <p className="text-xs font-bold text-warm-orange">
                    Page {bm.page_number}
                  </p>
                  {bm.note && (
                    <p className="text-xs text-navy-soft truncate mt-0.5">
                      {bm.note}
                    </p>
                  )}
                </div>
                <div className="flex items-center gap-2 shrink-0">
                  <Link
                    to={`/read/${bm.comic?.slug}?page=${bm.page_number}`}
                    className="px-3.5 py-2 rounded-full bg-soft-lavender text-muted-purple text-xs font-bold hover:bg-lavender-mid"
                  >
                    Jump
                  </Link>
                  <button
                    onClick={() => handleDeleteBookmark(bm.id)}
                    className="p-2 rounded-full text-ink-muted hover:text-red-600 hover:bg-red-50"
                    title="Delete bookmark"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </section>

      {/* Completed Comics & Reading History */}
      <section className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div className="space-y-4">
          <h2 className="font-display text-2xl font-bold text-navy flex items-center gap-2">
            <CheckCircle2 className="w-5 h-5 text-emerald-600" /> Completed Comics
          </h2>
          {summary.completed_comics.length === 0 ? (
            <p className="text-sm text-navy-soft bg-white rounded-3xl p-6 border border-[#EDE4D3]">
              Finish reading a full comic book to celebrate it here!
            </p>
          ) : (
            <div className="space-y-3">
              {summary.completed_comics.map((item) => (
                <Link
                  key={item.id}
                  to={`/comics/${item.comic?.slug}`}
                  className="bg-white rounded-2xl border border-[#EDE4D3] p-4 flex items-center gap-4 hover:shadow-card transition-shadow"
                >
                  <img
                    src={resolveAssetUrl(item.comic?.cover_url)}
                    alt={item.comic?.title}
                    className="w-14 h-20 rounded-xl object-cover"
                  />
                  <div className="flex-1 min-w-0">
                    <h3 className="font-display font-bold text-navy truncate">
                      {item.comic?.title}
                    </h3>
                    <p className="text-xs text-emerald-700 font-bold mt-0.5">
                      Completed · {item.comic?.page_count} pages
                    </p>
                  </div>
                </Link>
              ))}
            </div>
          )}
        </div>

        <div className="space-y-4">
          <h2 className="font-display text-2xl font-bold text-navy flex items-center gap-2">
            <History className="w-5 h-5 text-sky-accent" /> Reading History
          </h2>
          {summary.history.length === 0 ? (
            <p className="text-sm text-navy-soft bg-white rounded-3xl p-6 border border-[#EDE4D3]">
              Your recent comic adventures will appear here.
            </p>
          ) : (
            <div className="space-y-3">
              {summary.history.map((item) => (
                <div
                  key={item.id}
                  className="bg-white rounded-2xl border border-[#EDE4D3] p-4 flex items-center justify-between gap-4"
                >
                  <div className="min-w-0">
                    <p className="font-display font-bold text-navy truncate">
                      {item.comic?.title}
                    </p>
                    <p className="text-xs text-ink-muted inline-flex items-center gap-1.5 mt-0.5">
                      <Clock className="w-3.5 h-3.5" /> {item.minutes_read} mins read · Page {item.current_page}/{item.comic?.page_count}
                    </p>
                  </div>
                  <Link
                    to={`/read/${item.comic?.slug}?page=${item.current_page}`}
                    className="px-3.5 py-1.5 rounded-full bg-cream-deep text-xs font-bold text-navy hover:bg-soft-yellow"
                  >
                    Open
                  </Link>
                </div>
              ))}
            </div>
          )}
        </div>
      </section>

      {/* Achievements */}
      <section className="space-y-5">
        <h2 className="font-display text-2xl font-bold text-navy flex items-center gap-2">
          <Award className="w-5 h-5 text-warm-orange" /> Reading Achievement Badges
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {summary.achievements.map((badge) => (
            <AchievementBadge key={badge.id} badge={badge} />
          ))}
          {ALL_BADGES.filter((b) => !earnedCodes.has(b.code)).map((locked) => (
            <AchievementBadge key={locked.code} badge={locked} locked />
          ))}
        </div>
      </section>
    </div>
  );
}
