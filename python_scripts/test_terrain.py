from altitude_map import Terrain

alt_map = Terrain(3, 0.5)

alt_map.diamond_square(30)

print(alt_map.check_amount_of_columns())
print(alt_map.check_amount_of_rows())

alt_map.save_altitude_map('python_scripts/altitudemaptest1')


alt_map.load_altitude_map('python_scripts/altitudemaptest')

for row in alt_map.matrix:
    print(row)
