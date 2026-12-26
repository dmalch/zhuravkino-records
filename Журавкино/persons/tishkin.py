# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Death, Known, Name, mention, person

person("marfa_maksimovna_rs23_1850",
       mention("r1:Журавкино/57-1-409/1842/birth/f16/child", "mavra_maksimovna_tishkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member15", "marfa_maksimovna"),
       known=[Known(Death(after=1894))])

person("moisej_semenovich",
       mention("r1:Журавкино/12-1-229/1795/household/3/member20", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m6/godfather", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-45/1803/marriage/2/groom", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f13/father", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m4/father", "moisej_semenovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m21/father", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m2/godfather", "moisej_semenovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m6/father", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m4/relative1", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f3/father", "moisej_semenovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f5/father", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m17/godfather", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m11/godfather", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m12/godfather", "moisej_semenovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m9/father", "moisej_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member2", "moisej_semenovich"),
       mention("r1:Журавкино/57-1-404/1835/death/f3/relative1", "moisej_semenovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/4/relative2", "moisej_semenovich_tishkin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/10/witness2", "moisej_semenovich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/20/relative1", "moisej_semenovich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member1", "moisej_semenovich"))

person("matvej_timofeevich_2",
       mention("r1:Авдалово/627-298-12/1782/birth/m12/child", "matvej_timofeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member12", "matvej_timofeevich"),
       mention("r1:Журавкино/57-6-36/1801/marriage/7/groom", "matvej_timofeevich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/f3/father", "matvej_timofeevich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m8/father", "matvej_timofeevich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m13/father", "matvej_timofeevich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m8/father", "matvej_timofeevich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f5/father", "matvej_timofeevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f10/father", "matvej_timofeevich"),
       mention("r1:Журавкино/57-6-114/1824/death/m5/deceased", "matvej_timofeevich"),
       mention("r1:Журавкино/57-6-118/1826/death/f4/relative1", "matvej_timofeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member6", "matvej_timofeevich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/10/relative1", "matvej_timofeevich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member20", "matvej_timofeevich"))

# ai: Урождённая Тишкина, дочь Моисея Семёновича; жена Максима Ивановича Сенкина, венчаны
# ai: 22.01.1839.
person("agafja_moiseevna_senkina",
       mention("r1:Журавкино/57-1-405/1839/marriage/4/bride", "agafja_moiseevna_tishkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m26/mother", "agafja_moiseevna_senkina"))

# ai: Тишкин, родился 24.03.1822; венчан в 1842 году (№ 20) с Прасковьей Никитичной, в ревизии
# ai: 1850-го (двор 18) записан с ней и сыном Евдокимом.
person("efim_moiseevich",
       mention("r1:Журавкино/57-6-105/1822/birth/m9/child", "efim_moiseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member12", "efim_moiseevich"),
       mention("r1:Журавкино/57-6-225/1841/birth/m26/godfather", "efim_moiseevich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/20/groom", "efim_moiseevich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f35/father", "efim_moiseevich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member6", "efim_moiseevich"))

person("irina_agafonovna_semjakina",
       mention("r1:Журавкино/57-6-65/1808/birth/f4/child", "irina_agafonovna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f34/godmother", "irina_agafonovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m16/godmother", "irina_agafonovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m20/godmother", "irina_agafonovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/14/bride", "irina_agafonovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m30/mother", "irina_agafonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member10", "irina"),
       mention("r1:Журавкино/57-1-404/1835/birth/f20/mother", "irina_agafonovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m37/mother", "irina_agafonovna_semjakina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f13/godmother", "irina_agafonovna_tishkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m30/godmother", "irina_agafonovna_tishkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f36/godmother", "irina_agafonovna_tishkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m22/godmother", "irina_agafonovna_tishkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member11", "irina_agafonovna"),
       name=Name(surname="Тишкина", aliases=["Семякина"]))

person("ivan_moiseevich_tishkin",
       mention("r1:Журавкино/57-1-393/1814/birth/m6/child", "ivan_moiseevich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/14/groom", "ivan_moiseevich_tishkin"),
       mention("r1:Журавкино/57-6-148/1832/birth/m30/father", "ivan_moiseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member9", "ivan_moiseevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f20/father", "ivan_moiseevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m37/father", "ivan_moiseevich_semjakin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f7/godfather", "ivan_moiseevich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member3", "ivan_moiseevich"),
       name=Name(surname="Тишкин", aliases=["Семякин"]))

person("sofja_grigorevna_tishkina",
       mention("r1:Журавкино/12-1-229/1795/household/3/member22", "sofja_grigorevna"),
       mention("r1:Журавкино/57-6-102/1821/marriage/2/witness4", "sofja_grigorevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member2", "sofja_grigorevna"),
       mention("r1:Журавкино/57-6-168/1836/death/f6/deceased", "sofja_grigorevna_tishkina"))

person("ivan_matveevich_3",
       mention("r1:Журавкино/57-1-395/1817/birth/m8/child", "ivan_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member11", "ivan_matveevich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/10/groom", "ivan_matveevich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f2/father", "ivan_matveevich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member9", "ivan_matveevich"),
       fixed=[Birth(Date(1817, 3, 19))])

person("artemij_matveevich",
       mention("r1:Журавкино/57-6-52/1805/birth/m8/child", "artemij_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member7", "artemij_matveevich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/4/groom", "artemij_matveevich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/2/witness2", "artemij_matveevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f37/father", "artemij_matveevich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member7", "artemij_matveevich"))

person("efrosinija_filippovna",
       mention("r1:Журавкино/57-1-404/1835/marriage/4/bride", "efrosinija_filippovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f37/mother", "efrosinija_filippovna_tishkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/35/member6", "efrosinija_filippovna"))

# ai: Жена Максима Григорьевича Тишкина, венчаны в 1836 году. Отчество «Афанасьевна» стоит только в
# ai: записи 1840 года (мужская № 12), в остальных, как и в ревизии 1850-го (двор 23), «Ивановна».
person("ekaterina_ivanovna_5",
       mention("r1:Журавкино/57-6-168/1836/marriage/2/bride", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-1-406/1840/birth/m12/mother", "ekaterina_afanasievna_tishkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f16/mother", "ekaterina_ivanovna_tishkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member14", "ekaterina_ivanovna"),
       name=Name(patronymic="Ивановна", aliases=["Афанасьевна"]),
       fixed=[Birth(place="Журавкино")])

person("maksim_grigorevich",
       mention("r1:Журавкино/57-1-393/1814/birth/m8/child", "maksim_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member5", "maksim_grigorevich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/2/groom", "maksim_grigorevich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/10/witness4", "maksim_grigorevich_tishkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/m12/father", "maksim_grigorevich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f2/godfather", "maksim_grigorevich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f16/father", "maksim_grigorevich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member5", "maksim_grigorevich"))

# ai: Урождённая Рузаева, дочь Никиты Иосифовича и Февронии, родилась 20.07.1820. Венчана в 1842
# ai: году (№ 20) с Ефимом Моисеевичем Тишкиным, в ревизии 1850-го (двор 18) записана с ним.
person("praskovja_nikitichna_3",
       mention("r1:Журавкино/57-6-100/1820/birth/f12/child", "praskovja_nikitichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member10", "praskovja_nikitichna"),
       mention("r1:Журавкино/57-1-409/1842/marriage/20/bride", "praskovja_nikitichna"),
       mention("r1:Журавкино/57-1-409/1842/birth/f35/mother", "praskovja_nikitichna_tishkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member14", "praskovja_nikitichna"))

person("david_lavrentievich_tishkin",
       mention("r1:Журавкино/57-7-81/1907/birth/f44/father", "david_lavrentievich_tishkin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m87/father", "david_lavrentievich_tishkin"))

person("va_pavlovna_tishkina",
       mention("r1:Журавкино/57-7-81/1907/birth/f44/mother", "va_pavlovna_tishkina"),
       mention("r1:Журавкино/57-8-87/1914/birth/m87/mother", "vassa_pavlovna_tishkina"))

# ai: Урождённая Тишкина, жена Назара Тимофеевича Шумбасова.
person("anna_petrovna_tishkina",
       mention("r1:Журавкино/57-6-225/1841/marriage/7/bride", "anna_petrovna_tishkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f12/mother", "anna_petrovna_shumbasova"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member16", "anna_petrovna"),
       name=Name(aliases=["Шунбасова"]))

# ai: Сын Артемия Матвеевича: родился 2.05.1842, умер 24.05.1842, «3 недели».
person("nikolaj_artemievich_tishkin",
       mention("r1:Журавкино/57-1-409/1842/birth/m16/child", "nikolaj_artemievich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/death/m9/deceased", "nikolaj_artemievich_tishkin"))

person("artemij_matveevich_tishkin",
       mention("r1:Журавкино/57-1-409/1842/birth/m16/father", "artemij_matveevich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/death/m9/relative1", "artemij_matveevich_tishkin"))

# ai: Родилась в 1842 году; тот же год даёт ревизия 1850-го (двор 23).
person("tatjana_ivanovna_tishkina",
       mention("r1:Журавкино/57-1-409/1842/birth/f2/child", "tatjana_ivanovna_tishkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member18", "tatjana_ivanovna"))

person("ignatij_timofeevich_tishkin",
       mention("r1:Журавкино/57-1-406/1840/marriage/10/witness1", "ignatij_timofeevich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/9/witness3", "ignatij_timofeevich_tishkin"))

person("anton_filippovich_tishkin",
       mention("r1:Журавкино/57-8-87/1914/birth/f87/father", "anton_filippovich_tishkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/881/person", "anton_filippovich_tishkin"))

person("marija_karpovna_tishkina",
       mention("r1:Журавкино/57-8-87/1914/birth/f87/mother", "marija_karpovna_tishkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/882/person", "marija_karpovna_tishkina"))

person("evdokija_filippovna_denjapkina",
       mention("r1:Журавкино/57-4-1244/1915/marriage/9/bride", "evdokija_filippovna_tishkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/296/person", "evdokija_filippovna_denjapkina"))
