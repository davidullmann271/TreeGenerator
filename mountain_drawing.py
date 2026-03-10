import math
import random
from typing import List, Tuple, Dict, Any
from PIL import ImageDraw


def generate_fractal_mountain_contour(
        image_width_pixels: int,
        image_height_pixels: int,
        base_height_offset: float,
        amplitude_multiplier: float,
        frequency_multiplier: float,
        octaves_count: int,
        roughness_factor: float,
        phase_shifts_list: List[float]
) -> List[Tuple[float, float]]:
    return [
        (
            float(coordinate_x),
            base_height_offset - sum(
                [
                    (1.0 - abs(math.sin(coordinate_x * frequency_multiplier * (2.0 ** octave_index) + phase_shifts_list[octave_index]))) * (amplitude_multiplier * (roughness_factor ** octave_index))
                    for octave_index in range(octaves_count)
                ]
            )
        )
        for coordinate_x in range(0, image_width_pixels + 10, 10)
    ] + [(float(image_width_pixels), float(image_height_pixels)), (0.0, float(image_height_pixels))]


def draw_distant_mountain_ranges(
        image_draw_context: ImageDraw.ImageDraw,
        image_width_pixels: int,
        image_height_pixels: int,
        mountain_generation_parameters_list: List[Dict[str, Any]]
) -> None:
    [
        image_draw_context.polygon(
            xy=generate_fractal_mountain_contour(
                image_width_pixels=image_width_pixels,
                image_height_pixels=image_height_pixels,
                base_height_offset=parameters_dictionary["base_height_offset"],
                amplitude_multiplier=parameters_dictionary["amplitude_multiplier"],
                frequency_multiplier=parameters_dictionary["frequency_multiplier"],
                octaves_count=parameters_dictionary["octaves_count"],
                roughness_factor=parameters_dictionary["roughness_factor"],
                phase_shifts_list=parameters_dictionary["phase_shifts_list"]
            ),
            fill=parameters_dictionary["mountain_fill_color"]
        )
        for parameters_dictionary in mountain_generation_parameters_list
    ]


def generate_randomized_mountain_parameters() -> List[Dict[str, Any]]:
    base_height_fix = 800
    base_height_fix_delta1 = 70
    base_height_fix_delta2 = 130
    base_height_fix_delta3 = 160

    base_height_rand_range = 10

    phase_shift_max_mult = 0.2

    octaves1 = 8
    octaves2 = 7
    octaves3 = 6
    octaves4 = 5

    color_mult = 0.7

    def get_color(color_tuple):
        return (round(color_tuple[0]*color_mult),
                round(color_tuple[1]*color_mult),
                round(color_tuple[2]*color_mult),
                color_tuple[3])

    return [
        {
            "base_height_offset": base_height_fix + random.uniform(0.0, base_height_rand_range),
            "amplitude_multiplier": random.uniform(100.0, 160.0),
            "frequency_multiplier": random.uniform(0.001, 0.003),
            "octaves_count": octaves1,
            "roughness_factor": random.uniform(0.4, 0.55),
            "phase_shifts_list": [random.uniform(0.0, phase_shift_max_mult * math.pi * 2.0) for _ in range(octaves1)],
            "mountain_fill_color": get_color((215, 210, 200, 100))
        },
        {
            "base_height_offset": base_height_fix + base_height_fix_delta1 + random.uniform(0.0, base_height_rand_range),
            "amplitude_multiplier": random.uniform(80.0, 120.0),
            "frequency_multiplier": random.uniform(0.002, 0.005),
            "octaves_count": octaves2,
            "roughness_factor": random.uniform(0.45, 0.6),
            "phase_shifts_list": [random.uniform(0.0, phase_shift_max_mult * math.pi * 2.0) for _ in range(octaves2)],
            "mountain_fill_color": get_color((205, 200, 190, 120))
        },
        {
            "base_height_offset": base_height_fix + base_height_fix_delta2 + random.uniform(0.0, base_height_rand_range),
            "amplitude_multiplier": random.uniform(50.0, 90.0),
            "frequency_multiplier": random.uniform(0.004, 0.008),
            "octaves_count": octaves3,
            "roughness_factor": random.uniform(0.5, 0.65),
            "phase_shifts_list": [random.uniform(0.0, phase_shift_max_mult * math.pi * 2.0) for _ in range(octaves3)],
            "mountain_fill_color": get_color((195, 190, 180, 150))
        },
        {
            "base_height_offset": base_height_fix + base_height_fix_delta3 + random.uniform(0.0, base_height_rand_range),
            "amplitude_multiplier": random.uniform(50.0, 90.0),
            "frequency_multiplier": random.uniform(0.004, 0.008),
            "octaves_count": octaves4,
            "roughness_factor": random.uniform(0.5, 0.65),
            "phase_shifts_list": [random.uniform(0.0, phase_shift_max_mult * math.pi * 2.0) for _ in range(octaves3)],
            "mountain_fill_color": get_color((185, 180, 170, 150))
        }

    ]