# Editing your portfolio

Open this repository folder in VS Code. Your text and calculations are still editable Markdown.

- **Home introduction and contact links:** `_data/profile.yml`
- **Homepage layout:** `index.md`
- **Project text and tables:** the individual Markdown files in `_projects/`
- **Project cover images:** change the `image:` path at the top of each project file. Images are stored in `assets/images/`.
- **Project order:** change the `order:` number at the top of each project file.
- **Nutcracker cross-section analysis:** now inside `_projects/03.01.2026-nutcracker.md`, under “Nutcracker Cross Section.” The previous page address redirects to this section.
- **CV:** edit the sample résumé text in `_pages/cv.md`. The CV page is text only.
- **Colors and spacing:** `assets/css/main.scss`. The dark green accent is `#1d2e20`.
- **Shared project layout:** `_layouts/project.html`

To preview the Jekyll source locally after installing the dependencies in the Gemfile:

```sh
bundle install
bundle exec jekyll serve
```

Open the local address printed by Jekyll, including `/sp26-portfolio-ilanayousuf/`.
