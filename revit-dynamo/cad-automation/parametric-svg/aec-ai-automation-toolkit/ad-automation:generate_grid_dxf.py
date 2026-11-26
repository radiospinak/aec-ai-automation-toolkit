"""
CAD Automation: Structural Column Grid Generator (.DXF)
Description: Generates an architectural structural grid with column markers
ready to open in AutoCAD, BricsCAD, or import into Revit.
Requires: pip install ezdxf
"""

try:
    import ezdxf
except ImportError:
    print("Please install ezdxf first: pip install ezdxf")
    exit(1)


def create_structural_grid(filename="structural_grid.dxf", cols=5, rows=4, spacing_x=6.0, spacing_y=5.0):
    doc = ezdxf.new(dxfversion="R2010")
    msp = doc.modelspace()

    # Create dedicated CAD layers
    doc.layers.add(name="A-GRID", color=8)    # Gray grid lines
    doc.layers.add(name="S-COLS", color=1)    # Red structural columns

    max_x = (cols - 1) * spacing_x
    max_y = (rows - 1) * spacing_y

    # Draw vertical grid lines
    for i in range(cols):
        x = i * spacing_x
        msp.add_line((x, -1.5), (x, max_y + 1.5), dxfattribs={"layer": "A-GRID"})

    # Draw horizontal grid lines
    for j in range(rows):
        y = j * spacing_y
        msp.add_line((-1.5, y), (max_x + 1.5, y), dxfattribs={"layer": "A-GRID"})

    # Place 0.40m x 0.40m structural columns at intersections
    col_half = 0.20
    for i in range(cols):
        for j in range(rows):
            cx, cy = i * spacing_x, j * spacing_y
            points = [
                (cx - col_half, cy - col_half),
                (cx + col_half, cy - col_half),
                (cx + col_half, cy + col_half),
                (cx - col_half, cy + col_half),
            ]
            msp.add_lwpolyline(points, close=True, dxfattribs={"layer": "S-COLS"})

    doc.saveas(filename)
    print(f"CAD file generated: {filename}")


if __name__ == "__main__":
    create_structural_grid()