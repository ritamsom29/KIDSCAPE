import { useCallback, useEffect, useRef, useState } from "react";
import { Link, useNavigate, useParams, useSearchParams } from "react-router-dom";
import {
  ArrowLeft,
  Bookmark,
  ChevronLeft,
  ChevronRight,
  Download,
  Maximize2,
  Minimize2,
  Pause,
  Play,
  Square,
  Volume2,
  VolumeX,
  ZoomIn,
  ZoomOut,
  BookOpen,
  Sparkles,
} from "lucide-react";
import { api } from "../services/api";
import { useAuth } from "../context/AuthContext";
import { useLibrary } from "../context/LibraryContext";
import { usePageFlipSound } from "../hooks/usePageFlipSound";
import { useSpeechNarration } from "../hooks/useSpeechNarration";
import PageFlipBook from "../components/reader/PageFlipBook";
import Toast from "../components/Toast";

export default function ReaderPage() {
  const { comicId } = useParams();
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();

  const { user } = useAuth();
  const { summary, saveProgress, toggleBookmark } = useLibrary();
  const { playFlipSound } = usePageFlipSound();
  const narration = useSpeechNarration();

  const [comic, setComic] = useState(null);
  const [pages, setPages] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const [currentPage, setCurrentPage] = useState(1);
  const [initialPage, setInitialPage] = useState(1);
  const [zoom, setZoom] = useState(1);
  const [soundOn, setSoundOn] = useState(true);
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [showNarrationPanel, setShowNarrationPanel] = useState(true);
  const [orientation, setOrientation] = useState("landscape");

  const readerRootRef = useRef(null);
  const bookRef = useRef(null);
  const startTimeRef = useRef(Date.now());

  useEffect(() => {
    let active = true;
    setLoading(true);
    setError("");

    Promise.all([api.getComicDetail(comicId), api.getComicPages(comicId)])
      .then(([detail, pageList]) => {
        if (!active) return;
        setComic(detail);
        setPages(pageList);

        const queryPage = parseInt(searchParams.get("page") || "0", 10);
        const savedPage = detail.current_page || 1;
        const startAt =
          queryPage >= 1 && queryPage <= pageList.length
            ? queryPage
            : Math.min(savedPage, pageList.length || 1);

        setInitialPage(startAt);
        setCurrentPage(startAt);
      })
      .catch((err) => {
        if (active) setError(err.message || "Could not load comic pages.");
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
      narration.stop();
    };
  }, [comicId]);

  // Persist reading progress whenever page changes (debounced via gentle timeout)
  useEffect(() => {
    if (!comic || !user || pages.length === 0) return;
    const elapsedMins = Math.max(
      1,
      Math.round((Date.now() - startTimeRef.current) / 60000)
    );
    const completed = currentPage >= pages.length;
    const timer = setTimeout(() => {
      saveProgress(comic.id, currentPage, completed, elapsedMins);
    }, 500);
    return () => clearTimeout(timer);
  }, [currentPage, comic?.id, user, pages.length]);

  const handlePageChange = useCallback(
    (newPage) => {
      setCurrentPage(newPage);
      playFlipSound(soundOn);
      if (narration.status === "playing") {
        narration.stop();
      }
    },
    [playFlipSound, soundOn, narration]
  );

  // Keyboard navigation
  useEffect(() => {
    const onKeyDown = (e) => {
      if (e.key === "ArrowRight") {
        e.preventDefault();
        bookRef.current?.flipNext();
      } else if (e.key === "ArrowLeft") {
        e.preventDefault();
        bookRef.current?.flipPrev();
      } else if (e.key === "Escape" && !document.fullscreenElement) {
        navigate(comic ? `/comics/${comic.slug}` : "/explore");
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [comic, navigate]);

  // Fullscreen listener
  useEffect(() => {
    const onFsChange = () => {
      setIsFullscreen(Boolean(document.fullscreenElement));
    };
    document.addEventListener("fullscreenchange", onFsChange);
    return () => document.removeEventListener("fullscreenchange", onFsChange);
  }, []);

  const toggleFullscreen = async () => {
    if (!document.fullscreenElement && readerRootRef.current) {
      await readerRootRef.current.requestFullscreen?.();
    } else if (document.fullscreenElement) {
      await document.exitFullscreen?.();
    }
  };

  const activePageData = pages[currentPage - 1] || null;
  const secondPageData =
    orientation === "landscape" && currentPage > 1 && currentPage < pages.length
      ? pages[currentPage]
      : null;

  const combinedNarration = [
    activePageData?.narration_text,
    secondPageData?.narration_text,
  ]
    .filter(Boolean)
    .join(" ");

  const isCurrentBookmarked =
    comic &&
    summary.bookmarks.some(
      (b) => b.comic_id === comic.id && b.page_number === currentPage
    );

  const progressPct =
    pages.length > 0 ? Math.round((currentPage / pages.length) * 100) : 0;

  if (loading) {
    return (
      <div className="min-h-screen bg-cream flex flex-col items-center justify-center gap-4 p-6">
        <div className="w-14 h-14 rounded-2xl bg-warm-orange text-white flex items-center justify-center animate-bounce">
          <BookOpen className="w-7 h-7" />
        </div>
        <p className="font-display text-xl text-navy font-bold">
          Opening your comic book...
        </p>
      </div>
    );
  }

  if (error || !comic) {
    return (
      <div className="min-h-screen bg-cream flex flex-col items-center justify-center gap-4 p-6 text-center">
        <h2 className="font-display text-2xl font-bold text-navy">
          Oops! Comic could not be opened
        </h2>
        <p className="text-navy-soft max-w-md">{error}</p>
        <Link
          to="/explore"
          className="px-6 py-3 rounded-full bg-warm-orange text-white font-bold"
        >
          Back to Explore Comics
        </Link>
      </div>
    );
  }

  return (
    <div
      ref={readerRootRef}
      className="min-h-screen bg-[#F5EFE4] text-navy flex flex-col justify-between select-none"
    >
      {/* Top Reader Toolbar */}
      <header className="bg-cream/95 backdrop-blur-md border-b border-[#E5DAC6] px-3 sm:px-6 py-3 sticky top-0 z-30">
        <div className="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-3">
          {/* Left: Exit & Title */}
          <div className="flex items-center gap-3 min-w-0">
            <button
              onClick={() => navigate(`/comics/${comic.slug}`)}
              className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-white border border-[#E5DAC6] text-xs sm:text-sm font-bold text-navy hover:bg-cream-deep transition-colors"
            >
              <ArrowLeft className="w-4 h-4" />
              <span className="hidden sm:inline">Exit Reader</span>
            </button>
            <div className="min-w-0">
              <h1 className="font-display text-base sm:text-lg font-bold text-navy truncate">
                {comic.title}
              </h1>
              <p className="text-[11px] font-semibold text-ink-muted">
                Page {currentPage} of {pages.length} · {progressPct}% read
              </p>
            </div>
          </div>

          {/* Right: Reader Controls */}
          <div className="flex items-center gap-1.5 sm:gap-2 flex-wrap">
            <button
              onClick={() => setZoom((z) => Math.max(0.75, +(z - 0.1).toFixed(2)))}
              className="p-2 rounded-xl bg-white border border-[#E5DAC6] hover:bg-cream-deep text-navy"
              title="Zoom out"
              aria-label="Zoom out"
            >
              <ZoomOut className="w-4 h-4" />
            </button>
            <span className="text-xs font-bold px-1.5 text-navy-soft hidden sm:inline">
              {Math.round(zoom * 100)}%
            </span>
            <button
              onClick={() => setZoom((z) => Math.min(1.4, +(z + 0.1).toFixed(2)))}
              className="p-2 rounded-xl bg-white border border-[#E5DAC6] hover:bg-cream-deep text-navy"
              title="Zoom in"
              aria-label="Zoom in"
            >
              <ZoomIn className="w-4 h-4" />
            </button>

            <button
              onClick={() => setSoundOn((s) => !s)}
              className={`p-2 rounded-xl border transition-colors ${
                soundOn
                  ? "bg-soft-lavender border-lavender-mid text-muted-purple"
                  : "bg-white border-[#E5DAC6] text-ink-muted"
              }`}
              title={soundOn ? "Page-turn sound On" : "Page-turn sound Off"}
              aria-label="Toggle page turn sound"
            >
              {soundOn ? <Volume2 className="w-4 h-4" /> : <VolumeX className="w-4 h-4" />}
            </button>

            <button
              onClick={() =>
                toggleBookmark(
                  comic.id,
                  currentPage,
                  activePageData?.panel_caption || `Page ${currentPage}`
                )
              }
              className={`inline-flex items-center gap-1.5 px-3 py-2 rounded-xl border text-xs font-bold transition-colors ${
                isCurrentBookmarked
                  ? "bg-warm-orange border-warm-orange text-white"
                  : "bg-white border-[#E5DAC6] text-navy hover:bg-cream-deep"
              }`}
              title="Bookmark current page"
            >
              <Bookmark className={`w-4 h-4 ${isCurrentBookmarked ? "fill-white" : ""}`} />
              <span className="hidden md:inline">
                {isCurrentBookmarked ? "Bookmarked" : "Bookmark"}
              </span>
            </button>

            <button
              type="button"
              onClick={() => api.downloadComicPdf(comic.slug, comic.slug)}
              className="hidden sm:inline-flex items-center gap-1.5 px-3 py-2 rounded-xl bg-white border border-[#E5DAC6] text-xs font-bold text-navy hover:bg-cream-deep"
              title="Download PDF"
            >
              <Download className="w-4 h-4 text-warm-orange" />
              <span className="hidden md:inline">PDF</span>
            </button>

            <button
              onClick={toggleFullscreen}
              className="p-2 rounded-xl bg-white border border-[#E5DAC6] hover:bg-cream-deep text-navy"
              title={isFullscreen ? "Exit Fullscreen" : "Fullscreen"}
              aria-label="Toggle fullscreen"
            >
              {isFullscreen ? (
                <Minimize2 className="w-4 h-4" />
              ) : (
                <Maximize2 className="w-4 h-4" />
              )}
            </button>
          </div>
        </div>

        {/* Reading Progress Bar */}
        <div className="max-w-7xl mx-auto mt-2.5 h-1.5 bg-[#E6DAC5] rounded-full overflow-hidden">
          <div
            className="h-full bg-warm-orange rounded-full transition-all duration-300"
            style={{ width: `${progressPct}%` }}
          />
        </div>
      </header>

      {/* Center 3D StPageFlip Book Stage */}
      <main className="flex-1 flex flex-col items-center justify-center relative px-2 py-3 sm:py-5">
        <div className="w-full max-w-7xl mx-auto flex items-center justify-center gap-2 sm:gap-4">
          <button
            onClick={() => bookRef.current?.flipPrev()}
            disabled={currentPage <= 1}
            className="hidden md:flex w-11 h-11 rounded-full bg-white/95 border border-[#E5DAC6] shadow-card items-center justify-center text-navy hover:bg-warm-orange hover:text-white disabled:opacity-35 disabled:pointer-events-none transition-all shrink-0"
            aria-label="Previous page"
          >
            <ChevronLeft className="w-6 h-6" />
          </button>

          <div className="flex-1 min-w-0">
            <PageFlipBook
              ref={bookRef}
              pages={pages}
              initialPage={initialPage}
              zoom={zoom}
              onPageChange={handlePageChange}
              onOrientationChange={setOrientation}
            />
          </div>

          <button
            onClick={() => bookRef.current?.flipNext()}
            disabled={currentPage >= pages.length}
            className="hidden md:flex w-11 h-11 rounded-full bg-white/95 border border-[#E5DAC6] shadow-card items-center justify-center text-navy hover:bg-warm-orange hover:text-white disabled:opacity-35 disabled:pointer-events-none transition-all shrink-0"
            aria-label="Next page"
          >
            <ChevronRight className="w-6 h-6" />
          </button>
        </div>

        {/* Mobile Prev/Next buttons */}
        <div className="flex md:hidden items-center justify-center gap-4 mt-3">
          <button
            onClick={() => bookRef.current?.flipPrev()}
            disabled={currentPage <= 1}
            className="inline-flex items-center gap-1 px-4 py-2 rounded-full bg-white border border-[#E5DAC6] text-xs font-bold text-navy disabled:opacity-40"
          >
            <ChevronLeft className="w-4 h-4" /> Prev
          </button>
          <span className="text-xs font-bold text-navy-soft">
            {currentPage} / {pages.length}
          </span>
          <button
            onClick={() => bookRef.current?.flipNext()}
            disabled={currentPage >= pages.length}
            className="inline-flex items-center gap-1 px-4 py-2 rounded-full bg-white border border-[#E5DAC6] text-xs font-bold text-navy disabled:opacity-40"
          >
            Next <ChevronRight className="w-4 h-4" />
          </button>
        </div>
      </main>

      {/* Bottom Audio Narration & Story Caption Bar */}
      <footer className="bg-cream/95 backdrop-blur-md border-t border-[#E5DAC6] px-4 sm:px-6 py-3">
        <div className="max-w-5xl mx-auto">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-2">
              <span className="inline-flex items-center gap-1.5 text-xs font-bold px-3 py-1 rounded-full bg-soft-lavender text-muted-purple">
                <Sparkles className="w-3.5 h-3.5" /> Story Narration
              </span>
              {narration.supported ? (
                <div className="flex items-center gap-1.5">
                  {narration.status === "playing" ? (
                    <button
                      onClick={narration.pause}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-navy text-white text-xs font-bold"
                    >
                      <Pause className="w-3.5 h-3.5" /> Pause
                    </button>
                  ) : narration.status === "paused" ? (
                    <button
                      onClick={narration.resume}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-warm-orange text-white text-xs font-bold"
                    >
                      <Play className="w-3.5 h-3.5" /> Resume
                    </button>
                  ) : (
                    <button
                      onClick={() => narration.speak(combinedNarration)}
                      disabled={!combinedNarration}
                      className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-full bg-warm-orange hover:bg-orange-hover text-white text-xs font-bold disabled:opacity-50"
                    >
                      <Play className="w-3.5 h-3.5" /> Read Aloud
                    </button>
                  )}
                  {narration.status !== "idle" && (
                    <button
                      onClick={narration.stop}
                      className="inline-flex items-center gap-1 px-3 py-1.5 rounded-full bg-white border border-[#E5DAC6] text-xs font-bold text-navy"
                    >
                      <Square className="w-3 h-3" /> Stop
                    </button>
                  )}
                </div>
              ) : (
                <span className="text-xs text-ink-muted">
                  Speech narration unavailable in this browser
                </span>
              )}
            </div>

            <button
              onClick={() => setShowNarrationPanel((v) => !v)}
              className="text-xs font-bold text-muted-purple hover:underline"
            >
              {showNarrationPanel ? "Hide Narration Text" : "Show Narration Text"}
            </button>
          </div>

          {showNarrationPanel && combinedNarration && (
            <p className="mt-2 text-sm text-navy-soft bg-white/90 rounded-2xl px-4 py-2.5 border border-[#EDE4D3] leading-relaxed">
              {combinedNarration}
            </p>
          )}
        </div>
      </footer>

      <Toast />
    </div>
  );
}
