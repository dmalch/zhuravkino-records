# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Known, Name, mention, person

# ai: Дочь Никиты Прокофьевича, родилась 20.02.1823; первая жена Ивана Васильевича Косолапова, 27
# ai: лет в ревизии 1850 года (двор 7). Умерла 2.05.1852 (женская № 5), «28 лет»; в октябре того же
# ai: года он венчался с Агафьей Матвеевной. У Никиты была и старшая дочь Авдотья, 16 лет в 1834
# ai: году.
person("evdokija_nikitichna_4",
       mention("r1:Журавкино/57-1-397/1823/birth/f2/child", "evdokija_nikitichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member7", "evdokija_nikitichna"),
       mention("r1:Журавкино/57-1-413/1845/birth/f23/mother", "evdokija_nikitichna_kosolapova"),
       mention("r1:Журавкино/?-?-?/1848/birth/f15/mother", "evdokija_nikitichna_kosolapova"),
       mention("r1:Журавкино/12-1-1767/1850/household/7/member7", "evdokija_nikitichna"),
       known=[Known(Name(maiden="Сандина"))])

person("vasilij_tarasovich_kosolapov",
       mention("r1:Журавкино/57-1-413/1845/birth/f23/relative1", "vasilij_tarasovich_kosolapov"),
       mention("r1:Журавкино/57-6-304/1847/birth/f32/godfather", "vasilij_tarasovich_kosolapov"),
       mention("r1:Журавкино/57-1-423/1849/marriage/8/witness2", "vasilij_tarasovich_kosolapov"))

# ai: Первая жена Евдокия Никитична умерла 2.05.1852 (женская № 5); 26.10.1852 (№ 17) он венчан с
# ai: Агафьей Матвеевной.
person("ivan_vasilevich_kosolapov",
       mention("r1:Журавкино/57-6-118/1826/birth/m30/child", "ivan_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/7/member3", "ivan_vasilevich"),
       mention("r1:Журавкино/57-1-409/1842/birth/f29/godfather", "ivan_vasilevich_kosolapov"),
       mention("r1:Журавкино/57-1-413/1845/birth/f23/father", "ivan_vasilevich_kosolapov"),
       mention("r1:Журавкино/?-?-?/1848/birth/f15/father", "ivan_vasilevich_kosolapov"),
       mention("r1:Журавкино/12-1-1767/1850/household/7/member2", "ivan_vasilevich"),
       mention("r1:Журавкино/57-6-367/1853/birth/m31/father", "ivan_vasilevich_kosolapov"),
       mention("r1:Журавкино/57-6-422/1858/birth/m9/father", "ivan_vasilevich_kosolapov"),
       mention("r1:Журавкино/57-6-468/1863/birth/m1/father", "ivan_vasilevich_kosolapov"),
       mention("r1:Журавкино/57-6-498/1866/birth/m11/father", "ivan_vasilevich_kosolapov"))

person("agafja_matveevna_kosolapova",
       mention("r1:Журавкино/57-6-367/1853/birth/m31/mother", "agafja_matveevna_kosolapova"),
       mention("r1:Журавкино/57-6-422/1858/birth/m9/mother", "agafja_matveevna_kosolapova"),
       mention("r1:Журавкино/57-6-468/1863/birth/m1/mother", "agafja_matveevna_kosolapova"),
       mention("r1:Журавкино/57-6-498/1866/birth/m11/mother", "agafja_matveevna_kosolapova"))

# ai: Крестила детей Ивана Васильевича Косолапова от обоих его браков, всякий раз вместе с Трофимом
# ai: Никитичем Сандиным: 1845 (женская № 23), 1848 (женская № 15), 1849 (женская № 19), 1852
# ai: (женская № 17), 1853 (мужская № 31) и 1855 (мужская № 49) годы.
person("anastasija_vasilevna_kosolapova",
       mention("r1:Журавкино/57-1-413/1845/birth/f23/godmother", "anastasija_vasilevna_kosolapova"),
       mention("r1:Журавкино/?-?-?/1848/birth/f15/godmother", "anastasija_vasilevna_kosolapova"),
       mention("r1:Журавкино/57-6-367/1853/birth/m31/godmother", "anastasija_vasilevna"))

person("feodora_ivanovna_kosolapova",
       mention("r1:Журавкино/57-1-413/1845/birth/f23/child", "feodora_ivanovna_kosolapova"),
       mention("r1:Журавкино/57-6-468/1863/birth/m1/godmother", "feodora_ivanovna_kosolapova"),
       mention("r1:Журавкино/57-6-498/1866/birth/m11/godmother", "feodora_ivanovna_kosolapova"))
