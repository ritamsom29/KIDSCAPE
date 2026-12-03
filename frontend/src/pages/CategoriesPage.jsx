import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight, Sparkles } from "lucide-react";
import { api } from "../services/api";
import ComicCard from "../components/ComicCard";

export default function CategoriesPage() {
  const [categories, setCategories] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState("All");
  const [comics, setComics] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.getCategories().then(setCategories).catch(() => {});
  }, []);

  useEffect(() => {
    setLoading(true);
    api
      .getComics({ category: selectedCategory })
      .then(setComics)
      .finally(() => setLoading(false));
  }, [selectedCategory]);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-12">
      <div className="space-y-2">
        <span className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-muted-purple">
          <Sparkles className="w-3.5 h-3.5" /> Curated Story Genres
        </span>
        <h1 className="font-display text-3xl sm:text-4xl font-bold text-navy">
          Comic Book Categories
        </h1>
        <p className="text-navy-soft max-w-2xl">
          Eight thoughtfully organized categories crafted for every mood, from
          enchanted woodland quests to clever heritage tales.
        </p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {categories.map((cat) => {
          const active = selectedCategory === cat.name;
          return (
            <button
              key={cat.slug}
              onClick={() =>
                setSelectedCategory(active ? "All" : cat.name)
              }
              className={`text-left rounded-3xl p-5 border transition-all flex flex-col justify-between gap-3 ${
                active
                  ? "bg-navy text-white border-navy shadow-book"
                  : "bg-white border-[#EDE4D3] hover:shadow-card"
              }`}
            >
              <div className="flex items-center justify-between gap-2">
                <span
                  className="px-3 py-1 rounded-full text-xs font-bold text-navy"
                  style={{ backgroundColor: cat.color }}
                >
                  {cat.name}
                </span>
                <span
                  className={`text-xs font-bold ${
                    active ? "text-soft-yellow" : "text-ink-muted"
                  }`}
                >
                  {cat.comic_count} {cat.comic_count === 1 ? "comic" : "comics"}
                </span>
              </div>
              <p
                className={`text-xs leading-relaxed ${
                  active ? "text-cream/90" : "text-navy-soft"
                }`}
              >
                {cat.description}
              </p>
            </button>
          );
        })}
      </div>

      <div className="space-y-5">
        <div className="flex items-center justify-between">
          <h2 className="font-display text-2xl font-bold text-navy">
            {selectedCategory === "All"
              ? "All Stories"
              : `${selectedCategory} Comics`}
          </h2>
          <Link
            to={`/explore${
              selectedCategory !== "All"
                ? `?category=${encodeURIComponent(selectedCategory)}`
                : ""
            }`}
            className="inline-flex items-center gap-1.5 text-sm font-bold text-warm-orange"
          >
            Open in Explorer <ArrowRight className="w-4 h-4" />
          </Link>
        </div>

        {loading ? (
          <p className="text-sm text-ink-muted">Loading comics...</p>
        ) : comics.length === 0 ? (
          <div className="bg-white rounded-3xl p-8 border border-[#EDE4D3] text-center space-y-2">
            <p className="font-display text-lg font-bold text-navy">
              More {selectedCategory} adventures coming soon!
            </p>
            <p className="text-sm text-navy-soft">
              You can upload new comics in this category anytime, or browse all
              available titles.
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {comics.map((c, idx) => (
              <ComicCard key={c.id} comic={c} index={idx} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
