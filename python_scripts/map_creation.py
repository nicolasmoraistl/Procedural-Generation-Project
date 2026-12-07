from altitude_map import Terrain

test_map = Terrain(10, 0.5)

test_map.diamond_square(30)

final_map = test_map.generate_map(0.325)

final_map.save_ppm_image('python_scripts/generated_map.ppm')