from PIL import Image
import svgwrite

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def process_image(img, mode, colors=8, mono_color="#000000"):
    if mode == "Monocromático":
        gray = img.convert("L")
        base_r, base_g, base_b = hex_to_rgb(mono_color)

        colored = Image.new("RGBA", img.size)
        for x in range(img.width):
            for y in range(img.height):
                l = gray.getpixel((x, y)) / 255
                colored.putpixel(
                    (x, y),
                    (
                        int(base_r * l),
                        int(base_g * l),
                        int(base_b * l),
                        255
                    )
                )
        return colored

    if mode == "Cores simplificadas":
        return img.convert("RGBA").quantize(colors=colors).convert("RGBA")

    return img.convert("RGBA")


def image_to_svg(img, output_svg_path, pixel_size, progress_callback=None):
    width, height = img.size
    pixels = img.load()

    dwg = svgwrite.Drawing(
        output_svg_path,
        size=(width * pixel_size, height * pixel_size),
        profile="tiny"
    )

    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            if a == 0:
                continue

            dwg.add(
                dwg.rect(
                    insert=(x * pixel_size, y * pixel_size),
                    size=(pixel_size, pixel_size),
                    fill=f"rgb({r},{g},{b})",
                    fill_opacity=a / 255,
                    stroke="none"
                )
            )

        if progress_callback:
            progress_callback((y + 1) / height)

    dwg.save()
