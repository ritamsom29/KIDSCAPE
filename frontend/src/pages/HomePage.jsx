import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { motion } from "framer-motion";
import {
  ArrowRight,
  BookOpen,
  Compass,
  FileDown,
  Heart,
  ShieldCheck,
  Sparkles,
  Volume2,
  Award,
  Play,
} from "lucide-react";
import { api, resolveAssetUrl } from "../services/api";
import { useAuth } from "../context/AuthContext";
import { useLibrary } from "../context/LibraryContext";
import ComicCard from "../components/ComicCard";
import CharacterCard from "../components/CharacterCard";
import { ComicGridSkeleton } from "../components/LoadingSkeleton";

export default function HomePage() {
  const { user } = useAuth();
  const { summary } = useLibrary();

  const [comics, setComics] = useState([]);
  const [newestComics, setNewestComics] = useState([]);
  const [categories, setCategories] = useState([]);
  const [characters, setCharacters] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    setLoading(true);
    const publicReqs = [api.getCategories(), api.getCharacters()];
    const comicReqs = user
      ? [api.getComics({ sort: "popular" }), api.getComics({ sort: "newest" })]
      : [Promise.resolve([]), Promise.resolve([])];

    Promise.all([...comicReqs, ...publicReqs])
      .then(([popularList, newestList, cats, chars]) => {
        if (!active) return;
        setComics(popularList);
        setNewestComics(newestList);
        setCategories(cats);
        setCharacters(chars);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [user]);

  const trendingComics = comics.filter((c) => c.is_trending);
  const continueList = summary.currently_reading || [];

  return (
    <div className="space-y-20 pb-8">
      {/* HERO SECTION */}
      <section className="relative overflow-hidden pt-8 pb-12 sm:pt-14 sm:pb-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-8 items-center">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.45 }}
              className="lg:col-span-6 space-y-6"
            >
              <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-soft-lavender border border-lavender-mid text-muted-purple text-xs font-bold tracking-wide uppercase">
                <Sparkles className="w-3.5 h-3.5" /> Interactive Digital Comic Universe · Ages 5–13
              </span>

              <h1 className="font-display text-4xl sm:text-5xl lg:text-[3.5rem] font-bold text-navy leading-[1.1]">
                Every Page Opens a{" "}
                <span className="text-warm-orange">New Adventure.</span>
              </h1>

              <p className="text-base sm:text-lg text-navy-soft leading-relaxed max-w-xl">
                Discover magical worlds, unforgettable characters, and stories
                waiting to be explored. Turn real 3D comic pages, listen to cozy
                narration, and collect reading badges.
              </p>

              <div className="flex flex-wrap items-center gap-3.5 pt-1">
                <Link
                  to="/explore"
                  className="inline-flex items-center gap-2 px-7 py-3.5 rounded-full bg-warm-orange hover:bg-orange-hover text-white font-bold text-sm sm:text-base shadow-pill transition-all hover:-translate-y-0.5"
                >
                  <Compass className="w-5 h-5" />
                  Explore Comics
                </Link>
                <a
                  href="#trending"
                  className="inline-flex items-center gap-2 px-7 py-3.5 rounded-full bg-white hover:bg-cream-deep text-navy font-bold text-sm sm:text-base border-2 border-[#E6DAC4] transition-all"
                >
                  <BookOpen className="w-5 h-5 text-muted-purple" />
                  Discover Stories
                </a>
              </div>

              <div className="pt-2 flex flex-wrap items-center gap-6 text-xs sm:text-sm font-semibold text-ink-muted">
                <span className="inline-flex items-center gap-2">
                  <span className="w-2.5 h-2.5 rounded-full bg-emerald-500" />
                  3D Page-Flip Reader
                </span>
                <span className="inline-flex items-center gap-2">
                  <span className="w-2.5 h-2.5 rounded-full bg-sky-accent" />
                  Audio Read-Aloud
                </span>
                <span className="inline-flex items-center gap-2">
                  <span className="w-2.5 h-2.5 rounded-full bg-warm-orange" />
                  Downloadable PDFs
                </span>
              </div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, scale: 0.96 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.5, delay: 0.1 }}
              className="lg:col-span-6"
            >
              <div className="relative rounded-4xl bg-white p-3 sm:p-4 border border-[#E7DEC8] shadow-book">
                <img
                  src="/images/hero.webp"
                  alt="Magical open comic book with Leo, Milo the fox, and Bolt the robot"
                  className="w-full rounded-3xl object-cover aspect-[16/10]"
                />
                <div className="absolute -bottom-4 left-6 right-6 sm:left-auto sm:right-8 bg-white/95 backdrop-blur-sm border border-[#EDE4D3] rounded-2xl px-4 py-2.5 shadow-card flex items-center gap-3 max-w-xs">
                  <div className="w-9 h-9 rounded-xl bg-sun-soft text-warm-orange flex items-center justify-center shrink-0">
                    <Play className="w-4 h-4 fill-warm-orange" />
                  </div>
                  <div>
                    <p className="font-display text-sm font-bold text-navy leading-tight">
                      Feels Like Holding a Real Book
                    </p>
                    <p className="text-[11px] text-ink-muted font-medium">
                      Click or swipe any corner to flip pages
                    </p>
                  </div>
                </div>
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      {/* 1. TRENDING & DISCOVERY GATE */}
      {!user ? (
        <section id="trending" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="rounded-4xl bg-white border border-[#E7DEC8] shadow-book p-8 sm:p-12 text-center space-y-5">
            <span className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-sun-soft text-warm-orange text-xs font-bold uppercase tracking-wider">
              <Sparkles className="w-3.5 h-3.5" /> Members-Only Comic Library
            </span>
            <h2 className="font-display text-3xl sm:text-4xl font-bold text-navy">
              Sign In or Create an Account to Unlock All Comics
            </h2>
            <p className="text-navy-soft max-w-xl mx-auto">
              Create your KIDSCAPE reader or parent account, then sign in with your
              email and password to browse our full comic collection, read in 3D,
              save bookmarks, and download PDFs.
            </p>
            <div className="flex flex-wrap items-center justify-center gap-3 pt-1">
              <Link
                to="/auth"
                className="px-7 py-3.5 rounded-full bg-warm-orange hover:bg-orange-hover text-white font-bold text-sm sm:text-base shadow-pill transition-all"
              >
                Sign In / Create Account
              </Link>
            </div>
          </div>
        </section>
      ) : (
        <>
          {/* 1. TRENDING COMICS */}
          <section id="trending" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <SectionHeader
              badge="Reader Favorites"
              title="Trending Comics"
              subtitle="Stories kids everywhere are opening first this week."
              linkTo="/explore?sort=popular"
              linkLabel="View all comics"
            />
            {loading ? (
              <ComicGridSkeleton count={4} />
            ) : (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
                {trendingComics.slice(0, 4).map((comic, i) => (
                  <ComicCard key={comic.id} comic={comic} index={i} />
                ))}
              </div>
            )}
          </section>

          {/* 6. CONTINUE READING */}
          <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="rounded-4xl bg-soft-lavender/70 border border-lavender-mid p-6 sm:p-10">
              <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
                <div>
                  <span className="text-xs font-bold uppercase tracking-wider text-muted-purple">
                    Pick Up Where You Left Off
                  </span>
                  <h2 className="font-display text-2xl sm:text-3xl font-bold text-navy mt-1">
                    Continue Reading
                  </h2>
                </div>
                <Link
                  to="/library"
                  className="inline-flex items-center gap-1.5 text-sm font-bold text-muted-purple hover:text-navy"
                >
                  Open My Library <ArrowRight className="w-4 h-4" />
                </Link>
              </div>

              {continueList.length > 0 ? (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
                  {continueList.map((item) => (
                    <div
                      key={item.id}
                      className="bg-white rounded-3xl p-4 border border-[#E7DEC8] shadow-card flex items-center gap-4"
                    >
                      <img
                        src={resolveAssetUrl(item.comic?.cover_url)}
                        alt={item.comic?.title}
                        className="w-20 h-28 rounded-2xl object-cover shrink-0"
                      />
                      <div className="flex-1 min-w-0 space-y-2">
                        <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-sky-soft text-navy">
                          {item.comic?.category}
                        </span>
                        <h3 className="font-display text-lg font-bold text-navy truncate">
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
                            className="inline-flex items-center gap-1.5 px-4 py-1.5 rounded-full bg-warm-orange text-white text-xs font-bold hover:bg-orange-hover"
                          >
                            Resume <ArrowRight className="w-3.5 h-3.5" />
                          </Link>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="bg-white/85 rounded-3xl p-6 border border-[#E7DEC8] flex flex-col sm:flex-row items-center justify-between gap-4">
                  <div className="space-y-1">
                    <p className="font-display text-lg font-bold text-navy">
                      Start any story and we'll save your exact page!
                    </p>
                    <p className="text-sm text-navy-soft">
                      Your next open comic book will appear right here.
                    </p>
                  </div>
                  <Link
                    to="/explore"
                    className="px-5 py-2.5 rounded-full bg-warm-orange text-white text-sm font-bold shrink-0"
                  >
                    Browse Comics
                  </Link>
                </div>
              )}
            </div>
          </section>

          {/* 2. POPULAR ADVENTURES */}
          <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <SectionHeader
              badge="Handpicked Worlds"
              title="Popular Adventures"
              subtitle="Complete 18-page illustrated comics crafted for ages 5–13."
              linkTo="/explore"
              linkLabel="See full library"
            />
            {loading ? (
              <ComicGridSkeleton count={4} />
            ) : (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
                {comics.slice(0, 8).map((comic, i) => (
                  <ComicCard key={comic.id} comic={comic} index={i} />
                ))}
              </div>
            )}
          </section>
        </>
      )}

      {/* 3. EXPLORE CATEGORIES */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <SectionHeader
          badge="Magical Genres"
          title="Explore Categories"
          subtitle="Jump straight into the type of story you love most."
          linkTo={user ? "/categories" : "/auth"}
          linkLabel={user ? "All categories" : "Sign in to explore"}
        />
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {categories.map((cat) => (
            <Link
              key={cat.slug}
              to={
                user
                  ? `/explore?category=${encodeURIComponent(cat.name)}`
                  : "/auth"
              }
              className="group rounded-3xl p-5 border border-[#E7DEC8] bg-white hover:shadow-book hover:-translate-y-0.5 transition-all flex flex-col justify-between gap-3"
            >
              <div className="flex items-center justify-between gap-2">
                <span
                  className="px-3.5 py-1.5 rounded-full text-xs font-bold text-navy"
                  style={{ backgroundColor: cat.color }}
                >
                  {cat.name}
                </span>
                <span className="text-xs font-bold text-ink-muted">
                  {cat.comic_count} {cat.comic_count === 1 ? "comic" : "comics"}
                </span>
              </div>
              <p className="text-xs text-navy-soft leading-relaxed">
                {cat.description}
              </p>
              <span className="inline-flex items-center gap-1 text-xs font-bold text-muted-purple group-hover:text-warm-orange">
                {user ? `Explore ${cat.name}` : "Sign in to read"}{" "}
                <ArrowRight className="w-3.5 h-3.5" />
              </span>
            </Link>
          ))}
        </div>
      </section>

      {/* 4. RECENTLY ADDED (signed-in readers) */}
      {user && (
        <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <SectionHeader
            badge="Fresh Off the Press"
            title="Recently Added"
            subtitle="Newly published stories ready for cosy afternoon reading."
            linkTo="/explore?sort=newest"
            linkLabel="Sort by newest"
          />
          {loading ? (
            <ComicGridSkeleton count={4} />
          ) : (
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
              {newestComics.slice(0, 4).map((comic, i) => (
                <ComicCard key={comic.id} comic={comic} index={i} />
              ))}
            </div>
          )}
        </section>
      )}

      {/* 5. MEET OUR CHARACTERS */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <SectionHeader
          badge="Storybook Friends"
          title="Meet Our Characters"
          subtitle="Get to know the brave explorers, clever foxes, stargazers, and friendly robots."
          linkTo="/characters"
          linkLabel="Open character gallery"
        />
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {characters.slice(0, 3).map((char, i) => (
            <CharacterCard key={char.id} character={char} index={i} />
          ))}
        </div>
      </section>

      {/* 7. WHY KIDS LOVE READING */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="rounded-4xl bg-sky-soft/75 border border-[#C6E2F9] p-8 sm:p-12">
          <div className="max-w-2xl mb-8">
            <span className="text-xs font-bold uppercase tracking-wider text-sky-accent">
              Designed for Young Readers
            </span>
            <h2 className="font-display text-3xl sm:text-4xl font-bold text-navy mt-1">
              Why Kids Love Reading on KIDSCAPE
            </h2>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
            {[
              {
                icon: BookOpen,
                title: "Real 3D Page Turns",
                desc: "Every spread folds, casts gentle shadows, and rustles like an actual comic book.",
                bg: "bg-sun-soft",
                color: "text-warm-orange",
              },
              {
                icon: Volume2,
                title: "Read-Aloud Narration",
                desc: "Listen along with optional voice narration—wonderful for early readers and bedtime.",
                bg: "bg-soft-lavender",
                color: "text-muted-purple",
              },
              {
                icon: Award,
                title: "Joyful Badges",
                desc: "Earn thoughtful reading badges like First Story and Story Collector without noisy gimmicks.",
                bg: "bg-[#DCF5E8]",
                color: "text-emerald-700",
              },
              {
                icon: FileDown,
                title: "Printable PDF Editions",
                desc: "Download complete comic books as crisp PDFs to read offline or print at home.",
                bg: "bg-[#FFE4D1]",
                color: "text-warm-orange",
              },
            ].map((feat) => (
              <div
                key={feat.title}
                className="bg-white rounded-3xl p-6 border border-[#E7DEC8] shadow-card space-y-3"
              >
                <div
                  className={`w-12 h-12 rounded-2xl ${feat.bg} ${feat.color} flex items-center justify-center`}
                >
                  <feat.icon className="w-6 h-6" />
                </div>
                <h3 className="font-display text-lg font-bold text-navy">
                  {feat.title}
                </h3>
                <p className="text-sm text-navy-soft leading-relaxed">
                  {feat.desc}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* 8. PARENT INFORMATION */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="rounded-4xl bg-white border border-[#E7DEC8] shadow-book p-8 sm:p-12 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
          <div className="lg:col-span-7 space-y-4">
            <span className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider px-3 py-1 rounded-full bg-[#DCF5E8] text-emerald-800">
              <ShieldCheck className="w-4 h-4" /> Peace of Mind for Parents
            </span>
            <h2 className="font-display text-3xl sm:text-4xl font-bold text-navy">
              Safe, Ad-Free & Built Around Healthy Reading Habits
            </h2>
            <p className="text-navy-soft leading-relaxed">
              KIDSCAPE never shows third-party ads, external links, or loot-box
              style popups. Parents get a dedicated dashboard to view reading
              duration, completed stories, favourite categories, and daily
              reading goals.
            </p>
            <div className="flex flex-wrap gap-3 pt-2">
              <Link
                to="/parent"
                className="inline-flex items-center gap-2 px-6 py-3 rounded-full bg-navy hover:bg-navy-soft text-white font-bold text-sm transition-colors"
              >
                <ShieldCheck className="w-4 h-4" />
                Visit Parent Dashboard
              </Link>
              <Link
                to="/auth"
                className="inline-flex items-center gap-2 px-6 py-3 rounded-full bg-cream-deep hover:bg-[#EADEC9] text-navy font-bold text-sm transition-colors"
              >
                Create Family Account
              </Link>
            </div>
          </div>

          <div className="lg:col-span-5 grid grid-cols-2 gap-4">
            {[
              { label: "Age Range", value: "5–13 yrs", icon: Heart },
              { label: "Ads & Trackers", value: "Zero", icon: ShieldCheck },
              { label: "Offline PDF", value: "Included", icon: FileDown },
              { label: "Reading Stats", value: "Parent Only", icon: Sparkles },
            ].map((card) => (
              <div
                key={card.label}
                className="rounded-3xl bg-cream p-5 border border-[#EDE4D3] space-y-1.5"
              >
                <card.icon className="w-5 h-5 text-warm-orange" />
                <p className="font-display text-2xl font-bold text-navy">
                  {card.value}
                </p>
                <p className="text-xs font-semibold text-ink-muted">
                  {card.label}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}

function SectionHeader({ badge, title, subtitle, linkTo, linkLabel }) {
  return (
    <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-7">
      <div>
        <span className="text-xs font-bold uppercase tracking-wider text-warm-orange">
          {badge}
        </span>
        <h2 className="font-display text-2xl sm:text-3xl font-bold text-navy mt-1">
          {title}
        </h2>
        {subtitle && (
          <p className="text-sm text-navy-soft mt-1">{subtitle}</p>
        )}
      </div>
      {linkTo && (
        <Link
          to={linkTo}
          className="inline-flex items-center gap-1.5 text-sm font-bold text-muted-purple hover:text-warm-orange transition-colors shrink-0"
        >
          {linkLabel} <ArrowRight className="w-4 h-4" />
        </Link>
      )}
    </div>
  );
}
