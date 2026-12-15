# Maintaining the kernel landscape

The overview is an original redraw of the four-track taxonomy in
[Yu et al., Towards Automated Kernel Generation in the Era of LLMs](https://arxiv.org/abs/2601.15727).
The scaffold, citations, and original illustration from the upstream project
remain in the fork. The new SVG does not reuse the original artwork or logos.

## Edit and regenerate

1. Add a row in [data/kernel-landscape.tsv](data/kernel-landscape.tsv). Use the
   primary paper or project URL, a short chart label, and a one-sentence
   evidence note. Record the first public month according to that source,
   unless the label and note explicitly identify a later revision.
2. Use a track from the original survey and a matching README section.
   'historical' rows only appear in the figure; 'added' rows populate the
   chart and the generated block at the start of the matching README
   section. A 'revision' is an update to an existing entry: edit that
   original README entry rather than listing the paper twice.
3. Advance AS_OF in the generator when applying a new literature cutoff.
   Extend the band predicates when adding dates beyond the current chart.
4. Run from the repository root (Python 3.9+, standard library only):

   ~~~sh
   python3 scripts/render_landscape.py
   python3 scripts/render_landscape.py --check
   ~~~

Commit the TSV, README and generated SVG together. The chart uses
four aligned swimlanes and categorical time bands. This keeps crowded
months legible without implying that placement within a band conveys
an exact interval. SVG is versionable and scales in the GitHub README.
Open it as a standalone SVG for source links, or use the README and TSV
links when GitHub displays it as an image.
