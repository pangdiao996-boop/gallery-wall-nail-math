"""MIT-licensed reference math for gallery wall outer frame sizes and nail coordinates."""
def outer_width(print_width, mat_width, moulding_width):
    return print_width + 2 * mat_width + 2 * moulding_width

def single_hook(frame_x, frame_w, frame_y, hanger_drop):
    return {"nail_x": frame_x + frame_w / 2, "nail_y": frame_y + hanger_drop}

def dual_dring(frame_x, frame_w, frame_y, hanger_drop, inset):
    return {
        "left_nail_x": frame_x + inset,
        "right_nail_x": frame_x + frame_w - inset,
        "nail_y": frame_y + hanger_drop,
    }

def from_floor(base_height_from_floor, wall_height, nail_y):
    return base_height_from_floor + (wall_height - nail_y)
