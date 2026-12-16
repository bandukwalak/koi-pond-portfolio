/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./index.html", "./js/**/*.js"],
  theme: {
    extend: {
      colors: {
        pond: {
          950: "#071a16",
          900: "#0b241f",
          800: "#11342c",
          700: "#174539",
          600: "#1f5a4b",
          400: "#3f8f78",
          200: "#9cc9b6",
        },
        pad: { dark: "#4f7a3f", DEFAULT: "#6f9a55", light: "#9dbf7c", vein: "#3f6431" },
        stone: { dark: "#b9a684", DEFAULT: "#dccbaa", light: "#efe5d1" },
        koi: { red: "#d8452b", orange: "#e8742f", cream: "#f6efe3" },
        lotus: { DEFAULT: "#e9a3b5", deep: "#c96f88", gold: "#e2b04a" },
      },
      fontFamily: {
        // Cooper BT / ITC Avant Garde Gothic when installed, free lookalikes otherwise
        display: ['"Cooper BT"', '"Cooper Lt BT"', '"Cooper Md BT"', '"Cooper Black"', '"Fraunces"', "Georgia", "serif"],
        body: ['"ITC Avant Garde Gothic"', '"ITC Avant Garde Gothic Std"', '"Avant Garde"', '"AvantGarde Bk BT"', '"Questrial"', "system-ui", "sans-serif"],
      },
    },
  },
  plugins: [],
};
