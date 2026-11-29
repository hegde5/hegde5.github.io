# hegde5.github.io

Source for my personal site: https://hegde5.github.io

A single static page with three views you can switch between: Windows 95,
Terminal, and a plain "Easy read" layout. No framework and no bundler.
GitHub Pages serves the files as they are.

## Layout

- `index.html`: the page. Content (experience, projects, links) lives in the
  `ME` block at the top of the `<script>`.
- `posts/`: blog posts as markdown. `posts/index.json` is generated.
- `tools/build_index.py`: generates `posts/index.json`, the list of posts the
  site reads. It is the only generated file.
- `marked.min.js`: markdown renderer, vendored.

## Writing a post

Add a `.md` file to `posts/`, with lowercase letters, digits and dashes in
the name, starting with a header:

    ---
    title: Post title
    date: 2026-12-01
    summary: One line for the blog card.
    tags: kafka, platform
    ---
    Post body in markdown.

When a post is pushed, a GitHub Action (`.github/workflows/build-index.yml`)
regenerates `posts/index.json` and commits it. It doesn't deploy anything.
To do it by hand, run `python3 tools/build_index.py` before committing.

- `draft: true` hides a post.
- `tags: til` adds a TIL ("Today I Learned") badge.
- Posts hosted elsewhere go in the `ME` block in `index.html`.

## Running locally

    python3 -m http.server

Then open http://localhost:8000. Opening the file directly won't load posts,
because the browser blocks `fetch` on `file://`.

## Hosting

Served by GitHub Pages straight from the `main` branch, root folder. There is
no deploy workflow.

## License

The code is MIT licensed (see `LICENSE`). The text on the site and the blog
posts are © Vinay Hegde, all rights reserved.
