import math


while True:
    calculation = input("What do you want to calculate (area/perimeter/volume/surface)?: ").lower()
    if calculation == "area":
        Area = input("Area of what do you want to calculate?: ").lower()
        if Area == "square":
            side_square = float(input("How long is the side of the square? (cm): "))
            print("The area of this square is:", side_square * side_square, "cm².")
        elif Area == "rectangle":
            side_rectangle = float(input("How long is the first side of the rectangle? (cm): "))
            side_rectangle2 = float(input("How long is the second side of the rectangle? (cm): "))
            print("The area of this rectangle is:", side_rectangle * side_rectangle2, "cm².")
        elif Area == "circle":
            radius_circle = float(input("What is the radius of the circle? (cm): "))
            print("The area of this circle is", math.pi * radius_circle * radius_circle, "cm².")
        elif Area == "triangle":
            side_triangle = float(input("How long is the side of this triangle? (cm): "))
            height_triangle = float(input("How long is the height of this triangle? (cm): "))
            print("The area of this triangle is:", side_triangle * height_triangle / 2, "cm².")
        elif Area == "parallelogram":
            side_parallelogram = float(input("How long is the side of this parallelogram? (cm): "))
            height_parallelogram = float(input("How long is the height of this parallelogram? (cm): "))
            print("The area of this parallelogram is:", side_parallelogram * height_parallelogram, "cm².")
        elif Area == "trapezoid":
            base_trapezoid = float(input("How long is the first base of the trapezoid? (cm): "))
            base_trapezoid2 = float(input("How long is the second base of the trapezoid? (cm): "))
            height_trapezoid = float(input("What is the height of the trapezoid? (cm): "))
            print("The area of this trapezoid is:", ((base_trapezoid + base_trapezoid2) * height_trapezoid) / 2, "cm².")
        else:
            print("I cannot calculate this shape.")

    elif calculation == "perimeter":
        Perimeter = input("Perimeter of what do you want to calculate?: ").lower()
        if Perimeter == "square":
            side_square = float(input("How long is the side of the square? (cm): "))
            print("The perimeter of this square is:", side_square * 4, "cm.")
        elif Perimeter == "rectangle":
            side_rectangle = float(input("How long is the first side of the rectangle? (cm): "))
            side_rectangle2 = float(input("How long is the second side of the rectangle? (cm): "))
            print("The perimeter of this rectangle is:", 2 * (side_rectangle + side_rectangle2), "cm.")
        elif Perimeter == "circle":
            radius_circle = float(input("What is the radius of the circle? (cm): "))
            print("The circumference of this circle is", 2 * math.pi * radius_circle, "cm.")
        elif Perimeter == "triangle":
            side_triangle = float(input("How long is the first side of this triangle? (cm): "))
            side_triangle2 = float(input("How long is the second side of this triangle? (cm): "))
            side_triangle3 = float(input("How long is the third side of this triangle? (cm): "))
            print("The perimeter of this triangle is:", side_triangle + side_triangle2 + side_triangle3, "cm.")
        elif Perimeter == "parallelogram":
            side_parallelogram = float(input("How long is the first side of this parallelogram? (cm): "))
            side_parallelogram2 = float(input("How long is the second side of this parallelogram? (cm): "))
            print("The perimeter of this parallelogram is:", 2 * (side_parallelogram + side_parallelogram2), "cm.")
        elif Perimeter == "trapezoid":
            side_trapezoid = float(input("How long is the first side of the trapezoid? (cm): "))
            side_trapezoid2 = float(input("How long is the second side of the trapezoid? (cm): "))
            side_trapezoid3 = float(input("How long is the third side of the trapezoid? (cm): "))
            side_trapezoid4 = float(input("How long is the fourth side of the trapezoid? (cm): "))
            print("The perimeter of this trapezoid is:", side_trapezoid + side_trapezoid2 + side_trapezoid3 + side_trapezoid4, "cm.")
        else:
            print("I cannot calculate this shape.")

    elif calculation == "volume":
        Volume = input("Volume of what do you want to calculate?: ").lower()
        if Volume == "cube":
            edge_cube = float(input("How long is the edge of the cube? (cm): "))
            print("The volume of this cube is:", edge_cube * edge_cube * edge_cube, "cm³.")
        elif Volume == "cuboid":
            edge_cuboid = float(input("How long is the first edge of the cuboid? (cm): "))
            edge_cuboid2 = float(input("How long is the second edge of the cuboid? (cm): "))
            edge_cuboid3 = float(input("How long is the third edge of the cuboid? (cm): "))
            print("The volume of this cuboid is:", edge_cuboid * edge_cuboid2 * edge_cuboid3, "cm³.")
        elif Volume == "sphere":
            radius_sphere = float(input("What is the radius of the sphere? (cm): "))
            print("The volume of this sphere is", (4 * math.pi * radius_sphere * radius_sphere * radius_sphere) / 3, "cm³.")
        elif Volume == "cylinder":
            radius_cylinder = float(input("What is the radius of the cylinder's base? (cm): "))
            height_cylinder = float(input("How tall is the cylinder? (cm): "))
            print("The volume of this cylinder is", math.pi * radius_cylinder * radius_cylinder * height_cylinder, "cm³.")
        elif Volume == "pyramid":
            edge_pyramid = float(input("How long is the edge of the pyramid? (if it has a square base) (cm): "))
            height_pyramid = float(input("How tall is the pyramid? (cm): "))
            print("The volume of this pyramid is:", (edge_pyramid * edge_pyramid * height_pyramid) / 3, "cm³.")
        elif Volume == "cone":
            height_cone = float(input("How tall is the cone? (cm): "))
            radius_cone = float(input("What is the radius of the cone's base? (cm): "))
            print("The volume of this cone is", (math.pi * radius_cone * radius_cone * height_cone) / 3, "cm³.")
        else:
            print("I cannot calculate this shape.")

    elif calculation == "surface":
        Surface = input("Surface area of what do you want to calculate?: ").lower()
        if Surface == "cube":
            edge_cube = float(input("How long is the edge of the cube? (cm): "))
            print("The surface area of this cube is:", 6 * edge_cube * edge_cube, "cm².")
        elif Surface == "cuboid":
            edge_cuboid = float(input("How long is the first edge of the cuboid? (cm): "))
            edge_cuboid2 = float(input("How long is the second edge of the cuboid? (cm): "))
            edge_cuboid3 = float(input("How long is the third edge of the cuboid? (cm): "))
            print("The surface area of this cuboid is:", 2 * (edge_cuboid * edge_cuboid2 + edge_cuboid2 * edge_cuboid3 + edge_cuboid * edge_cuboid3), "cm².")
        elif Surface == "sphere":
            radius_sphere = float(input("What is the radius of the sphere? (cm): "))
            print("The surface area of this sphere is", 4 * math.pi * radius_sphere * radius_sphere, "cm².")
        elif Surface == "cylinder":
            radius_cylinder = float(input("What is the radius of the cylinder's base? (cm): "))
            height_cylinder = float(input("How tall is the cylinder? (cm): "))
            print("The surface area of this cylinder is:", 2 * math.pi * radius_cylinder * radius_cylinder + 2 * math.pi * radius_cylinder * height_cylinder, "cm².")
        elif Surface == "pyramid":
            edge_pyramid = float(input("How long is the edge of the pyramid? (cm): "))
            height_side = float(input("What is the height of the triangular side face? (cm): "))
            print("The surface area of this pyramid is:", edge_pyramid**2 + 2 * edge_pyramid * height_side, "cm².")
        elif Surface == "cone":
            height_cone = float(input("How tall is the cone? (cm): "))
            radius_cone = float(input("What is the radius of the cone's base? (cm): "))
            print("The surface area of this cone is", math.pi * radius_cone * (radius_cone + (radius_cone**2 + height_cone**2)**0.5), "cm².")
        else:
            print("I cannot calculate this shape.")

    else:
        print("I cannot calculate this.")

    continue_calculation = input("Do you want to calculate again? (yes/no): ").lower()

    if continue_calculation == "no":
        print("Bye!")
        break