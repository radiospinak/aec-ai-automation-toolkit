"""
Parametric SVG Generator: Kinetic Architectural Facade Louvers
Description: Generates a scalable vector graphic (SVG) simulating solar-responsive
facade louvers with graduated aperture angles.
"""

import math


def generate_facade_svg(filename="parametric_facade.svg", width=800, height=500, cols=16, rows=10):
    cell_w = width / cols
    cell_h = height / rows

    svg_elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        f'  <rect width="100%" height="100%" fill="#121212" />'
    ]

    for r in range(rows):
        for c in range(cols):
            cx = (c + 0.5) * cell_w
            cy = (r + 0.5) * cell_h

            # Parametric wave function controlling louver rotation and opening
            wave = math.sin(c * 0.35) * math.cos(r * 0.35)
            angle = round(wave * 45, 2)
            louver_h = round(cell_h * (0.25 + 0.55 * abs(wave)), 2)
            louver_w = round(cell_w * 0.75, 2)

            x = round(cx - louver_w / 2, 2)
            y = round(cy - louver_h / 2, 2)

            svg_elements.append(
                f'  <rect x="{x}" y="{y}" width="{louver_w}" height="{louver_h}" '
                f'rx="2" fill="#E07A5F" transform="rotate({angle} {cx} {cy})" />'
            )

    svg_elements.append('</svg>')

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(svg_elements))

    print(f"Parametric SVG saved to {filename}")


if __name__ == "__main__":
    generate_facade_svg()