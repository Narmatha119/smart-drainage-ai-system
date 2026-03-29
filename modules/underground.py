import numpy as np

def generate_underground_network(dtm, drainage):
    rows, cols = dtm.shape
    underground = np.zeros_like(dtm)

    # find main drainage points
    main_points = np.argwhere(drainage == 1)

    for i in range(0, rows, 5):  # simulate buildings grid
        for j in range(0, cols, 5):

            x, y = i, j

            # connect to nearest drainage point
            distances = np.sqrt((main_points[:,0]-x)**2 + (main_points[:,1]-y)**2)
            idx = np.argmin(distances)

            tx, ty = main_points[idx]

            # draw path
            while (x != tx or y != ty):
                underground[x, y] = 1

                if x < tx: x += 1
                elif x > tx: x -= 1

                if y < ty: y += 1
                elif y > ty: y -= 1

    return underground