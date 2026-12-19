/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./index.html", "./js/**/*.js"],
  theme: {
    extend: {
      colors: {
        // clear teal pond water
        pond: {
          950: "#061d21",
          900: "#08262b",
          800: "#0c3238",
          700: "#0f3b42",
          600: "#165a60",
          400: "#2f8a8c",
          200: "#a9d6d0",
          100: "#d8eeea",
        },
        pad: { dark: "#3f6f33", DEFAULT: "#5f9b4c", light: "#9cc77f" },
        stone: { dark: "#a9a395", DEFAULT: "#d9d4c7", light: "#f1ede5" },
        koi: { orange: "#f0641e", red: "#e0442a", gold: "#f5b331", cream: "#f7f2ea" },
        lotus: { DEFAULT: "#f2b1c1", deep: "#c96f88" },
      },
      fontFamily: {
        // Le Petit Cochon when installed; Grandstander is the free stand-in
        display: ['"Le Petit Cochon"', '"Le petit cochon"', '"Grandstander"', "system-ui", "sans-serif"],
        body: ['"Inter"', "system-ui", "sans-serif"],
      },
    },
  },
  plugins: [],
};
