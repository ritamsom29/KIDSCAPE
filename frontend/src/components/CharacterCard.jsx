import { Link } from "react-router-dom";
import { motion } from "framer-motion";
import { Sparkles, ArrowRight } from "lucide-react";
import { resolveAssetUrl } from "../services/api";

export default function CharacterCard({ character, index = 0 }) {
  const firstComicSlug = (character.comic_slugs || "").split(",")[0]?.trim();

  return (
    <motion.div
      initial={{ opacity: 0, y: 14 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.35, delay: index * 0.05 }}
      className="bg-white rounded-3xl border border-[#EDE4D3] shadow-card hover:shadow-book transition-all p-5 flex flex-col justify-between gap-4"
    >
      <div className="space-y-4">
        <div
          className="aspect-square rounded-2xl overflow-hidden p-3 flex items-center justify-center"
          style={{ backgroundColor: character.badge_color || "#ECE6F9" }}
        >
          <img
            src={resolveAssetUrl(character.character_image)}
            alt={character.name}
            loading="lazy"
            className="w-full h-full object-cover rounded-xl"
          />
        </div>

        <div className="space-y-1.5">
          <div className="flex items-center justify-between gap-2">
            <h3 className="font-display text-xl font-bold text-navy">
              {character.name}
            </h3>
            <span className="inline-flex items-center gap-1 text-[11px] font-bold px-2.5 py-1 rounded-full bg-soft-lavender text-muted-purple">
              <Sparkles className="w-3 h-3" /> Hero
            </span>
          </div>
          <p className="text-xs font-bold uppercase tracking-wider text-warm-orange">
            {character.role_title}
          </p>
          <p className="text-sm text-navy-soft leading-relaxed">
            {character.description}
          </p>
        </div>
      </div>

      <div className="pt-3 border-t border-[#F2EADD] space-y-2.5">
        <p className="text-xs text-ink-muted">
          <strong className="text-navy">Personality:</strong> {character.personality}
        </p>
        {firstComicSlug && (
          <Link
            to={`/comics/${firstComicSlug}`}
            className="inline-flex items-center gap-1.5 text-xs font-bold text-muted-purple hover:text-warm-orange transition-colors"
          >
            Read {character.name}'s Story <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        )}
      </div>
    </motion.div>
  );
}
