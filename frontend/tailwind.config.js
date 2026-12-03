/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        cream: "#FDF9F1",
        "cream-deep": "#F6EFE2",
        "warm-white": "#FFFFFF",
        "soft-lavender": "#ECE6F9",
        "lavender-mid": "#D8CCF5",
        "sky-soft": "#E1F1FD",
        "sky-accent": "#5BA8E6",
        "warm-orange": "#F27D42",
        "orange-hover": "#DE682C",
        "muted-purple": "#7B68AE",
        "soft-yellow": "#FDE68A",
        "sun-soft": "#FFF6D6",
        navy: "#18243E",
        "navy-soft": "#3D4B66",
        "ink-muted": "#6B7892",
      },
      fontFamily: {
        display: ['"Fredoka"', "system-ui", "sans-serif"],
        sans: ['"Plus Jakarta Sans"', "system-ui", "sans-serif"],
      },
      boxShadow: {
        book: "0 18px 40px -15px rgba(24, 36, 62, 0.16)",
        card: "0 10px 28px -10px rgba(24, 36, 62, 0.09)",
        pill: "0 6px 18px -6px rgba(242, 125, 66, 0.4)",
      },
      borderRadius: {
        "3xl": "1.5rem",
        "4xl": "2rem",
      },
    },
  },
  plugins: [],
};
