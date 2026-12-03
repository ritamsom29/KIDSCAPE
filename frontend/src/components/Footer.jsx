import { Link } from "react-router-dom";
import { BookOpen, Heart, ShieldCheck, Volume2, FileDown } from "lucide-react";

export default function Footer() {
  return (
    <footer className="bg-[#F4ECDC] border-t border-[#E6DBC5] mt-20">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-14">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-10">
          <div className="md:col-span-2 space-y-4">
            <Link to="/" className="inline-flex items-center gap-2.5">
              <div className="w-10 h-10 rounded-2xl bg-warm-orange text-white flex items-center justify-center">
                <BookOpen className="w-5 h-5" />
              </div>
              <span className="font-display text-2xl font-bold text-navy">
                KIDSCAPE
              </span>
            </Link>
            <p className="text-navy-soft text-sm leading-relaxed max-w-md">
              A magical, ad-free digital comic book universe crafted for young
              readers aged 5–13. Realistic 3D page turns, cozy audio narration,
              and printable editions built with care for families.
            </p>
            <div className="flex flex-wrap gap-3 pt-1">
              <span className="inline-flex items-center gap-1.5 text-xs font-semibold px-3 py-1.5 rounded-full bg-white text-navy-soft border border-[#E6DBC5]">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-600" /> Safe & Ad-Free
              </span>
              <span className="inline-flex items-center gap-1.5 text-xs font-semibold px-3 py-1.5 rounded-full bg-white text-navy-soft border border-[#E6DBC5]">
                <Volume2 className="w-3.5 h-3.5 text-muted-purple" /> Story Narration
              </span>
              <span className="inline-flex items-center gap-1.5 text-xs font-semibold px-3 py-1.5 rounded-full bg-white text-navy-soft border border-[#E6DBC5]">
                <FileDown className="w-3.5 h-3.5 text-warm-orange" /> Printable PDFs
              </span>
            </div>
          </div>

          <div>
            <h4 className="font-display text-base font-bold text-navy mb-3">
              Discover
            </h4>
            <ul className="space-y-2.5 text-sm text-navy-soft font-medium">
              <li>
                <Link to="/explore" className="hover:text-warm-orange transition-colors">
                  Explore Comics
                </Link>
              </li>
              <li>
                <Link to="/categories" className="hover:text-warm-orange transition-colors">
                  Browse Categories
                </Link>
              </li>
              <li>
                <Link to="/characters" className="hover:text-warm-orange transition-colors">
                  Meet Characters
                </Link>
              </li>
              <li>
                <Link to="/library" className="hover:text-warm-orange transition-colors">
                  My Library & Badges
                </Link>
              </li>
            </ul>
          </div>

          <div>
            <h4 className="font-display text-base font-bold text-navy mb-3">
              For Families
            </h4>
            <ul className="space-y-2.5 text-sm text-navy-soft font-medium">
              <li>
                <Link to="/parent" className="hover:text-warm-orange transition-colors">
                  Parent Dashboard
                </Link>
              </li>
              <li>
                <Link to="/auth" className="hover:text-warm-orange transition-colors">
                  Reader Sign In
                </Link>
              </li>
              <li>
                <span className="text-ink-muted">Ages 5–13 Curated</span>
              </li>
              <li>
                <span className="text-ink-muted">Cloudflare R2 + Supabase</span>
              </li>
            </ul>
          </div>
        </div>

        <div className="mt-12 pt-6 border-t border-[#E2D6BF] flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-ink-muted font-medium">
          <p>© {new Date().getFullYear()} KIDSCAPE Digital Publishing. Made for curious young minds.</p>
          <p className="inline-flex items-center gap-1">
            Crafted with <Heart className="w-3.5 h-3.5 text-warm-orange fill-warm-orange" /> for joyful reading
          </p>
        </div>
      </div>
    </footer>
  );
}
