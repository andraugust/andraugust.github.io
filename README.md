# Turtles at the Bottom

Source for [turtles-at-the-bottom.com](https://turtles-at-the-bottom.com), a Jekyll site hosted on GitHub Pages and built on a customized copy of the [Slate](https://github.com/pages-themes/slate) theme.

## Layout

- `*.md` at the root: one file per post, with its images in a matching folder (e.g. `bellman.md` → `bellman/`).
- `index.md`: the homepage, which lists every page whose front matter has a `thumb:`.
- `index_icons/`: homepage thumbnails.
- `_layouts/default.html`, `_sass/`, `assets/`: the theme.
- `tabs_raw/` → `make_songbook.py` → `songbook.html` and `tabs_html/`: the songbook.

## Adding a post

1. Add a square thumbnail to `index_icons/`.
2. Write `my-post.md`, starting with front matter:

   ```yaml
   ---
   layout: default
   title: "My Post Title"
   date: 2026-12-01
   description: "Blurb shown on the homepage and used as the meta description. HTML allowed."
   thumb: index_icons/my-post.png
   ---
   ```

   The homepage lists posts newest first by `date` and shows it as `12/2026`. Optional fields:
   - `home_title:` a different title for the homepage.
   - `alt:` thumbnail alt text (defaults to "‹title› thumbnail").
   - `date_label:` text shown instead of the date. A post without a `date` goes at the end, like the songbook.
3. To keep a page unpublished, add `published: false` to its front matter. To publish it but keep it off the homepage, leave out `thumb:`.

## Local preview

```sh
bundle install
bundle exec jekyll serve
```

## Songbook

Add a tab as `tabs_raw/<Artist>-<Song_Name>.txt`, then run `python make_songbook.py`.
