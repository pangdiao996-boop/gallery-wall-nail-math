# gallery-wall-nail-math

Lightweight, MIT-licensed reference math for calculating outer frame dimensions (print + mat + moulding), equal-gap spacing, and exact single-hook / dual D-ring nail coordinates.

- Interactive visual planner & PDF Nail Guide exporter (free, no sign-up, browser-local photos): [Gallery Wall Layout Generator](https://gallerywalllayoutgenerator.com/)
- Detailed accuracy & hanger-drop guide: [How Accurate Are AI Gallery Wall Layouts?](https://gallerywalllayoutgenerator.com/how-ai-gallery-wall-accuracy-works)
- Interactive spacing calculator: [Gallery Wall Spacing Calculator](https://gallerywalllayoutgenerator.com/gallery-wall-spacing-calculator)

## Quick Formula Reference

- **Outer Width:** `print_width + (2 * mat_width) + (2 * moulding_width)`
- **Single Center Hook:** `nail_x = frame_x + frame_w / 2`, `nail_y = frame_y + hanger_drop`
- **Dual D-Ring:** `left_nail_x = frame_x + inset`, `right_nail_x = frame_x + frame_w - inset`, `nail_y = frame_y + hanger_drop`
- **From Floor:** `floor_y = base_height_from_floor + (wall_height - nail_y)`
