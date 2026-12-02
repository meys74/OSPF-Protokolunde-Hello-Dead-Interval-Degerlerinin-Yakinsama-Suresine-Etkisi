# OSPF Hello/Dead Interval'in Yakınsama Süresine Etkisi

## Araştırma sorusu
Hello/Dead interval değerleri, bir bağlantı kesildiğinde OSPF yakınsama süresini nasıl etkiler?

## Ortam
- Cisco Packet Tracer (sürüm: 9.0.1.0858), Realtime modu
- 4 x Cisco 2911 router, 1 x 2960 switch, 2 x PC

## Topoloji
```
         R1 (Router1)
        /  \
PC0-R0      SW0 -- R3 (Router3) -- PC1
        \          /
         R2 (Router2)
```
Ana yol: Router0 - Router1 - Switch0 - Router3 (cost 1+1+1)
Yedek yol: Router0 - Router2 - Router3 (cost 10+1+1)

## IP planı
| Bağlantı | Ağ |
|---|---|
| PC0 - Router0 | 192.168.1.0/24 (PC0 .10, gateway .1) |
| Router0 - Router1 | 10.0.12.0/30 |
| Router1 - Switch0 - Router3 | 10.0.24.0/30 |
| Router0 - Router2 | 10.0.13.0/30 |
| Router2 - Router3 | 10.0.34.0/30 |
| Router3 - PC1 | 192.168.2.0/24 (PC1 .10, gateway .1) |

## Kurulum
1. `topoloji.pkt` dosyasını Packet Tracer'da açın (ya da config dosyalarıyla sıfırdan kurun).
2. Router yapılandırmaları `config/` klasöründedir (OSPF process 1, area 0).
3. Doğrulama: `show ip ospf neighbor` (Router1'de 2 komşu FULL), `tracert 192.168.2.10` (192.168.1.1 -> 10.0.12.2 -> 10.0.24.2 -> hedef).

## Deney prosedürü (her deneme için)
1. Switch fa0/2 VLAN 1'de, Router1'de iki komşu FULL olsun.
2. Router1 g0/1 ve Router3 g0/2'de aynı Hello/Dead değerini ayarlayın (A 10/40, B 5/20, C 2/8, D 1/3).
3. PC0'da `ping 192.168.2.10 -n 1000` başlatın, 3-4 Reply bekleyin.
4. Switch'te `interface fa0/2` altında `switchport access vlan 99` yazıp Enter'a basın, kronometreyi başlatın.
5. Timed out'lardan sonra ilk `Reply from` geldiğinde kronometreyi durdurun. Ctrl+C ile ping'i bitirin.
6. Router1'de `show logging` ile `Dead timer expired` mesajını doğrulayın.
7. Port'u `switchport access vlan 1` ile geri alın, FULL olana kadar bekleyin (ölçüme dahil değil).
8. Her senaryoda 5 tekrar yapın, sonucu `olcumler.csv`'ye ekleyin.

Kesinti, switch portunu VLAN 99'a almakla oluşturulur; böylece router'lar link-down görmez ve komşuluk Dead timer ile düşer.

## Analiz
```
pip install pandas matplotlib
python grafik.py
```
Çıktılar: `ozet.csv`, `yakinsama_grafik.png`.

## Sonuçlar (n=5, sn)
| Senaryo | Hello/Dead | Ortalama | Std. sapma |
|---|---|---|---|
| A | 10/40 | 43.24 | 8.72 |
| B | 5/20 | 25.34 | 0.25 |
| C | 2/8 | 13.06 | 0.29 |
| D | 1/3 | 12.63 | 0.32 |

## Sınırlılıklar
- Süre elle kronometreyle ölçüldü (başlatma/durdurma gecikmesi ~1-2 sn).
- Packet Tracer'da her `Request timed out` yaklaşık 6 sn sürüyor; ölçüm çözünürlüğü bu yüzden kaba. C ve D (~12-13 sn) yöntemin ölçüm tabanında kalıyor, ikisi arasındaki fark anlamlı değil.
- Packet Tracer simülasyon zamanı gerçek zamanı birebir yansıtmayabilir; cihaz saatleri birbirinden bağımsızdır.
- Loglarda her olay çift ve hem "Dead timer expired" hem "Interface down or detached" olarak görünüyor (Packet Tracer davranışı).
- Her senaryo yalnızca 5 tekrar.
