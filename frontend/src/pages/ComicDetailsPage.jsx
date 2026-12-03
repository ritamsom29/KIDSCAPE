import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import {
  ArrowLeft,
  BookOpen,
  Clock,
  Download,
  Heart,
  Play,
  Sparkles,
  Users,
} from "lucide-react";
import { api, resolveAssetUrl } from "../services/api";
import { useLibrary } from "../context/LibraryContext";
import ComicCard from "../components/ComicCard";

export default function ComicDetailsPage() {
  const { comicId } = useParams();
  const { toggleFavourite, isFavourite, getProgressForComic } = useLibrary();

  const [comic, setComic] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    setLoading(true);
    setError("");
    api
      .getComicDetail(comicId)
      .then((data) => {
        if (active) setComic(data);
      })
      .catch((err) => {
        if (active) setError(err.message || "Comic not found.");
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [comicId]);

  if (loading) {
    return (
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <div className="animate-pulse grid grid-cols-1 md:grid-cols-12 gap-10">
          <div className="md:col-span-5 aspect-[3/4] rounded-4xl bg-cream-deep" />
          <div className="md:col-span-7 space-y-4 py-4">
            <div className="h-8 bg-cream-deep rounded-full w-2/3" />
            <div className="h-4 bg-cream-deep rounded-full w-full" />
            <div className="h-4 bg-cream-deep rounded-full w-5/6" />
          </div>
        </div>
      </div>
    );
  }

  if (error || !comic) {
    return (
      <div className="max-w-3xl mx-auto px-4 py-20 text-center space-y-4">
        <h1 className="font-display text-3xl font-bold text-navy">
          Comic Not Found
        </h1>
        <p className="text-navy-soft">{error}</p>
        <Link
          to="/explore"
          className="inline-block px-6 py-3 rounded-full bg-warm-orange text-white font-bold"
        >
          Back to Library
        </Link>
      </div>
    );
  }

  const fav = isFavourite(comic.id) || comic.is_favourite;
  const savedProgress = getProgressForComic(comic.id);
  const resumePage = savedProgress?.current_page || comic.current_page;

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-12 space-y-16">
      <div>
        <Link
          to="/explore"
          className="inline-flex items-center gap-2 text-sm font-bold text-navy-soft hover:text-warm-orange mb-6"
        >
          <ArrowLeft className="w-4 h-4" /> Back to Explore Comics
        </Link>

        {/* Main Hero Details Card */}
        <div className="bg-white rounded-4xl border border-[#EDE4D3] shadow-book p-6 sm:p-10 grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-12 items-start">
          {/* Cover */}
          <div className="lg:col-span-5">
            <div className="rounded-3xl overflow-hidden border border-[#E7DEC8] shadow-card bg-cream-deep aspect-[3/4]">
              <img
                src={resolveAssetUrl(comic.cover_url)}
                alt={comic.title}
                className="w-full h-full object-cover"
              />
            </div>
          </div>

          {/* Story Info & Actions */}
          <div className="lg:col-span-7 space-y-6">
            <div className="flex flex-wrap items-center gap-2.5">
              <span className="px-3.5 py-1 rounded-full text-xs font-bold bg-soft-lavender text-muted-purple">
                {comic.category}
              </span>
              <span className="px-3.5 py-1 rounded-full text-xs font-bold bg-sun-soft text-navy">
                Ages {comic.age_group}
              </span>
              <span className="px-3.5 py-1 rounded-full text-xs font-bold bg-sky-soft text-navy inline-flex items-center gap-1">
                <BookOpen className="w-3.5 h-3.5" /> {comic.page_count} Pages
              </span>
              <span className="px-3.5 py-1 rounded-full text-xs font-bold bg-cream-deep text-navy inline-flex items-center gap-1">
                <Clock className="w-3.5 h-3.5 text-warm-orange" />{" "}
                {comic.reading_duration}
              </span>
            </div>

            <div className="space-y-2">
              <h1 className="font-display text-3xl sm:text-4xl lg:text-5xl font-bold text-navy leading-tight">
                {comic.title}
              </h1>
              {comic.subtitle && (
                <p className="text-base sm:text-lg font-semibold text-muted-purple">
                  {comic.subtitle}
                </p>
              )}
            </div>

            <p className="text-base text-navy-soft leading-relaxed">
              {comic.description}
            </p>

            {/* Action Buttons */}
            <div className="flex flex-wrap items-center gap-3.5 pt-2">
              <Link
                to={
                  resumePage && !savedProgress?.completed
                    ? `/read/${comic.slug}?page=${resumePage}`
                    : `/read/${comic.slug}`
                }
                className="inline-flex items-center gap-2.5 px-7 py-3.5 rounded-full bg-warm-orange hover:bg-orange-hover text-white font-bold text-base shadow-pill transition-all hover:-translate-y-0.5"
              >
                <Play className="w-5 h-5 fill-white" />
                {resumePage && !savedProgress?.completed
                  ? `Continue Reading (Page ${resumePage})`
                  : "Start Reading"}
              </Link>

              <button
                onClick={() => toggleFavourite(comic.id)}
                className={`inline-flex items-center gap-2 px-6 py-3.5 rounded-full border-2 font-bold text-sm transition-all ${
                  fav
                    ? "bg-soft-lavender border-muted-purple text-muted-purple"
                    : "bg-white border-[#E5DAC4] text-navy hover:border-warm-orange"
                }`}
              >
                <Heart
                  className={`w-4 h-4 ${
                    fav ? "fill-warm-orange text-warm-orange" : ""
                  }`}
                />
                {fav ? "Saved in Library" : "Add to Library"}
              </button>

              <button
                type="button"
                onClick={() => api.downloadComicPdf(comic.slug, comic.slug)}
                className="inline-flex items-center gap-2 px-6 py-3.5 rounded-full bg-cream-deep hover:bg-[#EADEC9] text-navy font-bold text-sm transition-colors"
              >
                <Download className="w-4 h-4 text-warm-orange" />
                Download PDF
              </button>
            </div>

            {/* Character Cast */}
            {comic.characters?.length > 0 && (
              <div className="pt-6 border-t border-[#F0E7D6] space-y-4">
                <h2 className="font-display text-xl font-bold text-navy inline-flex items-center gap-2">
                  <Users className="w-5 h-5 text-muted-purple" /> Featured Characters
                </h2>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
                  {comic.characters.map((ch) => (
                    <div
                      key={ch.id}
                      className="flex items-center gap-3.5 p-3 rounded-2xl bg-cream border border-[#EDE4D3]"
                    >
                      <img
                        src={resolveAssetUrl(ch.character_image)}
                        alt={ch.name}
                        className="w-14 h-14 rounded-xl object-cover shrink-0"
                      />
                      <div className="min-w-0">
                        <p className="font-display font-bold text-navy text-base leading-tight">
                          {ch.name}
                        </p>
                        <p className="text-xs font-semibold text-warm-orange">
                          {ch.role_title}
                        </p>
                        <p className="text-xs text-navy-soft line-clamp-2 mt-0.5">
                          {ch.description}
                        </p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Related Comics */}
      {comic.related_comics?.length > 0 && (
        <section className="space-y-6">
          <div className="flex items-center gap-2">
            <Sparkles className="w-5 h-5 text-warm-orange" />
            <h2 className="font-display text-2xl sm:text-3xl font-bold text-navy">
              More Adventures You Might Love
            </h2>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {comic.related_comics.map((rel, idx) => (
              <ComicCard key={rel.id} comic={rel} index={idx} />
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
