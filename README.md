# GitHub Actions build kit for Presentation Design System

Copy `scripts/` and `.github/` into the root of your repository. Do not commit `dist/`.

## Expected repository layout

```text
presentation-design-system/
  SKILL.md
  README.md
  foundations/
  information-design/
  visual-styles/
  visual-representations/
  motion/
  design-intelligence/
  production/
  quality/
  agents/ui_metadata.yaml     # optional
  scripts/build-skill.py
  scripts/validate-links.py
  .github/workflows/build-skill.yml
```

Keep the Markdown modules at the repository root, as previously proposed. `SKILL.md` should link to these source paths (e.g. `visual-styles/technical-blueprint.md`). During packaging, the build script copies the modules to `presentation-designer/references/` and rewrites links in `SKILL.md` to match. Links within the modules remain valid because their relative folder structure is preserved.

## Local build

```bash
python scripts/validate-links.py --root .
python scripts/build-skill.py --root . --output dist/skill.zip
```

## GitHub usage

- Push to `main`: validate and upload a downloadable Actions artifact (`presentation-designer-skill`).
- Open a pull request to `main`: validate and build without publishing a release.
- Push an annotated or lightweight tag such as `v1.2.0`: validate, build, and publish `skill.zip` as a GitHub Release asset.
- `workflow_dispatch`: run manually from Actions.

```bash
git tag v1.2.0
git push origin v1.2.0
```

Repository Actions must be enabled; GitHub Release creation needs `contents: write` permission. The release job runs only after a successful build. If a release with that tag already exists, the release command will fail rather than overwrite it.

## Boundaries

- Local Markdown file targets are checked. Remote URLs and anchor fragments are not verified.
- The build checks frontmatter presence and name/description, but is not a full semantic skill audit.
- The ZIP must be under 25 MiB. It contains the Skill, not the build scripts or tests.
- Existing installed AI Skills do not update automatically when GitHub builds a new ZIP.
- This kit assumes the **flat source module layout** above, not the nested `references/design-system/` layout of the previous ZIP. Move the module folders to the repository root before using it.
