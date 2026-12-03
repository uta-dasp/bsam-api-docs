# Hosting and sharing the BSAM reference

The documentation is published at **[uta-dasp.github.io/bsam-api-docs](https://uta-dasp.github.io/bsam-api-docs/)**. Share this URL with colleagues; the website and [source repository](https://github.com/uta-dasp/bsam-api-docs) are public and require no invitation or sign-in.

## Automatic publication

The workflow in `.github/workflows/docs-build.yml` runs when a commit is pushed to `main`, or when an administrator starts it manually. It validates Markdown links and catalogue records, builds the searchable MkDocs site, uploads the `.site` directory as a GitHub Pages artifact, and deploys it through the `github-pages` environment.

The source is configured in **[Settings > Pages](https://github.com/uta-dasp/bsam-api-docs/settings/pages)** as **GitHub Actions**. The publishing workflow uses read-only repository access during the build and Pages/OIDC write permissions in the deployment job.

To update the published content:

1. Edit the original Markdown, examples, navigation or styling.
2. Validate and preview locally if needed.
3. Commit and push the changes to `main`.
4. Check **[Actions > Publish BSAM documentation](https://github.com/uta-dasp/bsam-api-docs/actions/workflows/docs-build.yml)** for a successful build and deployment.
5. Share the website URL or a direct page link.

To rebuild without editing, open the workflow above and select **Run workflow** for `main`. A failed validation/build prevents the deployment job from running.

## Build locally

With Python 3.10 or later:

```powershell
python -m pip install -r tools/site-requirements.txt
python tools/build_site.py
```

The builder stages content in `.site-source` and writes static output to `.site`. Both generated directories are excluded from Git. README links become index-page links in staging; the original Markdown remains suitable for browsing on GitHub. The site includes the synthetic example and referenced JSON evidence downloads.

To preview on this computer:

```powershell
python tools/build_site.py --serve
```

Then open `http://127.0.0.1:8000`. The preview binds to the loopback interface.

## Site configuration

`mkdocs.yml` defines the publication URL, navigation, search and light/dark themes. Styling is in `site_assets/stylesheets/bsam.css`. The site uses pinned [MkDocs](https://www.mkdocs.org/user-guide/configuration/) and [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) packages. The source-file catalogue and routine index are searchable even when their individual pages are omitted from the concise sidebar.

The public site is configured for `https://uta-dasp.github.io/bsam-api-docs/`; update `site_url` and the generated sitemap URL if its host or project path changes. GitHub's [custom-workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) describes the Pages artifact and deployment requirements.
