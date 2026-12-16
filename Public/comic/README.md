# Ongoing Animal-Family Comic

This folder holds the production workflow for the ongoing family-friendly animal-family comic.

## Chapter format
- Exactly 20 image files per chapter.
- Each image is a comic page with 4–8 panels.
- Image 01 is the front cover and includes the small credit "Generated with AI".
- Keep character designs, names, relationships, and story events consistent between chapters.
- Add a `chapter-notes.md` file to record the ending and the next chapter's starting point.

## Suggested layout

```
Public/comic/chapters/chapter-001/
  01-cover.png
  02.png
  ...
  20.png
  chapter-notes.md
```

## Package a chapter
Run from the repository root:

```bash
python Public/comic/package_chapter.py Public/comic/chapters/chapter-001
```

The script checks for exactly 20 numbered pages and creates a ZIP beside the chapter folder.

## Story tone
Focus on family life, friendship, humour, everyday mishaps, and gentle toilet humour. Keep scenes non-graphic and non-sexual. Preserve the user's established story choices and mark undecided details as undecided.
