# examples/run_15dec.py

from igp_plotter import (
    decode_sbas_asc,
    load_grid,
    build_igp_dataframe,
    plot_igp_points
)

# Use FULL paths for now (safe for beginners)
ASC_FILE = r"C:\Users\yash patel\Desktop\AAI\week1\igp_task\15_dec.ASC"
GRID_FILE = r"C:\Users\yash patel\Desktop\AAI\week1\igp_task\grid.csv"

sbas = decode_sbas_asc(ASC_FILE)
grid = load_grid(GRID_FILE)

dfs = build_igp_dataframe(sbas, grid)

for (prn, band), df in dfs.items():
    if not df.empty:
        plot_igp_points(df, title=f"PRN {prn} | Band {band}")
