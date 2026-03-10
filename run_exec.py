from extra_drawing import *
from mountain_drawing import *
from tree_drawing import *
from utils import *
from typing import Literal
from PIL import Image


def create_tree_artwork(
        image_width_pixels: int,
        image_height_pixels: int,
        trunk_starting_coordinate_x: float,
        trunk_starting_coordinate_y: float,
        initial_branch_length: float,
        initial_branch_thickness: float,
        maximum_recursion_depth: int,
        tree_style_configuration: Dict[str, float],
        mountain_generation_parameters_list: List[Dict[str, Any]],
        draw_background_trees: bool = True
) -> Image.Image:
    canvas_image_object = Image.new(
        mode="RGB",
        size=(image_width_pixels, image_height_pixels),
        color=(235, 228, 215)
    )
    image_draw_context_object = ImageDraw.Draw(
        im=canvas_image_object,
        mode="RGBA"
    )

    draw_distant_mountain_ranges(
        image_draw_context=image_draw_context_object,
        image_width_pixels=image_width_pixels,
        image_height_pixels=image_height_pixels,
        mountain_generation_parameters_list=mountain_generation_parameters_list
    )

    nr_trees = 24
    if draw_background_trees:
        [
            (
                draw_stylized_recursive_tree(
                    image_draw_context=image_draw_context_object,
                    start_coordinate_x=background_tree_coordinate_x,
                    start_coordinate_y=image_height_pixels,
                    angle_in_radians=-math.pi / 2.0,
                    branch_length=initial_branch_length * scale_factor,
                    branch_thickness=initial_branch_thickness * scale_factor,
                    recursion_depth=maximum_recursion_depth - 4,
                    maximum_recursion_depth=maximum_recursion_depth - 4,
                    tree_style_configuration=tree_style_configuration,
                    split_alternator=random.choice([-1, 1])
                ),
                [
                    draw_painted_root_system(
                        image_draw_context=image_draw_context_object,
                        start_coordinate_x=background_tree_coordinate_x,
                        start_coordinate_y=image_height_pixels,
                        angle_in_radians=math.pi / 2.0 + root_angle_offset,
                        root_length=(initial_branch_length * scale_factor) * root_length_multiplier,
                        root_thickness=(initial_branch_thickness * scale_factor) * 0.9,
                        recursion_depth=1,
                        tree_style_configuration=tree_style_configuration
                    )
                    for root_angle_offset, root_length_multiplier in [(-0.55, 0.6), (0.0, 0.5), (0.55, 0.6)]
                ]
            )
            for i in range(nr_trees)
            for scale_factor in [random.uniform(0.3*i/nr_trees, 0.8*i/nr_trees)]
            for background_tree_coordinate_x in [random.uniform(50.0, image_width_pixels - 60.0)]
        ]

    draw_stylized_recursive_tree(
        image_draw_context=image_draw_context_object,
        start_coordinate_x=trunk_starting_coordinate_x,
        start_coordinate_y=trunk_starting_coordinate_y,
        angle_in_radians=-math.pi / 2.0,
        branch_length=initial_branch_length,
        branch_thickness=initial_branch_thickness,
        recursion_depth=maximum_recursion_depth,
        maximum_recursion_depth=maximum_recursion_depth,
        tree_style_configuration=tree_style_configuration,
        split_alternator=1
    )

    root_start_thickness = initial_branch_thickness * 0.9

    draw_painted_root_system(
        image_draw_context=image_draw_context_object,
        start_coordinate_x=trunk_starting_coordinate_x,
        start_coordinate_y=trunk_starting_coordinate_y,
        angle_in_radians=math.pi / 2.0 - 0.35,
        root_length=initial_branch_length * 0.6,
        root_thickness=root_start_thickness,
        recursion_depth=2,
        tree_style_configuration=tree_style_configuration
    )

    draw_painted_root_system(
        image_draw_context=image_draw_context_object,
        start_coordinate_x=trunk_starting_coordinate_x,
        start_coordinate_y=trunk_starting_coordinate_y,
        angle_in_radians=math.pi / 2.0,
        root_length=initial_branch_length * 0.5,
        root_thickness=root_start_thickness,
        recursion_depth=2,
        tree_style_configuration=tree_style_configuration
    )

    draw_painted_root_system(
        image_draw_context=image_draw_context_object,
        start_coordinate_x=trunk_starting_coordinate_x,
        start_coordinate_y=trunk_starting_coordinate_y,
        angle_in_radians=math.pi / 2.0 + 0.35,
        root_length=initial_branch_length * 0.6,
        root_thickness=root_start_thickness,
        recursion_depth=2,
        tree_style_configuration=tree_style_configuration
    )

    draw_artist_seal_stamp(
        image_draw_context=image_draw_context_object,
        image_width_pixels=image_width_pixels,
        image_height_pixels=image_height_pixels
    )

    apply_aged_paper_texture(
        image_draw_context=image_draw_context_object,
        image_width_pixels=image_width_pixels,
        image_height_pixels=image_height_pixels
    )

    return canvas_image_object


def save_generated_tree_artwork(
    output_file_path: str,
    image_width_pixels: int,
    image_height_pixels: int,
    trunk_starting_coordinate_x: float,
    trunk_starting_coordinate_y: float,
    initial_branch_length: float,
    initial_branch_thickness: float,
    maximum_recursion_depth: int,
    tree_style_configuration: Dict[str, float],
    mountain_generation_parameters_list: List[Dict[str, Any]]
) -> None:
    generated_artwork_image_object = create_tree_artwork(
        image_width_pixels=image_width_pixels,
        image_height_pixels=image_height_pixels,
        trunk_starting_coordinate_x=trunk_starting_coordinate_x,
        trunk_starting_coordinate_y=trunk_starting_coordinate_y,
        initial_branch_length=initial_branch_length,
        initial_branch_thickness=initial_branch_thickness,
        maximum_recursion_depth=maximum_recursion_depth,
        tree_style_configuration=tree_style_configuration,
        mountain_generation_parameters_list=mountain_generation_parameters_list
    )

    generated_artwork_image_object.save(fp=output_file_path)


def execute_main_runner(savemode: Literal["replace", "timestamp"] = "replace") -> None:
    gnarled_angular_pine_configuration = {
        "dominant_split_angle": 0.4,
        "submissive_split_angle": 0.5,
        "continuous_wander_angle": 0.4,
        "length_decay_dominant": 0.85,
        "length_decay_submissive": 0.60,
        "thickness_decay_dominant": 0.80,
        "thickness_decay_submissive": 0.55,
        "length_decay_continuous": 0.95,
        "thickness_decay_continuous": 0.9,
        "random_variance_limit": 0.25,
        "split_probability_threshold": 0.3,
        "gravity_sag_effect": 0.1,
        "pad_flattening_force": 0.40
    }
    """
    artwork_configuration = {
        "output_file_path": "gnarled_angular_pine_v6.png",
        "image_width_pixels": 1024,
        "image_height_pixels": 1024,
        "trunk_starting_coordinate_x": 512.0,
        "trunk_starting_coordinate_y": 980.0,
        "initial_branch_length": 100.0,
        "initial_branch_thickness": 40.0,
        "maximum_recursion_depth": 18,
        "tree_style_configuration": gnarled_angular_pine_configuration
    }
    """

    postfix = "main" if savemode == "replace" else get_current_timestamp_string()
    prefix = "outputs/" if savemode != "replace" else ""
    artwork_configuration = {
        "output_file_path": f"{prefix}tree_painting_{postfix}.png",
        "image_width_pixels": 1024,
        "image_height_pixels": 1024,
        "trunk_starting_coordinate_x": 512.0,
        "trunk_starting_coordinate_y": 950.0,
        "initial_branch_length": 100.0,
        "initial_branch_thickness": 45.0,
        "maximum_recursion_depth": 19,
        "tree_style_configuration": gnarled_angular_pine_configuration,
        "mountain_generation_parameters_list": generate_randomized_mountain_parameters()
    }
    save_generated_tree_artwork(**artwork_configuration)


MULTI_GENERATION = False
MULTI_COUNT = 10


if __name__ == "__main__":
    if MULTI_GENERATION:
        for n in range(MULTI_COUNT):
            print("currently at #"+str(n))
            execute_main_runner("timestamp")
    else:
        execute_main_runner()