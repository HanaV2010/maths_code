def render_mandelbrot(width=60, height=25):
    x_min, x_max = -2.0, 0.5
    y_min, y_max = -1.0, 1.0
    chars = " .:-=+*#%@"
    
    for h in range(height):
        line = ""
        for w in range(width):
            c = complex(x_min + w * (x_max - x_min) / width, 
                        y_min + h * (y_max - y_min) / height)
            z = 0j
            for i in range(len(chars)):
                if abs(z) > 2:
                    break
                z = z*z + c
            line += chars[i % len(chars)]
        print(line)

render_mandelbrot()