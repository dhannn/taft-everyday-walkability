from scripts.styles import * 
import matplotlib.pyplot as plt 

def standard_basemap(buildings_gdf, major_highways_gdf, minor_highways_gdf):
    fig, ax = plt.subplots(figsize=(8, 15), facecolor=Styles.PALETTE['background'])
    plt.axis('off')
    plt.tight_layout(pad=0, w_pad=0, h_pad=0)

    buildings_gdf.plot(
        ax=ax,
        color=Styles.PALETTE['light-gray'],
    )

    # buildings_gdf[buildings_gdf['building'] == 'train_station'].plot(  
    #     ax=ax,
    #     color=Styles.PALETTE['dark-gray'],
    #     zorder=5
    # )

    # if major_highways_gdf != None:
        
    major_highways_gdf.plot(
        ax=ax,
        color=Styles.PALETTE['dark-gray'],
        linewidth=Styles.ROAD_WIDTH['major'] + 1,
        zorder=2
    )

    major_highways_gdf.plot(
        ax=ax,
        color=Styles.PALETTE['gray'],
        linewidth=Styles.ROAD_WIDTH['major'],
        zorder=2
    )

    # scale_length_m = 100
    # x_start = ax.get_xlim()[0] + 25
    # y_pos = ax.get_ylim()[0] + 10

    # # Single clean line
    # ax.plot(
    #     [x_start, x_start + scale_length_m],
    #     [y_pos, y_pos],
    #     color="#1a1a1a",
    #     linewidth=2,
    #     solid_capstyle="butt"
    # )

    # # End ticks
    # for x in [x_start, x_start + scale_length_m]:
    #     ax.plot([x, x], [y_pos - 5, y_pos + 5],
    #             color="#1a1a1a", linewidth=2)

    # # Label
    # ax.text(x_start + scale_length_m / 2, y_pos - 25,
    #         "100 m", ha="center", fontsize=7,
    #         color="#1a1a1a")

        
    minor_highways_gdf.plot(
        ax=ax,
        color=Styles.PALETTE['light-gray'],
        linewidth=Styles.ROAD_WIDTH['minor'],
        zorder=-1
    )

    return fig, ax
