from datetime import datetime
import math
from typing import Tuple

def get_current_timestamp_string() -> str:
    return datetime.now().strftime("%Y%m%d%H%M%S")


def calculate_destination_coordinates(
        start_coordinate_x: float,
        start_coordinate_y: float,
        branch_length: float,
        angle_in_radians: float
) -> Tuple[float, float]:
    return (
        start_coordinate_x + branch_length * math.cos(angle_in_radians),
        start_coordinate_y + branch_length * math.sin(angle_in_radians)
    )
