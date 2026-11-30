# Turtles at the Bottom

Source for [turtles-at-the-bottom.com](https://turtles-at-the-bottom.com), a Jekyll site hosted on GitHub Pages and built on a customized copy of the [Slate](https://github.com/pages-themes/slate) theme.

## Layout

- `*.md` at the root: one file per post, with its images in a matching folder (e.g. `bellman.md` → `bellman/`).
- `_data/posts.yml`: the list of posts shown on the homepage.
- `index_icons/`: homepage thumbnails.
- `_layouts/default.html`, `_sass/`, `assets/`: the theme.
- `tabs_raw/` → `make_songbook.py` → `songbook.html` and `tabs_html/`: the songbook.

## Adding a post

1. Write `my-post.md` with front matter (`title:`, optionally `description:`).
2. Add an entry to `_data/posts.yml`.
3. To keep a page unpublished, add `published: false` to its front matter.

## Local preview

```sh
bundle install
bundle exec jekyll serve
```

## Songbook

Add a tab as `tabs_raw/<Artist>-<Song_Name>.txt`, then run `python make_songbook.py`.
