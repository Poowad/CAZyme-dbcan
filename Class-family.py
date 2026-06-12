import matplotlib
matplotlib.use('Agg')  # This line fixes the "xcb" and "Qt" error
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import io

# Data provided by the user
data_str = """Family	AZ1	C1-24	DSM44892	DSM44908	IFM12276	NBRC110136	YC2-7
AA1	0	1	3	0	1	2	1
AA2	1	1	0	1	1	2	1
AA3	1	5	2	2	2	2	6
AA4	0	1	1	1	1	1	1
AA5	1	0	0	0	0	0	0
AA6	0	0	0	1	0	0	0
AA7	0	2	1	0	4	4	4
CBM35	1	0	0	0	0	0	0
CBM48	3	1	3	3	2	2	3
CBM50	0	0	0	0	2	0	0
CBM63	0	0	0	0	1	0	0
CBM66	0	0	1	0	0	0	0
CE1	4	15	10	5	15	15	14
CE4	1	1	3	0	2	2	3
CE5	3	6	3	3	7	8	5
CE9	0	1	0	1	1	1	1
CE14	3	5	5	3	3	5	3
CE15	0	0	0	0	0	1	0
GH1	2	1	1	0	3	3	1
GH2	1	0	0	1	0	0	0
GH3	1	1	2	1	2	1	2
GH5	0	0	1	0	0	0	2
GH13	5	7	5	8	5	4	7
GH15	2	5	1	3	3	4	5
GH16	0	0	3	0	0	0	0
GH19	0	0	1	0	1	1	0
GH20	0	0	0	0	0	0	1
GH23	3	4	9	6	13	8	7
GH25	0	2	1	0	1	1	2
GH27	0	1	0	0	0	0	0
GH29	1	0	0	0	1	1	0
GH31	1	0	0	0	0	0	0
GH32	0	0	0	0	1	1	0
GH33	0	0	0	1	0	0	0
GH36	1	0	0	0	0	0	0
GH38	0	1	0	0	0	0	1
GH39	3	0	0	4	0	0	2
GH42	1	0	0	0	0	0	0
GH43	0	1	0	1	0	0	0
GH57	1	1	1	1	1	1	1
GH63	1	1	1	1	1	2	1
GH65	0	1	1	0	0	1	0
GH71	2	0	0	0	0	0	0
GH76	1	1	1	1	2	1	1
GH77	0	0	0	1	0	0	0
GH97	1	0	0	0	0	0	0
GH109	0	0	0	1	0	1	0
GH114	0	0	0	1	0	0	0
GH141	1	0	0	0	0	0	0
GH154	1	0	0	0	0	0	0
GH172	0	0	0	0	1	1	1
GH176	0	0	0	0	1	1	0
GH178	0	0	0	1	0	0	0
GH183	1	5	4	2	5	5	1
GH184	0	0	0	1	0	0	0
GT1	4	7	4	4	5	3	9
GT2	15	15	14	15	16	17	21
GT4	17	12	9	19	19	14	16
GT9	0	0	0	0	5	4	0
GT20	1	1	1	1	1	1	1
GT26	1	0	0	0	0	0	0
GT28	1	1	1	1	1	1	1
GT35	0	1	1	1	1	1	1
GT39	1	1	1	1	1	1	1
GT51	2	3	3	2	3	3	3
GT53	2	4	3	2	2	2	2
GT81	1	1	1	1	2	1	1
GT83	1	6	0	1	2	1	5
GT85	1	1	1	1	1	1	1
GT87	3	2	4	4	5	3	5
GT89	1	1	1	1	1	1	1
PL12	0	1	0	0	0	0	1"""

# Load data
df = pd.read_csv(io.StringIO(data_str), sep='\t')
df['Class'] = df['Family'].str.extract('([a-zA-Z]+)')

classes = ['AA', 'CBM', 'GT', 'PL', 'GH', 'CE']

for cls in classes:
    subset = df[df['Class'] == cls].drop(columns=['Class']).set_index('Family')

    if subset.shape[0] > 1:
        g = sns.clustermap(
            subset,   # FIXED
            cmap="YlGnBu",
            annot=False,
            linewidths=1.5,
            figsize=(8, max(4, len(subset) * 0.4)),
            cbar_pos=(0.02, 0.8, 0.05, 0.18)
        )

        # Get reordered data
        data = g.data2d

        # Add annotations manually
        for i in range(data.shape[0]):
            for j in range(data.shape[1]):
                value = int(data.iloc[i, j])
                g.ax_heatmap.text(
                    j + 0.5,
                    i + 0.5,
                    str(value),
                    ha='center',
                    va='center',
                    color='black',
                    fontsize=8
                )

        # Fix labels
        plt.setp(g.ax_heatmap.get_xticklabels(), rotation=0)
        plt.setp(g.ax_heatmap.get_yticklabels(), rotation=0)

        # Title (must use suptitle for clustermap)
        g.fig.suptitle(f"Clustering Heatmap of {cls} Family")

        g.savefig(f"cazyme_{cls}_heatmap.svg", format='svg')
        plt.close()

    else:
        plt.figure(figsize=(8, 4))
        sns.heatmap(subset, cmap="YlGnBu", annot=True, fmt="d", linewidths=.5)
        plt.title(f"Heatmap of {cls} Family")
        plt.savefig(f"cazyme_{cls}_heatmap.svg", format='svg')
        plt.close()

print("Heatmaps generated successfully.")