import { Link } from "react-router-dom";
import { motion } from "framer-motion";
import { BookOpen, Clock, Heart, Sparkles } from "lucide-react";
import { resolveAssetUrl } from "../services/api";
import { useLibrary } from "../context/LibraryContext";

export default function ComicCard({ comic, index = 0 }) {
  const { toggleFavourite, isFavourite, getProgressForComic } = useLibrary();
  const fav = isFavourite(comic.id) || comic.is_favourite;
  const progress = getProgressForComic(comic.id);
  const currentPage = progress?.current_page || comic.current_page;

  const handleFavClick = (e) => {
    e.preventDefault();
    e.stopPropagation();
    toggleFavourite(comic.id);
  };

  return (
    <motion.article
      initial={{ opacity: 0, y: 16 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, margin: "-40px" }}
      transition={{ duration: 0.35, delay: Math.min(index * 0.05, 0.25) }}
      className="group bg-white rounded-3xl border border-[#EDE4D3] shadow-card hover:shadow-book hover:-translate-y-1 transition-all duration-300 flex flex-col overflow-hidden"
    >
      <Link to={`/comics/${comic.slug}`} className="relative block aspect-[3/4] overflow-hidden bg-cream-deep">
        <img
          src={resolveAssetUrl(comic.cover_url)}
          alt={comic.title}
          loading="lazy"
          className="w-full h-full object-cover group-hover:scale-[1.04] transition-transform duration-500"
        />

        {/* Top badges */}
        <div className="absolute top-3 left-3 right-3 flex items-start justify-between gap-2">
          <span className="px-3 py-1 rounded-full text-xs font-bold bg-white/92 backdrop-blur-sm text-navy shadow-sm border border-[#EDE4D3]">
            {comic.category}
          </span>

          <button
            type="button"
            onClick={handleFavClick}
            aria-label={fav ? "Remove from favourites" : "Add to favourites"}
            className={`w-9 h-9 rounded-full flex items-center justify-center backdrop-blur-sm transition-all shadow-sm ${
              fav
                ? "bg-warm-orange text-white scale-105"
                : "bg-white/90 text-navy-soft hover:bg-white hover:text-warm-orange"
            }`}
          >
            <Heart className={`w-4 h-4 ${fav ? "fill-white" : ""}`} />
          </button>
        </div>

        {/* Bottom Age & Progress pill */}
        <div className="absolute bottom-3 left-3 right-3 flex items-center justify-between gap-2">
          <span className="px-2.5 py-1 rounded-full text-[11px] font-bold bg-soft-yellow/95 text-navy shadow-sm">
            Ages {comic.age_group}
          </span>
          {currentPage && (
            <span className="px-2.5 py-1 rounded-full text-[11px] font-bold bg-navy/90 text-white inline-flex items-center gap-1">
              <Sparkles className="w-3 h-3 text-soft-yellow" />
              {progress?.completed ? "Finished" : `Page ${currentPage}/${comic.page_count}`}
            </span>
          )}
        </div>
      </Link>

      <div className="p-5 flex-1 flex flex-col justify-between gap-4">
        <div className="space-y-2">
          <Link to={`/comics/${comic.slug}`}>
            <h3 className="font-display text-xl font-bold text-navy group-hover:text-warm-orange transition-colors leading-snug">
              {comic.title}
            </h3>
          </Link>
          <p className="text-sm text-navy-soft line-clamp-2 leading-relaxed">
            {comic.description}
          </p>
        </div>

        <div className="pt-3 border-t border-[#F2EADD] flex items-center justify-between text-xs font-semibold text-ink-muted">
          <span className="inline-flex items-center gap-1.5">
            <BookOpen className="w-3.5 h-3.5 text-muted-purple" />
            {comic.page_count} pages
          </span>
          <span className="inline-flex items-center gap-1.5">
            <Clock className="w-3.5 h-3.5 text-warm-orange" />
            {comic.reading_duration}
          </span>
        </div>
      </div>
    </motion.article>
  );
}
