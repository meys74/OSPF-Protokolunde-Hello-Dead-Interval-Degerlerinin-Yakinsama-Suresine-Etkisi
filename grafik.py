import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("olcumler.csv")
ozet = df.groupby(["senaryo", "hello", "dead"])["sure_sn"].agg(
    ["count", "mean", "std", "min", "max"]).reset_index()
print(ozet.round(2).to_string(index=False))
ozet.round(2).to_csv("ozet.csv", index=False)

etiket = [f"{s}\n({h}/{d})" for s, h, d in zip(ozet.senaryo, ozet.hello, ozet.dead)]
fig, ax = plt.subplots(figsize=(6, 4), dpi=200)
ax.bar(etiket, ozet["mean"], yerr=ozet["std"], capsize=4,
       color="#4C72B0", label="Ölçülen ortalama ± std. sapma")
ax.plot(etiket, ozet["dead"], "o--", color="#C44E52", label="Dead interval (teorik üst sınır)")
for i, r in ozet.iterrows():
    ax.scatter([i] * int(r["count"]), df[df.senaryo == r.senaryo].sure_sn,
               color="k", s=8, zorder=3)
ax.set_xlabel("Senaryo (Hello/Dead, sn)")
ax.set_ylabel("Kesinti / yakınsama süresi (sn)")
ax.set_title("Hello/Dead değerinin OSPF yakınsama süresine etkisi")
ax.legend(fontsize=7)
fig.tight_layout()
fig.savefig("yakinsama_grafik.png")
