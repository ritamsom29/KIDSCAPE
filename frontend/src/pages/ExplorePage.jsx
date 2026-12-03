import { useEffect, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { Search, SlidersHorizontal, X } from "lucide-react";
import { api } from "../services/api";
import { useDebounce } from "../hooks/useDebounce";
import ComicCard from "../components/ComicCard";
import { ComicGridSkeleton } from "../components/LoadingSkeleton";

const AGE_GROUPS = ["All", "5-9", "6-10", "7-11", "7-13"];
const SORT_OPTIONS = [
  { value: "popular", label: "Most Popular" },
  { value: "newest", label: "Newest First" },
  { value: "title", label: "Title (A–Z)" },
];

export default function ExplorePage() {
  const [searchParams, setSearchParams] = useSearchParams();

  const [query, setQuery] = useState(searchParams.get("q") || "");
  const [category, setCategory] = useState(searchParams.get("category") || "All");
  const [ageGroup, setAgeGroup] = useState(searchParams.get("age") || "All");
  const [sort, setSort] = useState(searchParams.get("sort") || "popular");

  const [categories, setCategories] = useState([]);
  const [comics, setComics] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const debouncedQuery = useDebounce(query, 250);

  useEffect(() => {
    api.getCategories().then(setCategories).catch(() => {});
  }, []);

  useEffect(() => {
    const nextParams = new URLSearchParams();
    if (debouncedQuery) nextParams.set("q", debouncedQuery);
    if (category && category !== "All") nextParams.set("category", category);
    if (ageGroup && ageGroup !== "All") nextParams.set("age", ageGroup);
    if (sort && sort !== "popular") nextParams.set("sort", sort);
    setSearchParams(nextParams, { replace: true });

    let active = true;
    setLoading(true);
    setError("");

    api
      .getComics({
        q: debouncedQuery,
        category,
        age_group: ageGroup,
        sort,
      })
      .then((data) => {
        if (active) setComics(data);
      })
      .catch((err) => {
        if (active) setError(err.message || "Failed to load comics.");
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
    };
  }, [debouncedQuery, category, ageGroup, sort]);

  const clearFilters = () => {
    setQuery("");
    setCategory("All");
    setAgeGroup("All");
    setSort("popular");
  };

  const hasFilters =
    query !== "" || category !== "All" || ageGroup !== "All" || sort !== "popular";

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8">
      <div className="space-y-2">
        <span className="text-xs font-bold uppercase tracking-wider text-warm-orange">
          KIDSCAPE Comic Library
        </span>
        <h1 className="font-display text-3xl sm:text-4xl font-bold text-navy">
          Explore Illustrated Comic Books
        </h1>
        <p className="text-navy-soft max-w-2xl">
          Search by title, pick a favourite genre, or filter by age group to find
          your next adventure.
        </p>
      </div>

      {/* Search & Controls Bar */}
      <div className="bg-white rounded-3xl border border-[#EDE4D3] shadow-card p-4 sm:p-6 space-y-5">
        <div className="grid grid-cols-1 md:grid-cols-12 gap-3.5 items-center">
          {/* Search Input */}
          <div className="md:col-span-6 relative">
            <Search className="w-4 h-4 text-ink-muted absolute left-4 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search stories, characters, or topics..."
              className="w-full pl-11 pr-10 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-medium text-navy placeholder:text-ink-muted focus:outline-none focus:border-warm-orange"
            />
            {query && (
              <button
                onClick={() => setQuery("")}
                className="absolute right-3 top-1/2 -translate-y-1/2 text-ink-muted hover:text-navy"
              >
                <X className="w-4 h-4" />
              </button>
            )}
          </div>

          {/* Age Filter */}
          <div className="md:col-span-3 flex items-center gap-2">
            <SlidersHorizontal className="w-4 h-4 text-muted-purple shrink-0" />
            <select
              value={ageGroup}
              onChange={(e) => setAgeGroup(e.target.value)}
              aria-label="Filter by age group"
              className="w-full py-3 px-3.5 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-semibold text-navy focus:outline-none focus:border-warm-orange"
            >
              {AGE_GROUPS.map((age) => (
                <option key={age} value={age}>
                  {age === "All" ? "All Ages (5–13)" : `Ages ${age}`}
                </option>
              ))}
            </select>
          </div>

          {/* Sort */}
          <div className="md:col-span-3">
            <select
              value={sort}
              onChange={(e) => setSort(e.target.value)}
              aria-label="Sort comics"
              className="w-full py-3 px-3.5 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-semibold text-navy focus:outline-none focus:border-warm-orange"
            >
              {SORT_OPTIONS.map((opt) => (
                <option key={opt.value} value={opt.value}>
                  Sort: {opt.label}
                </option>
              ))}
            </select>
          </div>
        </div>

        {/* Category Pills */}
        <div className="flex flex-wrap items-center gap-2">
          <button
            onClick={() => setCategory("All")}
            className={`px-4 py-1.5 rounded-full text-xs font-bold transition-colors ${
              category === "All"
                ? "bg-navy text-white"
                : "bg-cream-deep text-navy-soft hover:bg-[#EADEC9]"
            }`}
          >
            All Genres
          </button>
          {categories.map((cat) => (
            <button
              key={cat.slug}
              onClick={() => setCategory(cat.name)}
              className={`px-4 py-1.5 rounded-full text-xs font-bold transition-colors ${
                category.toLowerCase() === cat.name.toLowerCase()
                  ? "bg-warm-orange text-white shadow-sm"
                  : "bg-cream-deep text-navy-soft hover:bg-[#EADEC9]"
              }`}
            >
              {cat.name}
            </button>
          ))}
          {hasFilters && (
            <button
              onClick={clearFilters}
              className="ml-auto text-xs font-bold text-muted-purple hover:text-warm-orange underline"
            >
              Reset filters
            </button>
          )}
        </div>
      </div>

      {/* Results */}
      {error ? (
        <div className="bg-white rounded-3xl p-8 border border-red-200 text-center space-y-2">
          <p className="font-display text-xl font-bold text-navy">
            Unable to load comics
          </p>
          <p className="text-sm text-navy-soft">{error}</p>
        </div>
      ) : loading ? (
        <ComicGridSkeleton count={4} />
      ) : comics.length === 0 ? (
        <div className="bg-white rounded-3xl p-12 border border-[#EDE4D3] text-center space-y-4">
          <h3 className="font-display text-2xl font-bold text-navy">
            No matching comics found
          </h3>
          <p className="text-sm text-navy-soft max-w-md mx-auto">
            Try clearing your search or picking another age group or genre.
          </p>
          <button
            onClick={clearFilters}
            className="px-6 py-2.5 rounded-full bg-warm-orange text-white font-bold text-sm"
          >
            Show All Comics
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {comics.map((comic, idx) => (
            <ComicCard key={comic.id} comic={comic} index={idx} />
          ))}
        </div>
      )}
    </div>
  );
}
