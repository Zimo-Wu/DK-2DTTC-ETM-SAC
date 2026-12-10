"""Compute DK-2DTTC for a pair of states or for the three shared cases."""

import csv
import math
from dataclasses import dataclass
from pathlib import Path


COARSE_STEP = 0.1
FINE_STEP = 0.01
HORIZON = 10.0
HDV_SIZE = (4.0, 2.0)
CYCLIST_SIZE = (2.0, 0.7)
EPS = 1e-9


@dataclass(frozen=True)
class State:
    x: float
    y: float
    vx: float
    vy: float
    ax: float
    ay: float
    heading: float

    @property
    def speed(self):
        return math.hypot(self.vx, self.vy)

    @property
    def acceleration(self):
        return math.hypot(self.ax, self.ay)


def advance(state, dt, speed_limit):
    """Propagate in metres, seconds and radians, with the study's motion limits."""
    x, y = state.x, state.y
    vx, vy, ax, ay = state.vx, state.vy, state.ax, state.ay
    speed = state.speed
    if speed < 0.001 and state.acceleration < 0.01:
        return State(x, y, 0.0, 0.0, 0.0, 0.0, state.heading)
    if speed > speed_limit:
        vx, vy = vx * speed_limit / speed, vy * speed_limit / speed
        ax = ay = 0.0
        speed = speed_limit

    vel_dot_acc = vx * ax + vy * ay
    if speed > 0.001 and math.hypot(ax, ay) > 1e-5:
        along = vel_dot_acc / speed
        across = abs(vx * ay - vy * ax) / speed
        if along < -1e-5 and across <= 0.20:
            stop = -speed / along
            if stop <= dt:
                x += vx * stop + 0.5 * ax * stop**2
                y += vy * stop + 0.5 * ay * stop**2
                return State(x, y, 0.0, 0.0, 0.0, 0.0, state.heading)

    # Solve |v + a t| = speed_limit and coast after reaching the cap.
    a = ax**2 + ay**2
    b = 2 * vel_dot_acc
    c = vx**2 + vy**2 - speed_limit**2
    discriminant = b**2 - 4 * a * c
    if a > EPS and discriminant >= 0:
        root = math.sqrt(discriminant)
        for cap in ((-b - root) / (2 * a), (-b + root) / (2 * a)):
            if EPS < cap <= dt:
                x += vx * cap + 0.5 * ax * cap**2
                y += vy * cap + 0.5 * ay * cap**2
                dx, dy = vx + ax * cap, vy + ay * cap
                scale = speed_limit / math.hypot(dx, dy)
                vx, vy = dx * scale, dy * scale
                dt -= cap
                ax = ay = 0.0
                break

    x += vx * dt + 0.5 * ax * dt**2
    y += vy * dt + 0.5 * ay * dt**2
    vx, vy = vx + ax * dt, vy + ay * dt
    heading = math.atan2(vy, vx) if math.hypot(vx, vy) > 0.5 else state.heading
    return State(x, y, vx, vy, ax, ay, heading)


def box_axes(heading):
    c, s = math.cos(heading), math.sin(heading)
    return (c, s), (-s, c)


def contact(hdv, cyclist):
    """Check for contact on the four candidate axes of the two boxes."""
    hdv_axes, cyclist_axes = box_axes(hdv.heading), box_axes(cyclist.heading)
    dx, dy = cyclist.x - hdv.x, cyclist.y - hdv.y
    for nx, ny in hdv_axes + cyclist_axes:
        center_gap = abs(dx * nx + dy * ny)
        radius_sum = sum(
            0.5 * size * abs(nx * ux + ny * uy)
            for size, (ux, uy) in zip(HDV_SIZE + CYCLIST_SIZE, hdv_axes + cyclist_axes)
        )
        if center_gap > radius_sum + EPS:
            return False
    return True


def dk2dttc(hdv, cyclist):
    """Return time to first sampled contact, or infinity if none occurs within 10 s."""
    if contact(hdv, cyclist):
        return 0.0
    circle_radii = (math.hypot(*HDV_SIZE) + math.hypot(*CYCLIST_SIZE)) / 2
    for interval in range(round(HORIZON / COARSE_STEP)):
        time = interval * COARSE_STEP
        circle_gap = math.hypot(hdv.x - cyclist.x, hdv.y - cyclist.y) - circle_radii
        travel_bound = (
            (hdv.speed + cyclist.speed) * COARSE_STEP
            + 0.5 * (hdv.acceleration + cyclist.acceleration) * COARSE_STEP**2
        )
        if circle_gap > travel_bound + EPS:
            hdv = advance(hdv, COARSE_STEP, 20.0)
            cyclist = advance(cyclist, COARSE_STEP, 8.0)
            continue
        if contact(hdv, cyclist):
            return round(time, 2)
        for tick in range(1, round(COARSE_STEP / FINE_STEP) + 1):
            hdv = advance(hdv, FINE_STEP, 20.0)
            cyclist = advance(cyclist, FINE_STEP, 8.0)
            if contact(hdv, cyclist):
                return round(time + tick * FINE_STEP, 2)
    return math.inf


def read_state(row, suffix):
    columns = ("position_x", "position_y", "velocity_x", "velocity_y", "ax", "ay", "heading")
    values = [float(row[f"{column}_{suffix}"]) for column in columns]
    if not all(map(math.isfinite, values)):
        raise ValueError(f"Non-finite {suffix} state at frame {row['Time']}")
    return State(*values)


def main():
    source = Path(__file__).resolve().parents[1] / "data" / "observed"
    for path in sorted(source.glob("*.csv")):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            times = [
                dk2dttc(read_state(row, "HDV"), read_state(row, "cy"))
                for row in csv.DictReader(stream)
            ]
        finite = [time for time in times if math.isfinite(time)]
        minimum = min(finite, default=math.inf)
        print(f"{path.stem}: {len(finite)}/{len(times)} finite, min={minimum:.2f} s")


if __name__ == "__main__":
    main()
