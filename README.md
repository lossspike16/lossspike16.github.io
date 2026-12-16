# lossspike’s notebook

An English-language blog built with Quarto and GitHub Pages.

Site: https://lossspike16.github.io/

The initial site contains Home, Writing, About, and a 404 page. No actual articles are included. All site text and code were newly created for this scaffold; no pre-existing local documents are part of it.

## Local preview

Install [Quarto 1.11.9](https://quarto.org/docs/get-started/), then run from the repository root:

```sh
quarto preview --profile preview
```

The preview profile explicitly enables drafts locally. To check the production build:

```sh
quarto render
```

## GitHub Pages setup

1. Use repository `lossspike16.github.io` with default branch `main`.
2. In **Settings → Pages → Build and deployment → Source**, select **GitHub Actions**.
3. Push to `main`, or manually run **Build and publish blog** in Actions.
4. Check the deployed Home, Writing, and About pages and mobile navigation.

The workflow uploads `_site` and deploys it with the official Pages action. It requires no personal access token or `gh-pages` branch. Pull requests build without deploying.

## Add an article later

```sh
python3 scripts/new-post.py your-article-slug
```

This creates `posts/your-article-slug/index.qmd` and `references.bib` with `draft: true`.

1. Edit the title, description, date, categories, and Markdown / LaTeX body.
2. Keep images beside the article. Add BibTeX entries to `references.bib` and cite them with `[@citation-key]`.
3. Preview with `quarto preview --profile preview`. The production build blanks draft pages and excludes them from listings and search.
4. When ready, set `draft: false`, check the build, commit, and push to `main`.

`templates/` is excluded from the rendered site. `posts/_metadata.yml` supplies shared article settings for the table of contents, section numbering, and citations.

## Customize

- Site name, navigation, URL: `_quarto.yml`.
- Home and introduction: `index.qmd`, `about.qmd`.
- Article author and defaults: `posts/_metadata.yml`.
- Light and dark palettes: `theme.scss`, `theme-dark.scss`.
- Typography and mobile layout: `styles.css`.

The design takes inspiration from the quiet reading experience of [Lil’Log](https://lilianweng.github.io/) and the academic article structure of [Yuxuan Tong’s blog](https://tongyx361.github.io/blogs/). The source, styles, and text were written independently.
