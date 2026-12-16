# Koi pond portfolio

Personal site for Khadeeja Bandukwala, a koi pond where every lily pad is a project.

**Live:** https://khadeeja-bandukwala.vercel.app

- **Tailwind CSS** for styling (`src/input.css`, `tailwind.config.js`)
- **GSAP** for the swimming koi (MotionPathPlugin), water ripples and scroll reveals (ScrollTrigger)
- **Vercel** builds and hosts it (`vercel.json`, `npm run build`)
- Includes Cursor rules in `.cursor/rules/` so the project can be edited in Cursor with full context

`scripts/make_readme_svgs.py` also generates the animated koi pond SVGs used on my [GitHub profile](https://github.com/bandukwalak); Vercel serves them from `/readme/`.

## Run locally

```bash
npm install
npm run dev      # rebuilds dist/styles.css as you edit
# open index.html in a browser
```

All animation is turned off for visitors who set "reduce motion".
