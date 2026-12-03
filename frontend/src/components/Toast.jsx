import { AnimatePresence, motion } from "framer-motion";
import { Award, CheckCircle2, Info, AlertCircle } from "lucide-react";
import { useLibrary } from "../context/LibraryContext";

export default function Toast() {
  const { toast } = useLibrary();

  const styles = {
    success: "bg-white border-emerald-200 text-navy",
    badge: "bg-sun-soft border-soft-yellow text-navy",
    warning: "bg-orange-50 border-warm-orange/40 text-navy",
    info: "bg-white border-lavender-mid text-navy",
  };

  const icons = {
    success: <CheckCircle2 className="w-5 h-5 text-emerald-600 shrink-0" />,
    badge: <Award className="w-5 h-5 text-warm-orange shrink-0" />,
    warning: <AlertCircle className="w-5 h-5 text-warm-orange shrink-0" />,
    info: <Info className="w-5 h-5 text-muted-purple shrink-0" />,
  };

  return (
    <div className="fixed bottom-5 right-5 z-50 pointer-events-none">
      <AnimatePresence>
        {toast && (
          <motion.div
            key={toast.id}
            initial={{ opacity: 0, y: 18, scale: 0.96 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 12, scale: 0.96 }}
            className={`pointer-events-auto flex items-center gap-3 px-4 py-3 rounded-2xl border-2 shadow-book max-w-sm ${
              styles[toast.type] || styles.info
            }`}
          >
            {icons[toast.type] || icons.info}
            <p className="text-sm font-semibold">{toast.message}</p>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
