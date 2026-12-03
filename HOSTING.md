# Hosting and sharing the BSAM reference

The selected sharing route is the **[private BSAM documentation repository](https://github.com/uta-dasp/bsam-api-docs)**. Colleagues read the Markdown through GitHub after accepting a repository invitation. An optional searchable website can also be built locally from the same Markdown, with navigation, full-text search, code copying and light/dark themes.

## Share the private repository

An administrator can invite colleagues under the repository's **Settings > Collaborators** (or **Collaborators and teams** for an organization). Use GitHub usernames or email addresses and grant read access where the account supports role selection. Personal repositories grant collaborator write access; organization repositories support a distinct Read role. See [personal repository permissions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository) and [organization roles](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization). Invited colleagues must accept before private content is visible. Sharing a private repository URL alone does not grant access.

For this repository, open [Manage access and invitations](https://github.com/uta-dasp/bsam-api-docs/settings/access).

GitHub search and the documentation's README and routine index work directly in the repository. No separate website deployment is required for this route.

## Private access

A **private GitHub repository does not automatically make its GitHub Pages website private**. Privately published project sites require an organization using GitHub Enterprise Cloud. Readers must have read access to the source repository. These are GitHub's hosting requirements, not a setting implemented by the static site. See [GitHub's private Pages documentation](https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/about-privately-published-github-pages-sites).

The optional GitHub Actions workflow runs **manually only** and builds the site as an artifact. It has no Pages deployment permission or publishing step. It also requires the repository to be private. Private publication should be enabled only after the owner confirms that the repository's Pages visibility is private. A `robots.txt` file discourages indexing but supplies no authentication or access control.

For a personal account or organization without private Pages entitlement, colleagues can still read the Markdown through an invited-collaborator private repository. A separate authenticated host is needed for the rendered website.

## Build locally

With Python 3.10 or later:

```powershell
python -m pip install -r tools/site-requirements.txt
python tools/build_site.py
```

The builder stages the documented content in `.site-source` and writes the deployable static output to `.site`. These generated directories are excluded from Git. Staging converts README links to index-page links without editing the original Markdown. It includes the synthetic example and referenced JSON evidence downloads; it excludes solver source, executables and original manuals.

To preview privately on this computer:

```powershell
python tools/build_site.py --serve
```

Then open `http://127.0.0.1:8000`. The preview binds only to the loopback interface.

## Update the site

Edit the original Markdown and rebuild. The source-file catalogue and alphabetical index are available through navigation and full-text search, including source pages omitted from the concise sidebar. The build checks Markdown links and generates a browser-local search index; it does not execute BSAM.

The styling is in `site_assets/stylesheets/bsam.css` and the navigation in `mkdocs.yml`. The site uses pinned versions of [MkDocs](https://www.mkdocs.org/user-guide/configuration/) and [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/). Deployment configuration and colleague access belong to the hosting account.
