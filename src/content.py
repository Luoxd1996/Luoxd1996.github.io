"""Homepage content (v2). Source of truth: Xiangde_Luo_Academic_CV.pdf, updated 2026-11-28."""

SITE = "https://luoxd1996.github.io"
F = SITE + "/files/"
ME = "Xiangde Luo"


def _a(text, url):
    return f'<a href="{url}">{text}</a>'


PROFILE = {
    "name": ME,
    "role": "Postdoctoral Scholar",
    "org": "Department of Radiation Oncology<br>Stanford University School of Medicine",
    "email": "luoxd96@stanford.edu",
    "email2": "luoxd1996@gmail.com",
    "photo": "assets/photo.jpg",
    "keywords": ["Computational pathology", "Multimodal foundation models", "AI for Science", "Spatial omics"],
}

# Google Scholar, retrieved 2026-11-28 (from the CV)
METRICS = [("20,000+", "citations"), ("32", "h-index"), ("48", "i10-index")]
METRICS_NOTE = "Google Scholar, Nov 2026"

# Shown shortest to longest; among equal lengths, in this order. Look links up by label, not position.
LINKS = [
    ("Email", "mailto:luoxd96@stanford.edu"),
    ("ORCID", "https://orcid.org/0000-0001-8574-0005"),
    ("GitHub", "https://github.com/Luoxd1996"),
    ("LinkedIn", "https://www.linkedin.com/in/xiangde-luo-b10376205"),
    ("CV (PDF)", F + "xiangde_luo_cv.pdf"),
    ("Google Scholar", "https://scholar.google.com/citations?user=dD4HLS4AAAAJ&hl=en"),
    ("Stanford Profile", "https://profiles.stanford.edu/xiangde-luo"),
]
LINK_URL = dict(LINKS)

BIO = [
    'I am a postdoctoral scholar in the Department of Radiation Oncology at Stanford University School of Medicine, '
    'working with ' + _a("Prof. Ruijiang Li", "https://scholar.google.com/citations?user=Y89JnCYAAAAJ&hl=en") + '. '
    'My research develops AI for precision oncology using routine pathology slides, ranging from disease diagnosis '
    'and the prediction of biomarkers, prognosis and treatment response to linking tissue morphology with spatial '
    'omics for biological discovery.',
    'I build computational pathology methods and multimodal foundation models to understand how molecular signals '
    'and cellular neighborhoods relate to cancer outcomes and treatment response, and to discover predictive biomarkers.',
    'I received my Ph.D. (2024) and B.Eng. (2018) from the University of Electronic Science and Technology of China, '
    'advised by ' + _a("Prof. Shaoting Zhang", "https://scholar.google.com/citations?user=oiBMWK4AAAAJ&hl=zh-CN") + '. '
    'During my Ph.D. I developed widely used methods and open-source tools for annotation-efficient medical image '
    'segmentation. I have also led international benchmark challenges for radiotherapy planning, including '
    + _a("SegRap2023", "https://segrap2023.grand-challenge.org/") + ' and '
    + _a("SegRap2025", "https://hilab-git.github.io/SegRap2025_Challenge/") + ' at MICCAI and '
    + _a("MMIS 2024", "https://mmis2024.vercel.app/") + ' at ACM Multimedia.',
]

NEWS = [
    ("2026-10", "Oct 2026",
     f'<b>ELF</b> was published in <i>Cancer Cell</i> as a {_a("Featured Article", "https://www.sciencedirect.com/science/article/pii/S1535610826003855")}, '
     f'with an accompanying {_a("Preview", "https://www.sciencedirect.com/science/article/pii/S1535610826003909")} and coverage in '
     f'{_a("Cancer Discovery News", "https://doi.org/10.1158/2159-8290.CD-NW2026-0093")}.'),
    ("2026-10", "Oct 2026",
     f'Listed in the Stanford/Elsevier {_a("World’s Top 2% Scientists", "https://topresearcherslist.com/Home/Profile/1186355")} for the second year.'),
    ("2026-09", "Sep 2026",
     f'<b>CELLO</b>, single-cell spatial transcriptomics prediction from histology, was accepted to <i>NeurIPS 2026</i>. '
     f'Congratulations to {_a("Zijun Gao", "https://scholar.google.co.uk/citations?user=1uyjK9IAAAAJ&hl=en")}.'),
    ("2026-08", "Aug 2026",
     f'<b>nnMIL</b> was published in <i>Nature Biomedical Engineering</i> '
     f'({_a("paper", "https://www.nature.com/articles/s41551-026-01767-8")}, '
     f'{_a("research briefing", "https://www.nature.com/articles/s41551-026-01766-9")}).'),
    ("2026-07", "Jul 2026", f'Serving as Area Chair for {_a("AAAI 2027", "https://aaai.org/conference/aaai/aaai-27/")}.'),
    ("2026-02", "Feb 2026", 'Serving as Area Chair for MICCAI 2026.'),
    # ---- earlier (collapsed) ----
    ("2025-11", "Nov 2025", f'Released the {_a("nnMIL", "https://github.com/Luoxd1996/nnMIL")} codebase for computational pathology research.'),
    ("2025-09", "Sep 2025", f'Listed in the {_a("World’s Top 2% Scientists", "https://topresearcherslist.com/Home/Profile/1186355")} (2025).'),
    ("2025-05", "May 2025", 'Served as Area Chair for MICCAI 2025.'),
    ("2024-12", "Dec 2024",
     f'The {_a("SegRap2023", "https://segrap2023.grand-challenge.org/")} benchmark report was accepted to <i>Medical Image Analysis</i>. '
     f'We are organizing {_a("SegRap2025", "https://hilab-git.github.io/SegRap2025_Challenge/")} at MICCAI 2025.'),
    ("2024-11", "Nov 2024", 'Joined Stanford University School of Medicine as a postdoctoral scholar with Prof. Ruijiang Li.'),
    ("2024-11", "Nov 2024", 'Multi-center, multi-rater NPC tumor delineation with active learning was accepted to the <i>Red Journal</i> (IJROBP).'),
    ("2024-06", "Jun 2024",
     f'Three papers accepted to MICCAI 2024: {_a("RAOS", "https://arxiv.org/pdf/2406.13674")}, '
     f'{_a("SFADA-UWF-SLO", "https://arxiv.org/pdf/2406.13645")} and {_a("UGTST", "https://arxiv.org/pdf/2407.02893")}.'),
    ("2024-06", "Jun 2024", 'Dual-reference source-free active domain adaptation for NPC segmentation was accepted to <i>IEEE TMI</i>.'),
    ("2024-05", "May 2024", 'Defended my Ph.D.'),
    ("2023-04", "Apr 2023", f'Launched the {_a("SegRap2023", "https://segrap2023.grand-challenge.org")} challenge at MICCAI 2023: GTVnx, GTVnd and 45 OARs for NPC radiotherapy.'),
    ("2023-01", "Jan 2023", f'Robust NPC tumor delineation on multi-center MRI was accepted to <i>Radiotherapy and Oncology</i>.'),
    ("2022-09", "Sep 2022", f'{_a("WORD", "https://github.com/HiLab-git/WORD")}, a large abdominal organ CT dataset and benchmark, was accepted to <i>Medical Image Analysis</i>.'),
    ("2022-07", "Jul 2022", f'{_a("SSL4MIS", "https://github.com/HiLab-git/SSL4MIS")} passed 1,000 GitHub stars.'),
    ("2022-06", "Jun 2022", f'Received a {_a("MICCAI 2022 Student Travel Award", "https://conferences.miccai.org/2022/en/MICCAI-2022-STUDENT-TRAVEL-AWARDS.html")}.'),
    ("2022-06", "Jun 2022", 'Uncertainty rectified pyramid consistency (URPC) was accepted to <i>Medical Image Analysis</i>.'),
    ("2022-03", "Mar 2022", 'Cross teaching between CNN and Transformer was accepted to MIDL 2022.'),
    ("2021-05", "May 2021", 'MIDeepSeg was accepted to <i>Medical Image Analysis</i>.'),
    ("2020-12", "Dec 2020", 'Dual-task consistency (DTC) was accepted to AAAI 2021.'),
    ("2020-10", "Oct 2020", f'Released {_a("SSL4MIS", "https://github.com/HiLab-git/SSL4MIS")}, a codebase for semi-supervised medical image segmentation.'),
]
NEWS_RECENT = 5

THEMES = {
    "path": ("Computational pathology &amp; spatial omics", "2024–",
             "Building general frameworks that turn pathology foundation models into reliable clinical predictors, and "
             "linking tissue morphology with spatial gene expression at single-cell resolution."),
    "rt": ("Robust AI for radiotherapy", "2021–",
           "Making delineation models hold up across hospitals, scanners and annotators, and adapting them to new sites "
           "without access to source patient data."),
    "seg": ("Annotation-efficient learning", "2020–2024",
            "Learning accurate segmentation from few or weak labels, such as unlabeled scans and scribbles, where expert "
            "annotation is scarce."),
}


def P(key, title, authors, venue, year, links, theme, thumb=None, badge=None, badge_url=None, cites=None,
      venue_short=None):
    return dict(key=key, title=title, authors=authors, venue=venue, year=year, links=links, theme=theme,
                thumb=thumb, badge=badge, badge_url=badge_url, cites=cites, venue_short=venue_short or venue)


# Three per research line; Xiangde is first, co-first (*) or corresponding (✉) author on each.
PUBS = [
    P("elf", "Ensemble learning of pathology foundation models for precision oncology",
      ["Xiangde Luo*", "X. Wang*", "F. Eweje", "X. Zhang", "J. L. Gomez Marti", "S. Cascarino", "S. Yang", "Y. Li",
       "R. Quinton", "J. Xiang", "Y. Ji", "Z. Li", "Y. Chen", "C. Bergstrom", "T. Kim", "F. M. Olguin", "K. Yuan",
       "M. Abikenari", "A. Heider", "S. Willens", "S. Rajaram", "R. West", "J. Neal", "A. Schoenfeld", "M. Diehn",
       "C. Vanderbilt", "R. Li✉"],
      "Cancer Cell", 2026,
      [("paper", "https://www.sciencedirect.com/science/article/pii/S1535610826003855"),
       ("preview", "https://www.sciencedirect.com/science/article/pii/S1535610826003909"),
       ("news", "https://doi.org/10.1158/2159-8290.CD-NW2026-0093"),
       ("code", "https://github.com/lilab-stanford/ELF")],
      "path", thumb="elf", badge="Featured Article",
      badge_url="assets/evidence/elf-featured-article.png"),  # screenshot of the Cancer Cell issue page
    P("nnmil", "nnMIL: a generalizable multiple instance learning framework for computational pathology",
      ["Xiangde Luo", "J. Xiang", "Y. Ji", "R. Li✉"],
      "Nature Biomedical Engineering", 2026,
      [("paper", "https://www.nature.com/articles/s41551-026-01767-8"),
       ("briefing", "https://www.nature.com/articles/s41551-026-01766-9"),
       ("code", "https://github.com/Luoxd1996/nnMIL")],
      "path", thumb="nnmil", venue_short="Nat. Biomed. Eng."),
    P("cello", "Towards scalable context-aware single-cell spatial transcriptomics prediction from histology images",
      ["Z. Gao", "C. Gu", "J. Xiang", "Xiangde Luo✉", "P. A. Heng"],
      "NeurIPS", 2026,
      [("paper", "https://arxiv.org/abs/2609.36429"), ("code", "https://github.com/zjgao02/CELLO"),
       ("dataset", "https://huggingface.co/datasets/gaozijun/cello_data")],
      "path", thumb="cello"),

    P("al4gtv", "Generalizable MRI-based nasopharyngeal carcinoma delineation: bridging gaps across multiple centers and raters with active learning",
      ["Xiangde Luo*", "H. Wang*", "J. Xu", "L. Li", "Y. Zhao", "Y. He", "H. Huang", "J. Xiao", "T. Song", "S. Zhang",
       "S. Zhang", "G. Wang", "W. Liao✉"],
      "International Journal of Radiation Oncology, Biology, Physics", 2025,
      [("paper", "https://www.sciencedirect.com/science/article/pii/S0360301624036447"),
       ("code", "https://github.com/Luoxd1996/AL4GTVSeg"),
       ("multi-center data", "https://github.com/whq-xxh/SFADA-GTV-Seg")],
      "rt", thumb="al4gtv", venue_short="IJROBP"),
    P("sfada", "Dual-reference source-free active domain adaptation for nasopharyngeal carcinoma tumor segmentation across multiple hospitals",
      ["H. Wang", "J. Chen", "S. Zhang", "Y. He", "J. Xu", "M. Wu", "J. He", "W. Liao", "Xiangde Luo✉"],
      "IEEE Transactions on Medical Imaging", 2024,
      [("paper", "https://ieeexplore.ieee.org/document/10553522"), ("code", "https://github.com/whq-xxh/Active-GTV-Seg")],
      "rt", thumb="activegtv", venue_short="IEEE TMI"),
    P("robustnpc", "Deep learning-based accurate delineation of primary gross tumor volume of nasopharyngeal carcinoma on heterogeneous magnetic resonance imaging: a large-scale and multi-center study",
      ["Xiangde Luo", "W. Liao✉", "Y. He", "F. Tang", "M. Wu", "Y. Shen", "H. Huang", "T. Song", "K. Li", "S. Zhang",
       "S. Zhang", "G. Wang✉"],
      "Radiotherapy and Oncology", 2023,
      [("paper", "https://www.sciencedirect.com/science/article/pii/S016781402300018X"),
       ("code", "https://github.com/Luoxd1996/RobustNPC")],
      "rt", thumb="robustnpc", venue_short="Radiother. Oncol."),

    P("dtc", "Semi-supervised medical image segmentation through dual-task consistency",
      ["Xiangde Luo", "J. Chen", "T. Song", "G. Wang✉"],
      "AAAI", 2021,
      [("paper", "https://arxiv.org/abs/2009.04448"), ("code", "https://github.com/HiLab-git/DTC")],
      "seg", thumb="dtc", badge="Top 15 Influential AAAI 2021 Papers",
      badge_url="https://resources.paperdigest.org/2025/03/most-influential-aaai-papers-2025-03-version",
      cites="1,100+"),
    P("urpc", "Semi-supervised medical image segmentation via uncertainty rectified pyramid consistency",
      ["Xiangde Luo", "G. Wang✉", "W. Liao", "J. Chen", "T. Song", "Y. Chen", "S. Zhang", "D. N. Metaxas", "S. Zhang"],
      "Medical Image Analysis", 2022,
      [("paper", "https://www.sciencedirect.com/science/article/pii/S1361841522001645"),
       ("code", "https://github.com/HiLab-git/SSL4MIS")],
      "seg", thumb="urpc", badge="ESI Highly Cited",
      badge_url="https://webofscience.clarivate.cn/wos/woscc/full-record/WOS:000861615200007",
      cites="500+", venue_short="MedIA"),
    P("dmpls", "Scribble-supervised medical image segmentation via dual-branch network and dynamically mixed pseudo labels supervision",
      ["Xiangde Luo", "M. Hu", "W. Liao", "S. Zhai", "T. Song", "G. Wang✉", "S. Zhang"],
      "MICCAI", 2022,
      [("paper", "https://arxiv.org/abs/2203.02106"), ("code", "https://github.com/HiLab-git/WSL4MIS")],
      "seg", thumb="dmpls", badge="Student Travel Award",
      badge_url="https://conferences.miccai.org/2022/en/MICCAI-2022-STUDENT-TRAVEL-AWARDS.html",
      cites="200+"),
]

# Stars as listed in the CV (nnMIL from the GitHub API, 2026-11-29)
REPOS = [
    ("SSL4MIS", "https://github.com/HiLab-git/SSL4MIS", 2711, "Implementations and benchmarks for comparing semi-supervised medical image segmentation methods."),
    ("DTC", "https://github.com/HiLab-git/DTC", 338, "Dual-task consistency learning for semi-supervised segmentation (AAAI 2021)."),
    ("WORD", "https://github.com/HiLab-git/WORD", 187, "150 abdominal CT volumes, 30,495 slices and annotations for 16 organs, with a benchmark study."),
    ("MIDeepSeg", "https://github.com/HiLab-git/MIDeepSeg", 129, "Minimally interactive segmentation tool for medical image annotation."),
    ("nnMIL", "https://github.com/Luoxd1996/nnMIL", 77, "Multiple instance learning for slide-level prediction in computational pathology."),
    ("RAOS", "https://github.com/Luoxd1996/RAOS", 62, "Robustness benchmark for abdominal organ segmentation on challenging clinical cases."),
]

EXPERIENCE = [
    ("Nov 2024 – now", "Postdoctoral Scholar", "Stanford University School of Medicine", "Advisor: Prof. Ruijiang Li"),
    ("Jul – Oct 2024", "Research Assistant", "West China Hospital", "Mentor: Prof. Kang Li"),
    ("2021 – 2024", "Research Intern", "Shanghai Artificial Intelligence Laboratory", "Mentor: Prof. Xiaofan Zhang"),
    ("2019 – 2020", "Research Intern", "SenseTime Research", "Mentor: Dr. Tao Song"),
]
EDUCATION = [
    ("2018 – 2024", "Ph.D. in Mechanical Engineering", "University of Electronic Science and Technology of China",
     'Combined master’s–Ph.D. program. Advisor: Prof. Shaoting Zhang. Dissertation: '
     + _a("Medical Image Segmentation Using a Limited Amount of Labeled Data", "https://drive.google.com/file/d/1a_ZgTylohzLBQnGGPuqx5F8YT7lE_5zr/view?usp=drive_link")
     + ' (in Chinese)'),
    ("2014 – 2018", "B.Eng. in Mechanical Design, Manufacturing and Automation", "University of Electronic Science and Technology of China", ""),
]
HONORS = [
    ("2025, 2026", _a("World’s Top 2% Scientists", "https://topresearcherslist.com/Home/Profile/1186355") + ", Stanford/Elsevier"),
    ("2023", "IEEE Transactions on Medical Imaging Distinguished Reviewer (Bronze, 2022–2023)"),
    ("2022", _a("MICCAI Student Travel Award", "https://conferences.miccai.org/2022/en/MICCAI-2022-STUDENT-TRAVEL-AWARDS.html")),
]
SERVICE = [
    ("Area Chair", "MICCAI 2025 and 2026; AAAI 2027"),
    ("Challenge lead organizer",
     _a("SegRap2025", "https://hilab-git.github.io/SegRap2025_Challenge/") + " (MICCAI 2025); "
     + _a("MMIS 2024", "https://mmis2024.vercel.app/") + " (ACM Multimedia 2024); "
     + _a("SegRap2023", "https://segrap2023.grand-challenge.org/") + " (MICCAI 2023)"),
    ("Journal reviewer", "Science, Nature, The Lancet Digital Health, Nature Communications, eClinicalMedicine, IEEE TPAMI, "
                         "Medical Image Analysis, IEEE TMI, IEEE TNNLS, IEEE TGRS, Pattern Recognition, IEEE JBHI"),
    ("Conference reviewer", "MICCAI 2021–2026, AAAI 2022–2025, CVPR 2023–2025, ICCV 2023 and 2025"),
]
UPDATED = "November 2026"
