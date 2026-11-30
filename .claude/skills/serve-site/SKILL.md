---
name: serve-site
description: Build and serve this Jekyll site locally for previewing (localhost:4000 with live reload), and stop the server. Use when asked to run, serve, preview, or browse the site locally, or to check that a change renders correctly before pushing.
---

# Serve the site locally

The site is built with Jekyll through the `github-pages` gem (see `Gemfile`), the same setup GitHub Pages uses to build it.

## Ruby

Use the Ruby 3.3 in `~/.rubies/ruby-3.3`. Put it first on PATH in every command:

```sh
export PATH="$HOME/.rubies/ruby-3.3/bin:$PATH"
```

- macOS's own `/usr/bin/ruby` (2.6) is too old for `github-pages`. Don't use it.
- Homebrew no longer has prebuilt packages for this macOS version (14): `brew install ruby@3.3` tries to compile LLVM and Rust from source. Don't use it.
- If `~/.rubies/ruby-3.3/bin/ruby` is missing, rebuild it from source:
  1. Download the latest 3.3.x tarball from https://cache.ruby-lang.org/pub/ruby/3.3/ and check its SHA-256 against https://cache.ruby-lang.org/pub/ruby/index.txt.
  2. Download libyaml 0.2.5 from https://github.com/yaml/libyaml/releases.
  3. Build libyaml with `./configure --prefix=$HOME/.rubies/ruby-3.3 && make && make install`.
  4. Build Ruby with `./configure --prefix=$HOME/.rubies/ruby-3.3 --with-openssl-dir=$(brew --prefix openssl@3) --with-libyaml-dir=$HOME/.rubies/ruby-3.3 --with-readline-dir=$(brew --prefix readline) --with-gmp-dir=$(brew --prefix gmp) --disable-install-doc && make -j8 && make install`.

  Do the build in a scratch directory, never in the repo. It takes about 5–10 minutes. Afterwards, run `gem install bundler`.

## Start

From the repo root:

```sh
export PATH="$HOME/.rubies/ruby-3.3/bin:$PATH"
bundle install            # only needed the first time or after Gemfile changes
bundle exec jekyll serve --livereload
```

- Run it in the background, since it keeps running until stopped.
- It's ready once the output shows `Server running...`. Check with `curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:4000/`, which should print `200`.
- The site is at http://localhost:4000. With `--livereload`, the browser refreshes whenever a file is saved.
- Add `--unpublished` to include pages marked `published: false` (the drafts).
- For a one-off build without a server, use `bundle exec jekyll build`, which writes the site to `_site/`.

## Stop

Stop the background task. Then check that nothing is still listening on port 4000 (the site) or 35729 (live reload):

```sh
lsof -iTCP:4000 -iTCP:35729 -sTCP:LISTEN
```

## Expected local-only differences

These appear only locally and don't affect the live site:

- **GitHub Metadata warning:** the build prints "No GitHub API authentication could be found". It's harmless.
- **Footer line:** the footer shows "... maintained by andraugust", because without GitHub authentication Jekyll can't tell this is a personal site rather than a project site. The live site hides that line.
- **Localhost URLs:** canonical and `og:url` tags point to `http://localhost:4000` instead of the real domain.
- **Disqus noise:** the Disqus embed loads locally too, along with its ad and tracking requests. Those requests show up as console errors and failed requests (for example viglink, rlcdn, pubmatic, csp.withgoogle). They aren't site bugs. When testing in a script, block `**/*disqus*/**` to keep them out of the results.

## Browser testing with Playwright

For real phone widths, clicking, hover states or console errors, use Playwright with the installed Google Chrome (`channel="chrome"`, so no browser download is needed):

```sh
python3 -m venv <scratchpad>/pw && <scratchpad>/pw/bin/pip install playwright
```

Plain headless Chrome screenshots can't go narrower than 500px. Playwright's device profiles can, for example `p.devices["iPhone SE"]` (320px) and `p.devices["iPhone 13"]` (390px). On post pages, wait for MathJax 2 to finish before measuring: `MathJax.Hub.queue.pending === 0 && MathJax.Hub.queue.running === 0`. To check for sideways scrolling, compare `document.documentElement.scrollWidth` with `clientWidth`.

`_site/`, `Gemfile.lock` and `.jekyll-cache/` are in `.gitignore`.
