import math
import random
from typing import Dict
from PIL import ImageDraw
from utils import calculate_destination_coordinates


def draw_leaf_pad(
        image_draw_context: ImageDraw.ImageDraw,
        center_coordinate_x: float,
        center_coordinate_y: float,
        cluster_radius: float
) -> None:
    """
    leaf_shadow_palette = (35, 45, 30, 240)
    leaf_base_palette = (55, 75, 55, 220)
    leaf_highlight_palette = (85, 105, 80, 190)
    """
    leaf_shadow_palette = (25, 35, 25, 230)
    leaf_base_palette = (45, 60, 45, 240)
    leaf_highlight_palette = (65, 85, 65, 210)

    [
        image_draw_context.ellipse(
            xy=[
                (center_coordinate_x + offset_coordinate_x - cluster_radius * 0.15,
                 center_coordinate_y + offset_coordinate_y - cluster_radius * 0.15),
                (center_coordinate_x + offset_coordinate_x + cluster_radius * 0.15,
                 center_coordinate_y + offset_coordinate_y + cluster_radius * 0.15)
            ],
            fill=leaf_shadow_palette
        )
        for offset_coordinate_x, offset_coordinate_y in [
        (random.uniform(-cluster_radius * 0.8, cluster_radius * 0.8), random.uniform(0.0, cluster_radius * 0.3))
        for _ in range(15)
    ]
    ]

    [
        image_draw_context.ellipse(
            xy=[
                (center_coordinate_x + offset_coordinate_x - cluster_radius * 0.15,
                 center_coordinate_y + offset_coordinate_y - cluster_radius * 0.15),
                (center_coordinate_x + offset_coordinate_x + cluster_radius * 0.15,
                 center_coordinate_y + offset_coordinate_y + cluster_radius * 0.15)
            ],
            fill=leaf_base_palette
        )
        for offset_coordinate_x, offset_coordinate_y in [
        (random.uniform(-cluster_radius, cluster_radius), random.uniform(-cluster_radius * 0.2, cluster_radius * 0.2))
        for _ in range(20)
    ]
    ]

    [
        image_draw_context.ellipse(
            xy=[
                (center_coordinate_x + offset_coordinate_x - cluster_radius * 0.12,
                 center_coordinate_y + offset_coordinate_y - cluster_radius * 0.12),
                (center_coordinate_x + offset_coordinate_x + cluster_radius * 0.12,
                 center_coordinate_y + offset_coordinate_y + cluster_radius * 0.12)
            ],
            fill=leaf_highlight_palette
        )
        for offset_coordinate_x, offset_coordinate_y in [
        (random.uniform(-cluster_radius * 0.7, cluster_radius * 0.7),
         random.uniform(-cluster_radius * 0.35, -cluster_radius * 0.1))
        for _ in range(12)
    ]
    ]


def draw_stylized_recursive_tree(
        image_draw_context: ImageDraw.ImageDraw,
        start_coordinate_x: float,
        start_coordinate_y: float,
        angle_in_radians: float,
        branch_length: float,
        branch_thickness: float,
        recursion_depth: int,
        maximum_recursion_depth: int,
        tree_style_configuration: Dict[str, float],
        split_alternator: int
) -> None:
    dynamic_gravity_sag = tree_style_configuration["gravity_sag_effect"] / max(1.0, branch_thickness)
    base_adjusted_angle = angle_in_radians + dynamic_gravity_sag

    flattening_intensity = max(0.0, (4.0 - recursion_depth) / 4.0) * tree_style_configuration.get(
        "pad_flattening_force", 0.0)

    target_horizontal_angle = {
        True: 0.0,
        False: -math.pi
    }[math.cos(base_adjusted_angle) > 0]

    current_adjusted_angle = base_adjusted_angle * (
                1.0 - flattening_intensity) + target_horizontal_angle * flattening_intensity

    angle_floor_limit = -math.pi * 1.05
    angle_ceiling_limit = math.pi * 0.05
    clamped_angle_in_radians = max(angle_floor_limit, min(angle_ceiling_limit, current_adjusted_angle))

    end_coordinate_x, end_coordinate_y = calculate_destination_coordinates(
        start_coordinate_x=start_coordinate_x,
        start_coordinate_y=start_coordinate_y,
        branch_length=branch_length,
        angle_in_radians=clamped_angle_in_radians
    )

    end_branch_thickness = branch_thickness * tree_style_configuration["thickness_decay_continuous"]

    draw_painted_branch_segment(
        image_draw_context=image_draw_context,
        start_coordinate_x=start_coordinate_x,
        start_coordinate_y=start_coordinate_y,
        end_coordinate_x=end_coordinate_x,
        end_coordinate_y=end_coordinate_y,
        branch_thickness=branch_thickness,
        end_branch_thickness=end_branch_thickness,
        angle_in_radians=clamped_angle_in_radians
    )

    leaf_drawing_map_execution = {
        True: lambda: draw_leaf_pad(
            image_draw_context=image_draw_context,
            center_coordinate_x=end_coordinate_x,
            center_coordinate_y=end_coordinate_y,
            cluster_radius=max(8.0, min(branch_thickness * 10.0, 24.0))
        ),
        False: lambda: None
    }
    leaf_drawing_map_execution[recursion_depth <= 2]()

    growth_probability_value = random.random()
    execution_state_tuple = (
        recursion_depth <= 0,
        recursion_depth > 0 and growth_probability_value > tree_style_configuration["split_probability_threshold"]
    )

    variance_limit = tree_style_configuration["random_variance_limit"]

    branching_logic_map = {
        (True, False): lambda: [],
        (False, True): lambda: [
            draw_stylized_recursive_tree(
                image_draw_context=image_draw_context,
                start_coordinate_x=end_coordinate_x,
                start_coordinate_y=end_coordinate_y,
                angle_in_radians=target_angle,
                branch_length=branch_length * length_multiplier,
                branch_thickness=branch_thickness * thickness_multiplier,
                recursion_depth=recursion_depth - 1,
                maximum_recursion_depth=maximum_recursion_depth,
                tree_style_configuration=tree_style_configuration,
                split_alternator=next_alternator_state
            )
            for target_angle, length_multiplier, thickness_multiplier, next_alternator_state in [
                (
                    clamped_angle_in_radians + (
                                tree_style_configuration["dominant_split_angle"] * split_alternator) + random.uniform(
                        -variance_limit, variance_limit),
                    tree_style_configuration["length_decay_dominant"] + random.uniform(-0.03, 0.03),
                    tree_style_configuration["thickness_decay_dominant"],
                    split_alternator
                ),
                (
                    clamped_angle_in_radians - (
                                tree_style_configuration["submissive_split_angle"] * split_alternator) + random.uniform(
                        -variance_limit, variance_limit),
                    tree_style_configuration["length_decay_submissive"] + random.uniform(-0.03, 0.03),
                    tree_style_configuration["thickness_decay_submissive"],
                    -split_alternator
                )
            ]
        ],
        (False, False): lambda: [
            draw_stylized_recursive_tree(
                image_draw_context=image_draw_context,
                start_coordinate_x=end_coordinate_x,
                start_coordinate_y=end_coordinate_y,
                angle_in_radians=clamped_angle_in_radians + random.uniform(
                    -tree_style_configuration["continuous_wander_angle"],
                    tree_style_configuration["continuous_wander_angle"]),
                branch_length=branch_length * tree_style_configuration["length_decay_continuous"],
                branch_thickness=branch_thickness * tree_style_configuration["thickness_decay_continuous"],
                recursion_depth=recursion_depth - 1,
                maximum_recursion_depth=maximum_recursion_depth,
                tree_style_configuration=tree_style_configuration,
                split_alternator=split_alternator
            )
        ]
    }

    branching_logic_map.get(execution_state_tuple, lambda: [])()


def draw_painted_branch_segment(
        image_draw_context: ImageDraw.ImageDraw,
        start_coordinate_x: float,
        start_coordinate_y: float,
        end_coordinate_x: float,
        end_coordinate_y: float,
        branch_thickness: float,
        end_branch_thickness: float,
        angle_in_radians: float
) -> None:
    segment_length = math.hypot(end_coordinate_x - start_coordinate_x, end_coordinate_y - start_coordinate_y)
    interpolation_steps = int(segment_length * 2.0)
    step_multiplier = 1.0 / max(1.0, float(interpolation_steps))

    base_brown_palette = (60, 42, 24, 255)
    shadow_brown_palette = (35, 22, 12, 255)
    highlight_brown_palette = (85, 62, 38, 220)

    [
        image_draw_context.ellipse(
            xy=[
                (
                    start_coordinate_x * (1.0 - step * step_multiplier) + end_coordinate_x * (
                                step * step_multiplier) - (
                                branch_thickness * (1.0 - step * step_multiplier) + end_branch_thickness * (
                                    step * step_multiplier)) * 0.5,
                    start_coordinate_y * (1.0 - step * step_multiplier) + end_coordinate_y * (
                                step * step_multiplier) - (
                                branch_thickness * (1.0 - step * step_multiplier) + end_branch_thickness * (
                                    step * step_multiplier)) * 0.5
                ),
                (
                    start_coordinate_x * (1.0 - step * step_multiplier) + end_coordinate_x * (
                                step * step_multiplier) + (
                                branch_thickness * (1.0 - step * step_multiplier) + end_branch_thickness * (
                                    step * step_multiplier)) * 0.5,
                    start_coordinate_y * (1.0 - step * step_multiplier) + end_coordinate_y * (
                                step * step_multiplier) + (
                                branch_thickness * (1.0 - step * step_multiplier) + end_branch_thickness * (
                                    step * step_multiplier)) * 0.5
                )
            ],
            fill=base_brown_palette
        )
        for step in range(interpolation_steps + 1)
    ]

    number_of_noise_dots = int(segment_length * branch_thickness * 0.35)

    [
        image_draw_context.ellipse(
            xy=[
                (dot_coordinate_x - dot_radius, dot_coordinate_y - dot_radius),
                (dot_coordinate_x + dot_radius, dot_coordinate_y + dot_radius)
            ],
            fill=random.choice([shadow_brown_palette, highlight_brown_palette])
        )
        for interpolation_factor in [random.random() for _ in range(number_of_noise_dots)]
        for dot_radial_offset in [random.uniform(-0.45, 0.45)]
        for dot_coordinate_x in [
        start_coordinate_x * (1.0 - interpolation_factor) + end_coordinate_x * interpolation_factor + math.cos(
            angle_in_radians + math.pi / 2.0) * dot_radial_offset * (
                    branch_thickness * (1.0 - interpolation_factor) + end_branch_thickness * interpolation_factor)]
        for dot_coordinate_y in [
        start_coordinate_y * (1.0 - interpolation_factor) + end_coordinate_y * interpolation_factor + math.sin(
            angle_in_radians + math.pi / 2.0) * dot_radial_offset * (
                    branch_thickness * (1.0 - interpolation_factor) + end_branch_thickness * interpolation_factor)]
        for dot_radius in [random.uniform(0.5, 1.5)]
    ]


def draw_painted_root_system(
        image_draw_context: ImageDraw.ImageDraw,
        start_coordinate_x: float,
        start_coordinate_y: float,
        angle_in_radians: float,
        root_length: float,
        root_thickness: float,
        recursion_depth: int,
        tree_style_configuration: Dict[str, float]
) -> None:
    clamped_angle_in_radians = max(0.0, min(math.pi, angle_in_radians + random.uniform(-0.1, 0.1)))

    end_coordinate_x, end_coordinate_y = calculate_destination_coordinates(
        start_coordinate_x=start_coordinate_x,
        start_coordinate_y=start_coordinate_y,
        branch_length=root_length,
        angle_in_radians=clamped_angle_in_radians
    )



    execution_logic_map = {
        True: lambda: None,
        False: lambda: [
            draw_painted_branch_segment(
                image_draw_context=image_draw_context,
                start_coordinate_x=start_coordinate_x,
                start_coordinate_y=start_coordinate_y,
                end_coordinate_x=end_coordinate_x,
                end_coordinate_y=end_coordinate_y,
                branch_thickness=root_thickness,
                end_branch_thickness=root_thickness * 0.7,
                angle_in_radians=clamped_angle_in_radians
            ),
            [
                draw_painted_root_system(
                    image_draw_context=image_draw_context,
                    start_coordinate_x=end_coordinate_x,
                    start_coordinate_y=end_coordinate_y,
                    angle_in_radians=clamped_angle_in_radians + random.choice([-1.0, 1.0]) * random.uniform(0.2, 0.6),
                    root_length=root_length * random.uniform(0.7, 0.9),
                    root_thickness=root_thickness * random.uniform(0.6, 0.8),
                    recursion_depth=recursion_depth - 1,
                    tree_style_configuration=tree_style_configuration
                )
                for _ in range(random.choices(population=[1, 2], weights=[0.7, 0.3], k=1)[0])
            ]
        ]
    }

    execution_logic_map[recursion_depth <= 0 or root_thickness <= 1.5]()
