# luoxd1996.github.io

Personal homepage of Xiangde Luo, served by GitHub Pages as a single static page.

## Updating the page

All content lives in [`src/content.py`](src/content.py): bio, news, selected papers, open-source repositories,
experience, honors and service. After editing it, rebuild `index.html` from the repository root:

```bash
python3 src/build.py
```

The layout and styles are in [`src/build.py`](src/build.py). The build uses only the Python standard library.

## Layout

| Path | Contents |
|---|---|
| `index.html` | The generated page. Do not edit by hand; it is overwritten by the build. |
| `src/` | `content.py` (what the page says) and `build.py` (how it is rendered). |
| `assets/photo.jpg` | Profile photo. |
| `assets/thumbs/` | Paper figures shown next to each selected publication. |
| `files/xiangde_luo_cv.pdf` | The CV. It keeps this address so existing links to it keep working. |
| `about/`, `cv/`, `publications/`, … | Redirects from the previous site's addresses to sections of the new page. |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are, without running Jekyll. |

## Adding a selected paper

1. Put its main figure in `assets/thumbs/<key>.jpg` (any aspect ratio; about 720–1000 px wide).
2. Add a `P(...)` entry to `PUBS` in `src/content.py` with `thumb="<key>"` and the research area
   (`"path"`, `"rt"` or `"seg"`).
3. Run `python3 src/build.py`.

The previous Jekyll (AcademicPages) site is preserved in the history at commit `fb95c71`
(`git checkout fb95c71` to view it).
