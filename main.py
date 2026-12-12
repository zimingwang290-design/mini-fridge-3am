import os
import sys
import math
from PIL import Image, ImageDraw, ImageFont

def draw_fridge_scene():
    width, height = 1024, 1024
    img = Image.new("RGB", (width, height), (15, 22, 45))
    draw = ImageDraw.Draw(img)

    # 1. Background Fridge Interior (Gradated vertical bands for depth)
    for y in range(height):
        factor = y / height
        r = int(12 + factor * 10)
        g = int(18 + factor * 15)
        b = int(38 + factor * 25)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # Fridge side inner walls (thick borders for depth)
    draw.rectangle([0, 0, 50, height], fill=(10, 14, 30))
    draw.rectangle([width - 50, 0, width, height], fill=(10, 14, 30))
    
    # 2. Enhanced Cold Blue Light Glow & Volumetric Light Rays from Top-Left
    glow_overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow_overlay)
    
    # Volumetric light beams shining down diagonally
    for i in range(5):
        alpha_beam = int(8 - i * 1.2)
        beam_pts = [
            (120, 0),
            (150 + i * 120, 0),
            (300 + i * 180, height),
            (100 + i * 140, height)
        ]
        glow_draw.polygon(beam_pts, fill=(130, 200, 255, max(2, alpha_beam)))

    # Soft glowing concentric circles for cold LED fridge light source
    for r in range(450, 50, -45):
        alpha = int(14 * (1 - r / 450))
        glow_draw.ellipse([150 - r, 80 - r, 150 + r, 80 + r], fill=(110, 190, 255, alpha))
        
    img = Image.alpha_composite(img.convert("RGBA"), glow_overlay).convert("RGB")
    draw = ImageDraw.Draw(img)

    # 2b. Enhanced Disco Light Dots & Sparkling Ambient Light Particles
    disco_overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    disco_draw = ImageDraw.Draw(disco_overlay)
    
    disco_dots = [
        (120, 250, 40, (255, 100, 200, 85)),
        (880, 200, 50, (100, 255, 220, 95)),
        (250, 550, 40, (255, 230, 100, 85)),
        (750, 520, 35, (200, 100, 255, 95)),
        (180, 850, 35, (100, 220, 255, 85)),
        (850, 820, 45, (255, 120, 120, 85)),
        (512, 300, 60, (255, 150, 255, 60)),
    ]
    for dx, dy, dr, dcolor in disco_dots:
        # Outer soft glow
        disco_draw.ellipse([dx - dr, dy - dr, dx + dr, dy + dr], fill=dcolor)
        # Inner bright core
        core_color = (min(255, dcolor[0] + 60), min(255, dcolor[1] + 60), min(255, dcolor[2] + 60), min(255, dcolor[3] + 40))
        disco_draw.ellipse([dx - dr//3, dy - dr//3, dx + dr//3, dy + dr//3], fill=core_color)

    # Sparkling confetti / star dust dots for club atmosphere
    sparkles = [
        (200, 180), (350, 220), (620, 150), (800, 280),
        (90, 480), (450, 460), (910, 430), (130, 680),
        (480, 650), (830, 670), (280, 910), (740, 920)
    ]
    for sx, sy in sparkles:
        disco_draw.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(255, 255, 255, 180))
        disco_draw.line([sx - 8, sy, sx + 8, sy], fill=(255, 255, 255, 120), width=2)
        disco_draw.line([sx, sy - 8, sx, sy + 8], fill=(255, 255, 255, 120), width=2)

    img = Image.alpha_composite(img.convert("RGBA"), disco_overlay).convert("RGB")
    draw = ImageDraw.Draw(img)

    # 3. Fridge Shelves (3 shelves at y=340, y=660, y=940)
    shelf_y_coords = [340, 660, 940]
    for sy in shelf_y_coords:
        # Shelf shadow underneath
        draw.rectangle([40, sy + 15, width - 40, sy + 30], fill=(5, 8, 18))
        # Main metal shelf slab
        draw.rectangle([40, sy, width - 40, sy + 15], fill=(180, 195, 215))
        # Shelf highlight
        draw.line([40, sy + 2, width - 40, sy + 2], fill=(230, 240, 250))
        # Shelf front edge
        draw.rectangle([40, sy + 12, width - 40, sy + 15], fill=(130, 145, 165))

    # 4. Clock on Back Wall (showing 3:00)
    clock_center = (512, 180)
    clock_radius = 70
    # Clock outer rim
    draw.ellipse([clock_center[0] - clock_radius, clock_center[1] - clock_radius,
                  clock_center[0] + clock_radius, clock_center[1] + clock_radius],
                 fill=(245, 245, 250), outline=(40, 50, 70), width=4)
    # Clock face ticks
    for i in range(12):
        angle = i * (2 * math.pi / 12)
        x1 = clock_center[0] + (clock_radius - 10) * math.sin(angle)
        y1 = clock_center[1] - (clock_radius - 10) * math.cos(angle)
        x2 = clock_center[0] + (clock_radius - 5) * math.sin(angle)
        y2 = clock_center[1] - (clock_radius - 5) * math.cos(angle)
        draw.line([x1, y1, x2, y2], fill=(40, 50, 70), width=2)
    # Clock hands: 3:00
    draw.line([clock_center[0], clock_center[1], clock_center[0] + 30, clock_center[1]], fill=(20, 20, 30), width=4) # Hour hand
    draw.line([clock_center[0], clock_center[1], clock_center[0], clock_center[1] - 45], fill=(20, 20, 30), width=3) # Minute hand
    draw.ellipse([clock_center[0] - 5, clock_center[1] - 5, clock_center[0] + 5, clock_center[1] + 5], fill=(200, 50, 50))

    # Font setup
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
    except Exception:
        try:
            font = ImageFont.load_default()
        except Exception:
            font = None

    # '3 A.M.' Neon Caption Banner
    banner_box = [width - 240, 30, width - 40, 90]
    try:
        draw.rounded_rectangle(banner_box, radius=12, fill=(20, 30, 60), outline=(255, 100, 220), width=3)
    except AttributeError:
        draw.rectangle(banner_box, fill=(20, 30, 60), outline=(255, 100, 220))
    if font:
        draw.text((width - 205, 43), "3 A.M.", fill=(255, 120, 240), font=font)
    else:
        draw.text((width - 205, 43), "3 A.M.", fill=(255, 120, 240))

    # 5. Top Shelf Items: Pickle Jar & Leftovers Container
    jar_x, jar_y = 180, 340
    # Glass jar body
    draw.rectangle([jar_x - 45, jar_y - 140, jar_x + 45, jar_y], fill=(180, 220, 210), outline=(120, 160, 150), width=2)
    # Brine / liquid inside
    draw.rectangle([jar_x - 43, jar_y - 110, jar_x + 43, jar_y - 2], fill=(120, 190, 130))
    # Pickles inside
    for px, py in [(jar_x - 15, jar_y - 80), (jar_x + 12, jar_y - 70), (jar_x - 5, jar_y - 40)]:
        draw.ellipse([px - 12, py - 20, px + 12, py + 20], fill=(60, 130, 70), outline=(40, 90, 50))
    # Metal lid
    draw.rectangle([jar_x - 30, jar_y - 160, jar_x + 30, jar_y - 140], fill=(140, 150, 160), outline=(100, 110, 120))
    # Jar label
    draw.rectangle([jar_x - 35, jar_y - 90, jar_x + 35, jar_y - 50], fill=(245, 240, 230), outline=(200, 190, 180))

    # Leftovers Container
    cont_x, cont_y = 840, 340
    draw.rectangle([cont_x - 85, cont_y - 100, cont_x + 85, cont_y], fill=(200, 225, 240), outline=(150, 180, 200), width=3)
    draw.polygon([
        (cont_x - 90, cont_y - 120),
        (cont_x + 95, cont_y - 115),
        (cont_x + 85, cont_y - 100),
        (cont_x - 85, cont_y - 100)
    ], fill=(220, 60, 60), outline=(170, 40, 40))
    draw.rectangle([cont_x - 80, cont_y - 70, cont_x + 80, cont_y - 5], fill=(210, 130, 70))
    draw.line([cont_x - 75, cont_y - 50, cont_x + 75, cont_y - 50], fill=(240, 210, 150), width=6)
    draw.line([cont_x - 75, cont_y - 25, cont_x + 75, cont_y - 25], fill=(180, 80, 50), width=6)

    # 6. Middle Shelf Items: Dancing Cheese Wedge & Singing Milk Carton
    cheese_x, cheese_y = 300, 660
    cheese_pts = [
        (cheese_x - 90, cheese_y),
        (cheese_x + 90, cheese_y),
        (cheese_x + 90, cheese_y - 180)
    ]
    draw.polygon(cheese_pts, fill=(255, 205, 75), outline=(210, 155, 30))
    for hx, hy, hr in [(cheese_x + 20, cheese_y - 60, 18), (cheese_x + 50, cheese_y - 110, 12), (cheese_x - 10, cheese_y - 130, 15)]:
        draw.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(230, 170, 45))
    # Sunglasses
    draw.rectangle([cheese_x - 20, cheese_y - 125, cheese_x + 75, cheese_y - 95], fill=(25, 25, 30), outline=(10, 10, 15), width=2)
    draw.polygon([(cheese_x - 20, cheese_y - 110), (cheese_x - 35, cheese_y - 100), (cheese_x - 20, cheese_y - 90)], fill=(25, 25, 30))
    # Limbs
    draw.line([cheese_x - 50, cheese_y, cheese_x - 80, cheese_y - 40], fill=(210, 155, 30), width=8)
    draw.line([cheese_x - 80, cheese_y - 40, cheese_x - 100, cheese_y - 35], fill=(50, 50, 50), width=6)
    draw.line([cheese_x + 20, cheese_y, cheese_x + 25, cheese_y + 30], fill=(210, 155, 30), width=8)
    draw.line([cheese_x - 20, cheese_y - 100, cheese_x - 70, cheese_y - 140], fill=(210, 155, 30), width=7)
    draw.line([cheese_x + 60, cheese_y - 115, cheese_x + 100, cheese_y - 80], fill=(210, 155, 30), width=7)

    # Singing Milk Carton
    milk_x, milk_y = 720, 660
    milk_w, milk_h = 130, 210
    draw.rectangle([milk_x - milk_w//2, milk_y - milk_h, milk_x + milk_w//2, milk_y], fill=(250, 250, 255), outline=(200, 210, 230), width=3)
    draw.polygon([
        (milk_x - milk_w//2, milk_y - milk_h),
        (milk_x + milk_w//2, milk_y - milk_h),
        (milk_x, milk_y - milk_h - 60)
    ], fill=(80, 140, 220), outline=(50, 100, 180), width=2)
    draw.rectangle([milk_x - milk_w//2, milk_y - milk_h + 40, milk_x + milk_w//2, milk_y - milk_h + 110], fill=(90, 150, 230))
    # Face
    draw.arc([milk_x - 35, milk_y - 110, milk_x - 15, milk_y - 90], start=0, end=180, fill=(30, 30, 40), width=4)
    draw.arc([milk_x + 15, milk_y - 110, milk_x + 35, milk_y - 90], start=0, end=180, fill=(30, 30, 40), width=4)
    draw.ellipse([milk_x - 18, milk_y - 85, milk_x + 18, milk_y - 50], fill=(40, 40, 50))
    draw.ellipse([milk_x - 10, milk_y - 78, milk_x + 10, milk_y - 58], fill=(180, 60, 60))
    draw.line([milk_x - milk_w//2, milk_y - 90, milk_x - milk_w//2 - 35, milk_y - 70], fill=(200, 210, 230), width=6)
    draw.line([milk_x - milk_w//2 - 40, milk_y - 100, milk_x - milk_w//2 - 40, milk_y], fill=(180, 180, 190), width=4)
    draw.ellipse([milk_x - milk_w//2 - 50, milk_y - 115, milk_x - milk_w//2 - 30, milk_y - 95], fill=(70, 70, 80))

    # 6b. Enhanced Motion Lines & Sound Ripples
    # Cheese groove arc ripples
    draw.arc([cheese_x - 120, cheese_y - 170, cheese_x - 60, cheese_y - 70], start=160, end=380, fill=(255, 240, 150), width=5)
    draw.arc([cheese_x - 135, cheese_y - 185, cheese_x - 45, cheese_y - 55], start=160, end=380, fill=(255, 220, 100), width=3)
    draw.arc([cheese_x + 60, cheese_y - 100, cheese_x + 120, cheese_y], start=-20, end=180, fill=(255, 240, 150), width=5)
    
    # Milk sound wave ripples (concentric audio arcs)
    for r_offset in [0, 20, 40]:
        draw.arc([milk_x + 55 - r_offset, milk_y - 140 - r_offset, milk_x + 115 + r_offset, milk_y - 60 + r_offset], 
                 start=-50, end=50, fill=(130, 210, 255), width=4 - r_offset//20)

    # 7. Bottom Shelf Audience: Egg Carton with Eggs
    carton_x, carton_y = 512, 940
    draw.rectangle([carton_x - 220, carton_y - 70, carton_x + 220, carton_y], fill=(190, 140, 95), outline=(140, 95, 60), width=3)
    for ex in [carton_x - 150, carton_x - 90, carton_x - 30, carton_x + 30, carton_x + 90, carton_x + 150]:
        draw.ellipse([ex - 32, carton_y - 140, ex + 32, carton_y - 10], fill=(255, 255, 245), outline=(220, 215, 195), width=2)
        draw.ellipse([ex - 12, carton_y - 85, ex - 6, carton_y - 75], fill=(40, 40, 50))
        draw.ellipse([ex + 6, carton_y - 85, ex + 12, carton_y - 75], fill=(40, 40, 50))
        draw.arc([ex - 8, carton_y - 70, ex + 8, carton_y - 50], start=0, end=180, fill=(40, 40, 50), width=3)

    # 8. Floating Music Notes & Stars in the air
    notes_and_stars = [
        (200, 480, '♪', (100, 200, 255)),
        (380, 400, '♫', (255, 220, 100)),
        (650, 450, '♪', (255, 150, 220)),
        (820, 520, '★', (255, 240, 120)),
        (150, 780, '★', (120, 220, 255)),
        (880, 750, '♪', (220, 150, 255)),
        (512, 530, '♫', (255, 255, 150)),
    ]

    for nx, ny, symbol, color in notes_and_stars:
        if font:
            draw.text((nx, ny), symbol, fill=color, font=font)
        else:
            draw.ellipse([nx - 8, ny - 8, nx + 8, ny + 8], fill=color)

    # 9. Output Directory and File Handling
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    filepath = os.path.join(output_dir, "entry.png")
    img.save(filepath, "PNG", optimize=True)
    os.chmod(filepath, 0o644)
    
    print(f"Successfully generated enhanced 3 a.m. fridge scene at: {filepath}")

if __name__ == "__main__":
    draw_fridge_scene()
