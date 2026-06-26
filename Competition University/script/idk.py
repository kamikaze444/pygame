import pygame
import os

pygame.init()

image_path = "graphics/Tiles/tiles.png"
if not os.path.exists(image_path):
    print(f"Error: Missing '{image_path}' in your folder!")
    exit()


sheet = pygame.image.load(image_path)
width, height = sheet.get_size()

display = pygame.display.set_mode((width, height))
sheet = sheet.convert_alpha()

os.makedirs("graphics/Tiles/stone", exist_ok=True)
os.makedirs("graphics/Tiles/grass", exist_ok=True)

TILE_SIZE = 128
perfect_sheet = pygame.Surface((TILE_SIZE * 10, TILE_SIZE * 5), pygame.SRCALPHA)
perfect_sheet.fill((0, 0, 0, 0))
global_bg = sheet.get_at((5, 5))

# Calculate the exact grid zones based on your image dimensions
stone_x_start, stone_x_end = width * 0.015, width * 0.485
grass_x_start, grass_x_end = width * 0.515, width * 0.985
y_start, y_end = height * 0.16, height * 0.98

def extract_and_standardize(x1, x2, folder_name, grid_col_offset):
    cell_w = (x2 - x1) / 5
    cell_h = (y_end - y_start) / 5
    

    margin_x = cell_w * 0.06
    margin_y = cell_h * 0.06
    
    for row in range(5):
        for col in range(5):
            cx = x1 + (col * cell_w) + margin_x
            cy = y_start + (row * cell_h) + margin_y
            cw = cell_w - (margin_x * 2)
            ch = cell_h - (margin_y * 2)
            
            rect = pygame.Rect(int(cx), int(cy), int(cw), int(ch))
            raw_tile = sheet.subsurface(rect).copy().convert_alpha()

            #errase part
            for px in range(raw_tile.get_width()):
                for py in range(raw_tile.get_height()):
                    r, g, b, a = raw_tile.get_at((px, py))

                    diff = abs(r - global_bg[0]) + abs(g - global_bg[1]) + abs(b - global_bg[2])
                    if diff < 45: # Tolerance threshold
                        raw_tile.set_at((px, py), (0, 0, 0, 0))
            
            # 4. Force Uniform Size
            # Scale the cleaned tile to exactly 128x128 using a hard pixel scale (no blurring)
            uniform_tile = pygame.transform.scale(raw_tile, (TILE_SIZE, TILE_SIZE))
            
            # Save the individual perfectly sized tile
            if (row * 5 + col) < 10:
                save_path = f"graphics/Tiles/{folder_name}/0{row * 5 + col}.png"
                pygame.image.save(uniform_tile, save_path)
            else:
                save_path = f"graphics/Tiles/{folder_name}/{row * 5 + col}.png"
                pygame.image.save(uniform_tile, save_path)
            
            # Paste it onto our new unified master sheet
            perfect_sheet.blit(uniform_tile, ((col + grid_col_offset) * TILE_SIZE, row * TILE_SIZE))

print("Extracting, standardizing, and rebuilding all tiles...")

# Run the extractor for both grids
extract_and_standardize(stone_x_start, stone_x_end, "stone", 0)
extract_and_standardize(grass_x_start, grass_x_end, "grass", 5)

# Save the brand new, mathematically perfect master sheet
pygame.image.save(perfect_sheet, "perfect_uniform_tilesheet.png")

print("\n--- SUCCESS ---")
print("1. All 50 individual tiles saved to 'graphics/Tiles/stone' and 'grass'.")
print("2. Every single tile was forced to exactly 128x128 pixels.")
print("3. Backgrounds have been aggressively scrubbed into true transparency.")
print("4. A new master image ('perfect_uniform_tilesheet.png') has been generated!")
pygame.quit()