from modules import preprocess, dtm, hydrology, drainage, visualization
import numpy as np
import os
import glob
from modules import visualization_3d
from modules import metrics
import json
from modules import flood_animation
from modules import drainage
from modules import underground




files = glob.glob("output/maps/*.png")
for f in files:
    os.remove(f)

def run_pipeline():
    print("Starting pipeline...")

    # 🔥 ADVANCED CHUNK PROCESSING (PLACE HERE)
    from modules.preprocess import load_las_chunked
    import numpy as np
    terrain_list = []

    for chunk in load_las_chunked("data/raw/PIRAYANKUPPAM.las"):
        print("Processing chunk:", chunk.shape)

        partial_dtm = dtm.create_dtm(chunk, resolution=100)
        terrain_list.append(partial_dtm)

    terrain = np.mean(terrain_list, axis=0)

    slope = hydrology.compute_slope(terrain)

    flow = hydrology.flow_accumulation(terrain)
    visualization_3d.plot_3d_terrain(terrain, "output/maps/5_3d_terrain.png")
    flood_animation.simulate_flood(terrain)

# Flood model
    low_elev = np.percentile(terrain, 30)

    flood = np.zeros_like(terrain)
    flood[(terrain < low_elev) & (slope < 0.1)] = 2
    flood[(terrain < low_elev) & (slope >= 0.1)] = 1
    flood[flow > 3] = 2
    results = metrics.evaluate_flood_model(flood)

    with open("output/results/summary.json", "w") as f:
        json.dump(results, f, indent=4)

    print("Model Accuracy:", results)

    # Drainage path
    flow_dir = drainage.compute_flow_direction(terrain)
    flow_acc = drainage.compute_flow_accumulation(flow_dir)
    drain_net = drainage.trace_drainage_paths(flow_dir, flow_acc, threshold=80)
    und_net = underground.generate_underground_network(terrain, drain_net)

    visualization.plot_drainage(
        terrain,
        drain_net,
        "output/maps/4_drainage_map.png"
    )
    visualization.plot_underground(
    terrain,
    und_net,
    "output/maps/6_underground_drainage.png"
)

    # SAVE ALL IMAGES
    visualization.save_dtm(terrain, "output/maps/1_dtm.png")
    visualization.save_slope(slope, "output/maps/2_slope.png")
    visualization.save_flood(flood, "output/maps/3_flood_map.png")
    #visualization.save_drainage(terrain, path, "output/maps/4_drainage_map.png")

    print("Pipeline completed!")
    #print("Total points loaded:", len(points))