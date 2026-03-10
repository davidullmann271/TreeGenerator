import math
import random
from PIL import ImageDraw



def draw_artist_seal_stamp(
        image_draw_context: ImageDraw.ImageDraw,
        image_width_pixels: int,
        image_height_pixels: int
) -> None:
    seal_margin_offset = 80.0
    seal_size_pixels = 45.0
    seal_top_left_coordinate_x = image_width_pixels - seal_margin_offset - seal_size_pixels
    seal_top_left_coordinate_y = seal_margin_offset
    seal_bottom_right_coordinate_x = image_width_pixels - seal_margin_offset
    seal_bottom_right_coordinate_y = seal_margin_offset + seal_size_pixels

    image_draw_context.rectangle(
        xy=[
            (seal_top_left_coordinate_x, seal_top_left_coordinate_y),
            (seal_bottom_right_coordinate_x, seal_bottom_right_coordinate_y)
        ],
        fill=(160, 40, 40, 230)
    )

    [
        image_draw_context.line(
            xy=[
                (seal_top_left_coordinate_x + line_start_offset_x, seal_top_left_coordinate_y + line_start_offset_y),
                (seal_top_left_coordinate_x + line_end_offset_x, seal_top_left_coordinate_y + line_end_offset_y)
            ],
            fill=(235, 228, 215, 230),
            width=2
        )
        for line_start_offset_x, line_start_offset_y, line_end_offset_x, line_end_offset_y in [
            (12.0, 12.0, 33.0, 12.0),
            (22.0, 12.0, 22.0, 33.0),
            (12.0, 22.0, 33.0, 22.0),
            (12.0, 33.0, 33.0, 33.0)
        ]
    ]


def apply_aged_paper_texture(
        image_draw_context: ImageDraw.ImageDraw,
        image_width_pixels: int,
        image_height_pixels: int
) -> None:
    center_coordinate_x = image_width_pixels / 2.0
    center_coordinate_y = image_height_pixels / 2.0
    maximum_distance_to_corner = math.hypot(center_coordinate_x, center_coordinate_y)

    [
        image_draw_context.point(
            xy=(point_coordinate_x, point_coordinate_y),
            fill=(
                200 - int(distance_from_center / maximum_distance_to_corner * 30),
                190 - int(distance_from_center / maximum_distance_to_corner * 30),
                175 - int(distance_from_center / maximum_distance_to_corner * 30),
                random.randint(30, 80)
            )
        )
        for point_coordinate_x in range(0, image_width_pixels, 3)
        for point_coordinate_y in range(0, image_height_pixels, 3)
        for distance_from_center in [math.hypot(point_coordinate_x - center_coordinate_x, point_coordinate_y - center_coordinate_y)]
        if random.random() > 0.35
    ]