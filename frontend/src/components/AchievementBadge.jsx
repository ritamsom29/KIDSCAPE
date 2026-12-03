import {
  Award,
  BookmarkCheck,
  BookOpenCheck,
  Compass,
  Heart,
  Sparkles,
  Trophy,
} from "lucide-react";

const ICON_MAP = {
  Sparkles,
  Compass,
  BookOpenCheck,
  Trophy,
  BookmarkCheck,
  Heart,
  Award,
};

export default function AchievementBadge({ badge, locked = false }) {
  const IconComponent = ICON_MAP[badge.badge_icon || badge.icon] || Award;

  return (
    <div
      className={`rounded-3xl border p-4 flex items-center gap-3.5 transition-all ${
        locked
          ? "bg-cream-deep/60 border-[#E8DEC8] opacity-60"
          : "bg-white border-soft-yellow shadow-card"
      }`}
    >
      <div
        className={`w-12 h-12 rounded-2xl flex items-center justify-center shrink-0 ${
          locked
            ? "bg-[#E9E1D2] text-ink-muted"
            : "bg-sun-soft text-warm-orange border border-soft-yellow"
        }`}
      >
        <IconComponent className="w-6 h-6" />
      </div>
      <div className="min-w-0">
        <h4 className="font-display text-base font-bold text-navy truncate">
          {badge.achievement_name || badge.name}
        </h4>
        <p className="text-xs text-navy-soft leading-snug">
          {badge.description}
        </p>
      </div>
    </div>
  );
}
