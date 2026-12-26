# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, CauseOfDeath, Date, Death, Known, Name, mention, person

# ai: Родилась около 1863 года, восприемница 1880 года. Дочь тех же родителей, Антона Семёновича и
# ai: Анастасии Григорьевны, родившаяся в 1851 году, — старшая сестра с тем же именем.
person("evdokija_antonovna_tjuzhina",
       mention("r1:Журавкино/627-298-56/1880/birth/f27/godmother", "evdokija_antonovna_tjuzhina"),
       mention("r1:Журавкино/627-298-56/1880/marriage/27/bride", "evdokija_antonovna_tjuzhina"),
       name=Name(aliases=["Сандина"]))

person("domna_ilinichna_tjuzhina",
       mention("r1:Журавкино/57-7-81/1906/birth/f1/child", "domna_ilinichna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1907/death/f2/deceased", "domna_ilinichna"),
       name=Name(surname="Тюжина"))

person("mihail_ivanovich_tjuzhin",
       mention("r1:Журавкино/57-7-81/1907/birth/m80/child", "mihail_ivanovich_tjuzhin"),
       mention("r1:Журавкино/card/wwii/isp-chelovek_spisok14707754/person", "mihail_ivanovich_tjushin"),
       mention("r1:Журавкино/card/wwii/memorial-chelovek_vpp19346631/person", "mihail_ivanovich_tjuzhin"),
       mention("r1:Журавкино/card/wwii/memorial-chelovek_vpp19117843/person", "mihail_ivanovich_tjuzhin"),
       mention("r1:Журавкино/card/wwii/memorial-chelovek_dopolnitelnoe_donesenie8139041/person", "mihail_ivanovich_tjuzhin"),
       name=Name(aliases=["Тюшин"]),
       known=[Known(Name(surname="Тюжин"), Death(Date(1942, 3)))])

person("anisja_ivanovna_tjuzhina",
       mention("r1:Журавкино/57-7-81/1903/birth/f104/godmother", "anisja_ivanovna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1907/birth/f56/mother", "anisja_ivanovna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1907/birth/m125/godmother", "anisja_ivanovna_tjuzhina"),
       mention("r1:Журавкино/57-8-87/1909/birth/m75/mother", "anisja_ivanovna_tjuzhina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/826/person", "anisja_ivanovna_tjuzhina"),
       known=[Known(Name(surname="Тюжина", maiden="Рузаева"), Birth(before=1884))])

person("semen_prokopievich_tyuzhin",
       mention("r1:Журавкино/57-6-36/1801/birth/m3/child", "semen_prokopievich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/8/groom", "semen_prokopievich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f15/father", "semen_prokopievich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m17/father", "semen_prokopievich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f5~апр/father", "semen_prokopievich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m5/father", "semen_prokopievich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/7/witness2", "semen_prokopievich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m46/father", "semen_prokopievich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f46/father", "semen_prokopievich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f46/relative1", "semen_prokopievich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m11/godfather", "semen_prokopievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member10", "semen_prokopievich"),
       mention("r1:Журавкино/57-6-172/1837/death/f11/relative1", "semen_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-405/1839/marriage/7/relative1", "semen_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f3/father", "semen_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/9/witness2", "semen_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-406/1840/death/f13/relative1", "semen_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-413/1845/marriage/17/witness2", "semen_prokopievich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member1", "semen_prokopievich"),
       mention("r1:Журавкино/57-6-498/1866/death/f6/relative1", "semen_prokopievich_tjuzhin"),
       name=Name(surname="Тюжин", aliases=["Сандин", "Прокофьевич"]))

person("vassa_afanasievna_tyuzhina",
       mention("r1:Журавкино/57-6-90/1816/marriage/8/bride", "vassa_afanasievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member11", "vassa"),
       mention("r1:Журавкино/57-1-406/1840/birth/f3/mother", "vassa_afanasievna_sandina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f24/godmother", "vassa_afanasievna"),
       mention("r1:Журавкино/57-1-413/1845/birth/f13/godmother", "vassa_afanasievna_sandina"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member6", "vassa_afanasievna"),
       mention("r1:Журавкино/57-6-367/1853/birth/f41/godmother", "vassa_afanasievna"),
       mention("r1:Журавкино/57-6-498/1866/death/f6/deceased", "vassa_afanasievna_tjuzhina"),
       name=Name(surname="Тюжина", aliases=["Сандина"]))

person("rodion_egorovich_tyuzhin",
       mention("r1:Журавкино/57-6-304/1847/birth/m13/child", "irodion_egorovich_tjuzhin"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member3", "rodion_egorovich"),
       mention("r1:Журавкино/57-6-498/1866/marriage/18/groom", "rodion_egorovich_tjuzhin"),
       known=[Known(Name(surname="Тюжин", aliases=["Сандин"]))])

person("georgij_semenovich_tyuzhin",
       mention("r1:Журавкино/57-6-100/1820/birth/m17/child", "georgij_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member14", "egor_semenovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/7/groom", "egor_semenovich_sandin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m6/father", "egor_semenovich_sandin"),
       mention("r1:Журавкино/57-6-245/1843/death/m14/relative1", "egor_semenovich_sandin"),
       mention("r1:Журавкино/57-1-413/1845/birth/m19/godfather", "egor_semenovich_sandin"),
       mention("r1:Журавкино/57-6-304/1847/birth/m13/father", "egor_semenovich_tjuzhin"),
       mention("r1:Журавкино/?-?-?/1848/birth/m7/godfather", "egor_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-1-423/1849/birth/f16/godfather", "egor_semenovich_sandin"),
       mention("r1:Журавкино/57-1-423/1849/birth/m30/father", "egor_semenovich_tjuzhin"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member2", "egor_semenovich"),
       mention("r1:Журавкино/57-1-425а/1850/birth/m41/godfather", "egor_semenovich_sandin"),
       mention("r1:Журавкино/57-6-378/1854/birth/f46/godfather", "egor_semenovich_sandin"),
       mention("r1:Журавкино/57-1-431/1855/birth/f21/godfather", "egor_semenovich_tjuzhin"),
       name=Name(surname="Тюжин", aliases=["Егор", "Сандин"]))

person("anastasija_grigorevna_tyuzhina",
       mention("r1:Журавкино/57-6-102/1821/birth/f25/child", "anastasija_grigorevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/50/member7", "anastasija_grigorevna"),
       mention("r1:Журавкино/57-1-413/1845/birth/m20/godmother", "anastasija_grigorevna_sandina"),
       mention("r1:Журавкино/57-6-304/1847/birth/m18/mother", "anastasija_grigorevna_sandina"),
       mention("r1:Журавкино/?-?-?/1848/birth/f35/mother", "anastasija_grigorevna_sandina"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member9", "anastasija_grigorevna"),
       mention("r1:Журавкино/57-1-426/1851/birth/f6/mother", "anastasija_grigorevna_tjuzhina"),
       mention("r1:Журавкино/57-1-425а/1852/birth/m37/mother", "anastasija_grigorevna_tjuzhina"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m22/mother", "anastasija_grigorevna_tjuzhina"),
       mention("r1:Журавкино/57-1-434/1859/birth/f14/mother", "anastasija_grigorevna_tjuzhina"),
       mention("r1:Журавкино/57-6-450/1861/birth/m20/mother", "anastasija_grigorevna_tjuzhina"),
       mention("r1:Журавкино/57-6-498/1866/birth/m7/mother", "anastasija_grigorevna_tjuzhina"),
       name=Name(surname="Тюжина", aliases=["Сандина"]))

person("ivan_egorovich_tyuzhin",
       mention("r1:Журавкино/57-1-423/1849/birth/m30/child", "ivan_egorovich_tjuzhin"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member4", "ivan_egorovich"),
       mention("r1:Журавкино/627-298-56/1880/marriage/6/witness2", "ivan_egorovich_tjuzhin"),
       mention("r1:Журавкино/627-298-56/1880/marriage/20/witness1", "ivan_egorovich_tjuzhin"),
       mention("r1:Журавкино/627-298-56/1880/marriage/34/witness2", "ivan_egorovich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1905/death/m8/deceased", "ivan_georgievich_tjuzhin"),
       name=Name(aliases=["Георгиевич"]),
       known=[Known(Name(surname="Тюжин", aliases=["Сандин"]), Death(Date(1905, 2, 21), place="Журавкино"))])

person("dementij_semenovich_tyuzhin",
       mention("r1:Журавкино/57-1-400/1828/birth/m46/child", "demid_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member16", "dementij_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member10", "dementij_semenovich"),
       name=Name(given="Дементий", surname="Тюжин", aliases=["Демид", "Сандин"]))

# ai: Крестил семерых детей Трофима Никитича Сандина и Марии Галактионовны (1842–1855). В части
# ai: записей назван «Сандиным».
person("anton_semenovich_tyuzin",
       mention("r1:Журавкино/57-6-118/1826/birth/m5/child", "anton_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member15", "anton_semenovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m32/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-6-245/1843/birth/m32/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-1-416/1846/birth/m15/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-6-304/1847/birth/m18/father", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-6-304/1847/death/m42/relative1", "anton_semenovich_sandin"),
       mention("r1:Журавкино/?-?-?/1848/birth/f35/father", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-1-423/1849/birth/m15/godfather", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-1-423/1849/birth/f31/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-1-423/1849/birth/m24/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-1-423/1849/birth/f32/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member5", "anton_semenovich"),
       mention("r1:Журавкино/57-1-426/1851/birth/f6/father", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-1-426/1851/death/f41/relative1", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f9/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f10/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-1-425а/1852/birth/m17/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-1-425а/1852/birth/m37/father", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-6-367/1853/marriage/10/witness3", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-6-367/1853/birth/m18/godfather", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-6-378/1854/birth/m13/godfather", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-6-378/1854/marriage/8/witness3", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-1-431/1855/birth/f8/godfather", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-1-431/1855/birth/f10/godfather", "anton_semenovich_sandin"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m22/father", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m34/godfather", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-1-434/1859/birth/m11/godfather", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-1-434/1859/birth/f14/father", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-1-434/1859/birth/m13/godfather", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-6-441/1860/death/f14/relative1", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-6-450/1861/birth/m20/father", "anton_semenovich_tjuzhin"),
       mention("r1:Журавкино/57-6-498/1866/birth/m7/father", "anton_semenovich_tjuzhin"),
       name=Name(surname="Тюжин", aliases=["Сандин"]))

person("fekla_antonovna_tyuzhina",
       mention("r1:Журавкино/?-?-?/1848/birth/f35/child", "fekla_antonovna_sandina"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member12", "fekla_antonovna"),
       name=Name(maiden="Тюжина", aliases=["Сандина"]))

# ai: В ревизии 1850 года (двор 100) отчество «Родионова», в остальных записях «Петрова».
person("vasilisa_petrovna",
       mention("r1:Журавкино/57-1-405/1839/marriage/7/bride", "vassa_petrovna"),
       mention("r1:Журавкино/57-6-225/1841/birth/m6/mother", "vasilisa_petrovna_sandina"),
       mention("r1:Журавкино/57-6-304/1847/birth/m13/mother", "vassa_petrovna_tjuzhina"),
       mention("r1:Журавкино/57-1-423/1849/birth/m30/mother", "vassa_petrovna_tjuzhina"),
       mention("r1:Журавкино/12-1-1767/1850/household/100/member7", "vasilisa_rodionovna"),
       name=Name(surname="Тюжина", aliases=["Сандина", "Родионовна"]))

person("ilja_ivanovich_tjuzhin",
       mention("r1:Журавкино/57-7-81/1903/marriage/10/groom", "ilja_ivanovich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1906/birth/f1/father", "ilja_ivanovich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1907/death/f2/relative1", "ilja_ivanovich_tjuzhin"),
       known=[Known(Name(surname="Тюжин"), Death(Date(1915, 7, 20)), CauseOfDeath("пропал без вести"))])

person("matrona_semenovna_tjuzhina",
       mention("r1:Журавкино/57-6-304/1847/birth/m13/godmother", "matrona_semenovna_tjuzhina"),
       mention("r1:Журавкино/57-1-423/1849/birth/m30/godmother", "matrona_semenovna_tjuzhina"))

# ai: Тюжина — девичья фамилия: дочь Епифана Антоновича.
person("varvara_epifanovna_tjuzhina",
       mention("r1:Журавкино/57-7-81/1905/birth/f17/godmother", "varvara_epifanovna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1907/birth/m80/godmother", "varvara_epifanovna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1907/birth/f56/godmother", "varvara_epifanovna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1907/birth/m130/godmother", "varvara_epifanovna_tjuzhina"),
       mention("r1:Журавкино/57-8-87/1909/birth/m75/godmother", "varvara_epifanovna_tjuzhina"),
       known=[Known(Name(maiden="Тюжина"))])

person("irina_antonovna_tjuzhina",
       mention("r1:Журавкино/57-1-434/1859/birth/f14/child", "irina_antonovna_tjuzhina"),
       mention("r1:Журавкино/57-6-441/1860/death/f14/deceased", "irina_antonovna"))

person("irina_lukjanovna_tjuzhina",
       mention("r1:Журавкино/627-298-56/1880/birth/f27/mother", "irina_lukjanovna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1904/death/f41/deceased", "irina_lukjanovna_tjuzhina"))

# ai: Урождённая Шерова.
person("pelageja_aleksandrovna_tjuzhina",
       mention("r1:Журавкино/57-7-81/1903/birth/m19/godmother", "pelageja_aleksandrovna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1905/birth/f17/mother", "pelageja_aleksandrovna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1907/birth/m80/mother", "pelageja_aleksandrovna_tjuzhina"),
       mention("r1:Журавкино/57-8-87/1909/birth/f27/godmother", "pelageja_aleksandrovna_tjuzhina"),
       mention("r1:Журавкино/57-8-87/1914/birth/m72/godmother", "pelageja_aleksandrovna_tjuzhina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/828/person", "pelageja_aleksandrovna_tjuzhina"))

person("epifan_antonovich_tjuzhin",
       mention("r1:Журавкино/57-6-450/1861/birth/m20/child", "epifan_antonovich_tjuzhin"),
       mention("r1:Журавкино/627-298-56/1880/marriage/2/groom", "epifan_antonovich_tjuzhin"),
       mention("r1:Журавкино/627-298-56/1880/birth/m63/father", "epifan_antonovich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1903/marriage/14/witness2", "epifan_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1906/birth/m96/godfather", "epifan_antonovich_tjuzhin"),
       mention("r1:Журавкино/57-4-1244/1915/marriage/5/witness4", "epifan_tjuzhin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/823/person", "epifan_antonovich_tjuzhin"))

# ai: Умерла младенцем; в записи о смерти фамилия «Сандина».
person("evdokija_antonovna_tjuzhina_2",
       mention("r1:Журавкино/57-1-426/1851/birth/f6/child", "evdokija_antonovna_tjuzhina"),
       mention("r1:Журавкино/57-1-426/1851/death/f41/deceased", "evdokija_antonovna"),
       name=Name(aliases=["Сандина"]))

person("elena_nazarovna_tjuzhina",
       mention("r1:Журавкино/627-298-56/1880/birth/f27/child", "elena_nazarovna_tjuzhina"),
       mention("r1:Журавкино/627-298-56/1880/death/f17/deceased", "elena_nazarovna"))

person("evdokim_sergeevich_tjuzhin",
       mention("r1:Журавкино/57-7-81/1905/birth/m34/godfather", "evdokim_sergeevich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1905/birth/f77/father", "evdokim_sergeevich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1906/birth/m91/godfather", "evdokim_sergeevich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1906/marriage/26/witness2", "evdokim_tjuzhin"),
       mention("r1:Журавкино/57-8-87/1914/marriage/6/witness2", "evdokim_sergeevich_tjuzhin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m64/father", "evdokim_sergeevich_tjuzhin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m63/relative1", "evdokim_sergeevich_tjuzhin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/893/person", "evdokim_sergeevich_tjuzhin"))

person("ivan_epifanovich_tjuzhin",
       mention("r1:Журавкино/57-7-81/1904/birth/m30/godfather", "ivan_epifanovich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1905/birth/f17/father", "ivan_epifanovich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1907/birth/m80/father", "ivan_epifanovich_tjuzhin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/827/person", "ivan_epifanovich_tjuzhin"),
       known=[Known(Death(Date(1915, 8, 25)))])

person("nazar_antonovich_tjuzhin",
       mention("r1:Журавкино/57-1-425а/1852/birth/m37/child", "nazar_antonovich_tjuzhin"),
       mention("r1:Журавкино/627-298-56/1880/birth/f27/father", "nazar_antonovich_tjuzhin"),
       mention("r1:Журавкино/627-298-56/1880/death/f17/relative1", "nazar_antonovich_tjuzhin"),
       known=[Known(Death(before=1904))])

# ai: Дважды крестила у Якова Филипповича Чудайкина вместе с Алексеем Гаврииловичем Котаевым: 1904
# ai: (мужская № 81) и 1907 (мужская № 42) годы.
person("praskovja_kuzminichna",
       mention("r1:Журавкино/57-7-81/1904/birth/m81/godmother", "praskovja_kuzminichna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1905/birth/f77/mother", "praskovja_kuzminichna_tjuzhina"),
       mention("r1:Журавкино/57-7-81/1907/birth/m42/godmother", "praskovja_kuzminichna_tjuzhina"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m64/mother", "praskovja_kuzminichna_tjuzhina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/894/person", "praskovja_kuzminichna_tjuzhina"))

person("ivan_evdokimovich_tjuzhin",
       mention("r1:Журавкино/57-4-1244/1915/birth/m64/child", "ivan_evdokimovich_tjuzhin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m63/deceased", "ivan_evdokimovich_tjuzhin"))

person("vasilij_antonovich_tjuzhin",
       mention("r1:Журавкино/57-6-498/1866/birth/m7/child", "vasilij_antonovich_tjuzhin"))

person("evdokija_ivanovna_tjuzhina",
       mention("r1:Журавкино/57-7-81/1905/birth/f17/child", "evdokija_ivanovna_tjuzhina"),
       known=[Known(Death(after=1938))])

person("sergej_antonovich_tjuzhin",
       mention("r1:Журавкино/57-1-425а/1856/birth/m22/child", "sergej_antonovich_tjuzhin"),
       mention("r1:Журавкино/627-298-56/1880/death/m13/relative1", "sergej_antonovich_tjuzhin"))

person("pelageja_maksimovna_tjuzhina",
       mention("r1:Журавкино/627-298-56/1880/marriage/2/bride", "pelageja_maksimovna_rakina"),
       mention("r1:Журавкино/627-298-56/1880/birth/m63/mother", "pelageja_maksimovna_tjuzhina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/824/person", "pelageja_maksimovna_tjuzhina"))

person("nikolaj_epifanovich_tjuzhin",
       mention("r1:Журавкино/627-298-56/1880/birth/m63/child", "nikolaj_epifanovich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1903/death/m19/relative1", "nikolaj_epifanovich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1907/birth/f56/father", "nikolaj_epifanovich_tjuzhin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m75/father", "nikolaj_epifanovich_tjuzhin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m74/godfather", "nikolaj_epifanovich_tjuzhin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/825/person", "nikolaj_epifanovich_tjuzhin"))

person("andrej_ivanovich_tjuzhin",
       mention("r1:Журавкино/57-7-81/1907/marriage/4/groom", "andrej_ivanovich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1907/birth/m74/godfather", "andrej_ivanovich_tjuzhin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m2/father", "andrej_ivanovich_tjuzhin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/831/person", "andrej_ivanovich_tjuzhin"))

person("praskovja_antonovna_tjuzhina",
       mention("r1:Журавкино/57-6-367/1853/birth/m24/godmother", "praskovja_antonovna_tjuzhina"),
       mention("r1:Журавкино/57-1-431/1855/birth/f27/godmother", "praskovja_antonovna_tjuzhina"),
       mention("r1:Журавкино/57-6-441/1860/birth/f33/godmother", "praskovja_antonovna_tjuzhina"))

person("kuzma_erofeevich_tjuzhin",
       mention("r1:Журавкино/57-7-81/1905/birth/f26/godfather", "kuzma_erofeevich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1906/birth/f65/godfather", "kuzma_erofeevich_tjuzhin"),
       mention("r1:Журавкино/57-7-81/1907/marriage/4/witness1", "kuzma_erofeevich_tjuzhin"))

person("leontij_epifanovich_tjuzhin",
       mention("r1:Журавкино/57-8-87/1914/marriage/11/groom", "leontij_epifanovich_tjuzhin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/829/person", "leontij_epifanovich_tjuzhin"),
       mention("r1:Журавкино/card/wwii/memorial-chelovek_donesenie51780135/person", "leonid_epifanovich_tjuzhin"))

person("marija_kuzminichna_shumbasova",
       mention("r1:Журавкино/57-4-1244/1915/marriage/15/bride", "marija_kuzminichna_tjuzhina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1132/person", "marija_kuzminichna_shumbasova"))
