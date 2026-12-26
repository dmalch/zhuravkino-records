# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Baptism, Birth, Date, Known, Name, Reject, mention, person

person("anna_ignatievna_sandina",
       mention("r1:Журавкино/57-6-100/1820/marriage/9/witness4", "anna_ignatievna"),
       mention("r1:Журавкино/57-6-118/1826/marriage/7/witness4", "anna_ignatievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member3", "anna"),
       mention("r1:Журавкино/57-1-406/1840/death/f1/deceased", "anna_ignatievna_sandina"))

person("aleksandr_fedotovich_sandin",
       mention("r1:Журавкино/350-2-1074/1762/household/32/member5", "aleksandr_fedotovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/f14/father", "aleksandr_alekseevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m7/godfather", "aleksandr_alekseevich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m5/father", "aleksandr_alekseevich"),
       mention("r1:Журавкино/12-1-229/1795/household/33/member3", "aleksandr_fedotovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member1", "aleksandr_fedotovich"),
       mention("r1:Журавкино/57-1-406/1840/death/m5/deceased", "aleksandr_alekseevich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member1", "aleksandr_fedotovich"),
       name=Name(patronymic="Федотович", aliases=["Алексеевич"]))

person("mihail_prokopievich_sandin",
       mention("r1:Журавкино/57-6-65/1808/birth/m16/child", "mihail_prokopievich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m54/father", "mihail_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-402/1831/birth/m29/father", "mihail_prokopievich_sandin"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member17", "mihail_prokopievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member19", "mihail_prokopievich"),
       name=Name(aliases=["Прокофьевич"]))

person("jakov_mihajlovich_sandin",
       mention("r1:Журавкино/57-6-124/1827/birth/m54/child", "jakov_mihajlovich_sandin"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member18", "jakov_mihajlovich"),
       mention("r1:Журавкино/?-?-?/1848/birth/m3/father", "jakov_mihajlovich_sandin"),
       mention("r1:Журавкино/57-1-425а/1850/birth/f30/father", "jakov_mihajlovich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member11", "jakov_mihajlovich"),
       mention("r1:Журавкино/57-6-367/1853/birth/m11/father", "jakov_mihajlovich_sandin"),
       mention("r1:Журавкино/57-6-378/1854/death/m4/relative1", "jakov_mihajlovich_sandin"),
       mention("r1:Журавкино/57-1-431/1855/birth/f19/father", "jakov_mihajlovich_sandin"),
       mention("r1:Журавкино/57-6-397/1856/death/f14/relative1", "jakov_mihajlovich_sandin"),
       mention("r1:Журавкино/57-6-407/1857/birth/m_1/father", "jakov_mihajlovich_sandin"),
       mention("r1:Журавкино/57-6-498/1866/birth/m32/father", "jakov_mihajlovich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/death/m81/deceased", "jakov_mihajlovich_sandin"))

person("matvej_mihajlovich_sandin",
       mention("r1:Журавкино/57-1-402/1831/birth/m29/child", "matvej_mihajlovich_sandin"),
       mention("r1:Журавкино/57-6-304/1847/birth/m13/godfather", "matvej_mihajlovich_sandin"),
       mention("r1:Журавкино/57-1-423/1849/birth/m30/godfather", "matvej_mihajlovich_sandin"))

person("kuzma_fedotovich_sandin",
       mention("r1:Журавкино/12-1-229/1795/household/33/member5", "kuzma_fedotovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member18", "kuzma_fedotovich"),
       mention("r1:Журавкино/57-1-406/1840/death/m7/deceased", "kuzma_alekseevich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member1", "kuzma_fedotovich"),
       name=Name(patronymic="Федотович", aliases=["Алексеевич"]))

person("melanija_iudichna_sandina",
       mention("r1:Журавкино/57-6-114/1824/birth/f9/godmother", "melanija_iudichna"),
       mention("r1:Журавкино/57-6-124/1827/birth/m54/mother", "melanija_sandina"),
       mention("r1:Журавкино/57-1-400/1828/birth/f19/godmother", "melanija_iudichna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m29/mother", "melanija_iudichna_sandina"),
       mention("r1:Журавкино/57-1-405/1839/birth/m21/mother", "melanija_iudichna_sandina"),
       mention("r1:Журавкино/57-1-405/1839/death/m15/relative1", "melanija_iudichna_sandina"),
       mention("r1:Журавкино/57-6-407/1857/birth/m_1/godmother", "melanija_iudichna_sandina"))

person("prokopij_trofimovich_sandin",
       mention("r1:Журавкино/57-1-416/1846/birth/m15/child", "prokopij_trofimovich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member6", "prokopij_trofimovich"),
       mention("r1:Журавкино/57-6-498/1866/birth/m2/godfather", "prokopij_trofimovich_sandin"),
       mention("r1:Журавкино/57-6-498/1866/birth/f17/godfather", "prokopij_trofimovich_sandin"),
       mention("r1:Журавкино/57-6-498/1866/marriage/18/witness3", "prokopij_trofimovich_sandin"),
       mention("r1:Журавкино/627-298-56/1880/marriage/2/witness2", "prokopij_trofimovich_sandin"))

person("fekla_trofimovna_sandina",
       mention("r1:Журавкино/57-1-423/1849/birth/f32/child", "fekla_trofimovna_sandina"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member15", "fekla_trofimovna"))

person("iosif_perfilovich_sandin",
       mention("r1:Журавкино/57-6-225/1841/birth/m25/child", "iosif_perfilovich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member10", "iosif_perfilovich"),
       mention("r1:Журавкино/57-1-425а/1850/death/m37/deceased", "iosif_perfilovich_sandin"))

person("ivan_trofimovich_sandin",
       mention("r1:Журавкино/57-6-245/1843/birth/m32/child", "ivan_trofimovich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member5", "ivan_trofimovich"),
       mention("r1:Журавкино/627-298-56/1880/death/f15/relative1", "ivan_trofimovich_sandin"),
       mention("r1:Журавкино/627-298-56/1880/death/m24/relative1", "ivan_trofimovich_sandin"))

person("jakov_perfilovich_sandin",
       mention("r1:Журавкино/57-6-172/1837/birth/m28/child", "jakov_perfilovich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member9", "jakov_perfilovich"),
       mention("r1:Журавкино/57-6-397/1856/marriage/20/groom", "jakov_perfilovich_sandin"),
       mention("r1:Журавкино/57-6-407/1857/birth/m38/father", "jakov_perfilovich_sandin"),
       mention("r1:Журавкино/57-6-450/1861/birth/f20/father", "jakov_perfilovich_sandin"))

person("marija_galaktionovna_sandina",
       mention("r1:Журавкино/57-1-406/1840/marriage/8/bride", "marija_galaktionovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m32/mother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/57-6-245/1843/birth/m32/mother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/57-1-416/1846/birth/m15/mother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/57-1-416/1846/birth/m27/godmother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/57-1-423/1849/birth/m24/mother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/57-1-423/1849/birth/f32/mother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member14", "marija_galaktionovna"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f9/mother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/57-1-431/1855/birth/f10/mother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/57-6-407/1857/birth/f3/mother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/57-6-450/1861/birth/f22/mother", "marija_galaktionovna_sandina"),
       mention("r1:Журавкино/57-6-498/1866/birth/m32/godmother", "marija_galaktionovna_sandina"),
       name=Name(aliases=["Марфа"]),
       known=[Known(Name(surname="Сандина"), Birth(Date(1822, 8, 3), place="Промзино"), Baptism(Date(1822, 8, 4), place="Вадовские Селищи"))])

person("nikita_prokopievich_sandin",
       mention("r1:Журавкино/57-1-395/1817/birth/f3/father", "nikita_prokopievich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m2/godfather", "nikita_prokopievich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f2/father", "nikita_prokopievich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f34/father", "nikita_prokopievich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m26/father", "nikita_prokopievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member4", "nikita_prokopievich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/8/relative1", "nikita_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-423/1849/marriage/8/witness1", "nikita_prokopievich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member3", "nikita_prokopievich"),
       mention("r1:Журавкино/57-1-434/1859/death/m3/deceased", "nikita_prokopievich_sandin"),
       name=Name(aliases=["Прокофьевич"]))

person("nikifor_egorovich_sandin",
       mention("r1:Журавкино/57-6-225/1841/birth/m6/child", "nikifor_egorovich_sandin"),
       mention("r1:Журавкино/57-6-245/1843/death/m14/deceased", "nikifor_egorovich_sandin"),
       name=Name(aliases=["Тюжин"]))

person("petr_antonovich_sandin",
       mention("r1:Журавкино/57-6-304/1847/birth/m18/child", "petr_antonovich_sandin"),
       mention("r1:Журавкино/57-6-304/1847/death/m42/deceased", "petr_antonovich_sandin"),
       name=Name(aliases=["Тюжин"]))

person("stepan_fedorovich_sandin",
       mention("r1:Журавкино/57-7-81/1907/birth/m34/father", "stepan_fedorovich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/f21/father", "stepan_fedorovich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/marriage/23/witness3", "stepan_fedorovich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m34/father", "stepan_fedorovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m45/relative1", "stepan_fedorovich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/653/person", "stepan_fedorovich_sandin"))

person("evdokija_grigorevna_sandina",
       mention("r1:Журавкино/57-6-397/1856/marriage/20/bride", "evdokija_grigorevna"),
       mention("r1:Журавкино/57-6-407/1857/birth/m38/mother", "evdokija_grigorevna_sandina"),
       mention("r1:Журавкино/57-6-450/1861/birth/f20/mother", "evdokija_grigorevna_sandina"))

person("pavel_jakovlevich_sandin",
       mention("r1:Журавкино/?-?-?/1848/birth/m3/child", "pavel_jakovlevich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member12", "pavel_jakovlevich"))

person("pelageja_efimovna_sandina",
       mention("r1:Журавкино/57-6-168/1836/birth/m15/mother", "pelageja_efimovna_sandina"),
       mention("r1:Журавкино/57-6-172/1837/birth/m28/mother", "pelageja_efimovna_sandina"),
       mention("r1:Журавкино/57-6-181/1838/marriage/6/witness4", "pelageja_efimovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m14/mother", "pelageja_efimovna_sandina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m25/mother", "pelageja_efimovna_sandina"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member16", "pelageja_efimovna"))

person("perfil_prokofievich_sandin",
       mention("r1:Журавкино/12-1-1385/1834/household/88/member19", "perfil_prokopievich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m15/father", "perfil_prokopievich_sandin"),
       mention("r1:Журавкино/57-6-172/1837/birth/m28/father", "perfil_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m14/father", "perfil_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/3/witness4", "perfil_prokopievich_sandin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m25/father", "perfil_prokofevich_sandin"),
       mention("r1:Журавкино/57-6-304/1847/death/m31/relative1", "perfil_prokopievich_sandin"),
       mention("r1:Журавкино/57-1-423/1849/death/m14/relative1", "perfil_prokopievich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member7", "perfil_prokopievich"),
       mention("r1:Журавкино/57-1-425а/1850/death/m37/relative1", "perfil_prokopievich_sandin"),
       mention("r1:Журавкино/57-6-378/1854/marriage/8/relative1", "perfil_prokopievich_sandin"),
       name=Name(aliases=["Прокофьевич"]))

person("trofim_nikitich_sandin",
       mention("r1:Журавкино/12-1-1385/1834/household/88/member9", "trofim_nikitich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f15/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/8/groom", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/12/witness3", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m32/father", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-1-409/1842/death/m23/relative1", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-245/1843/birth/m26/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-245/1843/birth/m32/father", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-1-413/1845/birth/f23/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-1-416/1846/birth/m15/father", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/?-?-?/1848/birth/f15/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/?-?-?/1848/marriage/11/witness4", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-1-423/1849/birth/m24/father", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-1-423/1849/birth/f32/father", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member4", "trofim_nikitich"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f9/father", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-367/1853/birth/m4/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-367/1853/birth/f7/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-367/1853/birth/m31/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-378/1854/birth/m12/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-1-431/1855/birth/f10/father", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-407/1857/birth/f3/father", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-422/1858/birth/m9/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-422/1858/birth/m15/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-450/1861/birth/f10/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-450/1861/birth/f22/father", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-468/1863/birth/m1/godfather", "trofim_nikitich_sandin"),
       mention("r1:Журавкино/57-6-498/1866/birth/m11/godfather", "trofim_nikitich_sandin"))

person("vasilisa_jakovlevna_sandina",
       mention("r1:Журавкино/57-1-425а/1850/birth/f30/child", "vassa_jakovlevna_sandina"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member18", "vasilisa_jakovlevna"))

# ai: Урождённая Сандина, жена Фёдора Матвеевича Чудайкина: «Сандина» в 1852 году и «солдатка Марья
# ai: Прокопьева Чудайкина» в 1857-м. Мужа в ревизии 1850 года (двор 59) уже нет.
person("marja_prokopievna_sandina",
       mention("r1:Журавкино/57-1-395/1817/birth/f15/godmother", "marija_prokopievna"),
       mention("r1:Журавкино/57-1-397/1823/birth/f2/godmother", "marija_prokopievna"),
       mention("r1:Журавкино/57-1-397/1823/birth/f5~апр/godmother", "marija_prokopievna"),
       mention("r1:Журавкино/57-6-114/1824/marriage/1/bride", "marija_prokopievna"),
       mention("r1:Журавкино/57-6-134/1830/birth/m2/godmother", "marija_prokopievna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m29/godmother", "marija_prokopievna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m14/godmother", "marija_prokopievna"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f9/godmother", "marija_prokopievna_sandina"),
       mention("r1:Журавкино/57-6-407/1857/birth/f3/godmother", "marija_prokopievna"),
       known=[Known(Name(maiden="Сандина"))])

person("fedor_perfilovich_sandin",
       mention("r1:Журавкино/57-6-168/1836/birth/m15/child", "fedor_perfilovich_sandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member8", "fedor_perfilovich"),
       mention("r1:Журавкино/57-6-378/1854/marriage/8/groom", "fedor_perfilovich_sandin"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m4/father", "fedor_perfilovich_sandin"),
       mention("r1:Журавкино/57-6-422/1858/birth/f18/father", "fedor_perfilovich_sandin"),
       mention("r1:Журавкино/57-1-434/1859/death/f1/relative1", "fedor_perfilovich_sandin"),
       mention("r1:Журавкино/57-6-450/1861/death/m15/relative1", "fedor_perfilovich_sandin"))

person("anastasija_karpovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f22/child", "anastasija_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member18", "anastasija_karpovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member10", "anastasija_karpovna"),
       mention("r1:Журавкино/57-6-378/1854/marriage/8/bride", "anastasija_karpovna_nikulkina"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m4/mother", "anastasija_karpovna_sandina"),
       mention("r1:Журавкино/57-6-422/1858/birth/f18/mother", "anastasija_karpovna_sandina"),
       reject=[Reject(Name(patronymic="Федоровна"))])

person("petr_jakovlevich_sandin",
       mention("r1:Журавкино/57-6-407/1857/birth/m38/child", "petr_jakovlevich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/birth/f46/godfather", "petr_jakovlevich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/birth/m92/godfather", "petr_jakovlevich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/marriage/29/witness1", "petr_jakovlevich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/marriage/6/witness1", "petr_jakovlevich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m5/godfather", "petr_jakovlevich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f35/godfather", "petr_jakovlevich_sandin"))

person("demid_perfilovich_sandin",
       mention("r1:Журавкино/57-1-405/1839/birth/m14/child", "demid_perfilovich_sandin"),
       mention("r1:Журавкино/57-6-304/1847/death/m31/deceased", "demid_perfilovich_sandin"))

person("ksenija_semenovna_sandina",
       mention("r1:Журавкино/57-1-406/1840/birth/f3/child", "ksenija_semenovna_sandina"),
       mention("r1:Журавкино/57-1-406/1840/death/f13/deceased", "ksenija_semenovna"))

person("matvej_stepanovich_sandin",
       mention("r1:Журавкино/57-8-87/1914/birth/m34/child", "matvej_stepanovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m45/deceased", "matvej_stepanovich_sandin"))

person("vasilij_grigorevich_sandin",
       mention("r1:Журавкино/57-7-81/1907/birth/m130/godfather", "vasilij_grigorevich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/f22/father", "vasilij_grigorevich_sandin"),
       mention("r1:Журавкино/57-8-87/1911/birth/m32/father", "vasilij_grigorevich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m28/godfather", "vasilij_grigorevich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/644/person", "vasilij_grigorevich_sandin"))

person("filipp_grigorevich_sandin",
       mention("r1:Журавкино/57-8-87/1914/birth/m106/godfather", "filipp_grigorevich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/marriage/2/groom", "filipp_grigorevich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/684/person", "filipp_grigorevich_sandin"))

person("elena_fedorovna_sandina",
       mention("r1:Журавкино/57-6-422/1858/birth/f18/child", "elena_fedorovna_sandina"),
       mention("r1:Журавкино/57-1-434/1859/death/f1/deceased", "elena_fedorovna"))

# ai: Брат Филиппа, поручитель на его свадьбе 12.01.1915.
person("ivan_grigorevich_sandin",
       mention("r1:Журавкино/57-7-81/1907/birth/f17/father", "ivan_grigorevich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/f59/father", "ivan_grigorevich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/death/f49/relative1", "ivan_grigorevich_sandin"),
       mention("r1:Журавкино/57-8-87/1911/birth/m66/father", "ivan_grigorevich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m12/godfather", "ivan_grigorevich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/marriage/2/witness2", "ivan_grigorevich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f100/father", "ivan_grigorevich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/686/person", "ivan_grigorevich_sandin"))

# ai: Урождённая Косова; брат, Семён Антонович Косов, крестил её детей.
person("sofja_antonovna",
       mention("r1:Журавкино/57-7-81/1907/birth/f17/mother", "sofja_antonovna_sandina"),
       mention("r1:Журавкино/57-7-81/1907/birth/f43/godmother", "sofja_antonovna_sandina"),
       mention("r1:Журавкино/57-8-87/1909/birth/f59/mother", "sofja_antonovna_sandina"),
       mention("r1:Журавкино/57-8-87/1911/birth/m66/mother", "sofja_antonovna_sandina"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f100/mother", "sofja_antonovna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/687/person", "sofja_antonovna_sandina"))

person("darja_ivanovna_sandina",
       mention("r1:Журавкино/57-7-81/1907/birth/f17/child", "darja_ivanovna_sandina"),
       mention("r1:Журавкино/57-8-87/1909/death/f49/deceased", "darja_ivanovna"))

person("elena_grigorevna_sandina",
       mention("r1:Журавкино/57-8-87/1909/birth/f38/child", "elena_grigorevna_sandina"),
       mention("r1:Журавкино/57-8-87/1909/death/f33/deceased", "elena_grigorevna"))

# ai: Урождённая Семашева, жена Степана Фёдоровича Сандина; брат, Степан Тимофеевич Семашев, крестил
# ai: её детей. Марфа Тимофеевна, мать в 1880 году (мужская № 34), — жена Феодота Зверева.
person("marfa_timofeevna_sandina",
       mention("r1:Журавкино/57-7-81/1907/birth/m34/mother", "marfa_timofeevna_sandina"),
       mention("r1:Журавкино/57-8-87/1909/birth/f21/mother", "marfa_timofeevna_sandina"),
       mention("r1:Журавкино/57-8-87/1914/birth/m34/mother", "marfa_timofeevna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/654/person", "marfa_timofeevna_sandina"))

# ai: Урождённая Сенькина. Крёстный у её детей в 1905, 1909 и 1911 годах — Никита Гордеевич Сенькин,
# ai: по отчеству брат.
person("evdokija_gordeevna_sandina",
       mention("r1:Журавкино/57-8-87/1909/birth/f22/mother", "evdokija_gordeevna_sandina"),
       mention("r1:Журавкино/57-8-87/1911/birth/m32/mother", "evdokija_gordeevna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/645/person", "evdokija_gordeevna_sandina"))

person("stepan_jakovlevich_sandin",
       mention("r1:Журавкино/57-6-367/1853/birth/m11/child", "stepan_jakovlevich_sandin"),
       mention("r1:Журавкино/57-6-378/1854/death/m4/deceased", "stepan_jakovlevich_sandin"))

person("grigorij_fedorovich_sandin",
       mention("r1:Журавкино/57-1-425а/1856/birth/m4/child", "grigorij_fedorovich_sandin"),
       mention("r1:Журавкино/627-298-56/1880/marriage/6/witness3", "grigorij_fedorovich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/marriage/9/witness2", "grigorij_fedorovich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/f38/father", "grigorij_fedorovich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/death/f33/relative1", "grigorij_fedorovich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/682/person", "grigorij_fedorovich_sandin"))

person("mihail_mihajlovich_sandin",
       mention("r1:Журавкино/57-7-81/1907/marriage/9/groom", "mihail_mihajlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m43/godfather", "mihail_mihajlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/f96/godfather", "mihail_mihajlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m22/father", "mihail_mihajlovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f18/godfather", "mihail_mihajlovich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/657/person", "mihail_mihajlovich_sandin"))

person("ivan_prohorovich_sandin",
       mention("r1:Журавкино/57-4-1244/1915/birth/m60/child", "ivan_prohorovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m48/deceased", "ivan_prohorovich_sandin"))

# ai: Сын Трофима и Марии, родился и умер в 1842 году, прожил 22 дня.
person("potap_trofimovich_sandin",
       mention("r1:Журавкино/57-1-409/1842/birth/m32/child", "potap_trofimovich_sandin"),
       mention("r1:Журавкино/57-1-409/1842/death/m23/deceased", "potap_trofimovich_sandin"))

person("evdokija_ivanovna_chudajkina",
       mention("r1:Журавкино/57-7-81/1907/marriage/9/bride", "evdokija_ivanovna_chudajkina"),
       mention("r1:Журавкино/57-7-81/1907/birth/m62/godmother", "evdokija_ivanovna_sandina"),
       mention("r1:Журавкино/57-8-87/1914/birth/m22/mother", "evdokija_ivanovna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/658/person", "evdokija_ivanovna_sandina"))

person("vasilij_pavlovich_sandin",
       mention("r1:Журавкино/57-7-81/1907/birth/f100/father", "vasilij_pavlovich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/birth/f101/father", "vasilij_pavlovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m39/godfather", "vasilij_pavlovich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/794/person", "vasilij_pavlovich_sandin"))

person("karp_jakovlevich_sandin",
       mention("r1:Журавкино/627-298-56/1880/marriage/20/groom", "karp_jakovlevich_sandin"),
       mention("r1:Журавкино/57-7-81/1905/marriage/5/witness1", "karp_jakovlevich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/marriage/4/witness2", "karp_jakovlevich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/birth/m89/godfather", "karp_jakovlevich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m17/godfather", "karp_jakovlevich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m22/deceased", "karp_jakovlevich_sandin"))

person("agafja_pankratievna_sandina",
       mention("r1:Журавкино/57-8-87/1909/marriage/11/bride", "agafja_pankratievna_suraeva"),
       mention("r1:Журавкино/57-8-87/1909/birth/f28/godmother", "agafja_pankratievna_sandina"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m60/mother", "evdokija_pankratievna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/792/person", "agafja_pankratievna_sandina"))

person("akilina_fedorovna_sandina",
       mention("r1:Журавкино/57-8-87/1914/marriage/2/bride", "akilina_fedorovna_sherova"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m88/mother", "akilina_fedorovna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/797/person", "akilina_fedorovna_sandina"))

person("aleksandra_aggeevna_sandina",
       mention("r1:Журавкино/57-7-81/1907/birth/f82/godmother", "aleksandra_aggeevna_sandina"),
       mention("r1:Журавкино/57-8-87/1911/birth/m69/mother", "aleksandra_aggeevna_sandina"),
       mention("r1:Журавкино/57-8-87/1914/birth/m122/mother", "aleksandra_aggeevna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/801/person", "aleksandra_sandina"))

person("isidor_prokopievich_sandin",
       mention("r1:Журавкино/57-8-87/1909/birth/f83/father", "isidor_prokopievich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/marriage/25/witness3", "isidor_prokopievich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m80/father", "isidor_prokopievich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/721/person", "isidor_prokopievich_sandin"))

person("praskovja_efimovna_sandina",
       mention("r1:Журавкино/57-8-87/1909/birth/f83/mother", "praskovja_efimovna_sandina"),
       mention("r1:Журавкино/57-8-87/1914/birth/m80/mother", "praskovja_efimovna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/722/person", "praskovja_efimovna_sandina"))

person("praskovja_ivanovna_sandina",
       mention("r1:Журавкино/57-7-81/1907/birth/f100/mother", "praskovja_ivanovna_sandina"),
       mention("r1:Журавкино/57-7-81/1907/birth/f101/mother", "praskovja_ivanovna_sandina"),
       mention("r1:Журавкино/57-8-87/1909/birth/m64/godmother", "praskovja_ivanovna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/795/person", "praskovja_ivanovna_sandina"))

person("prohor_ivanovich_sandin",
       mention("r1:Журавкино/57-8-87/1909/marriage/11/groom", "prohor_ivanovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m60/father", "prohor_ivanovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m48/relative1", "prohor_ivanovich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/791/person", "prohor_ivanovich_sandin"))

person("sergej_vasilevich_sandin",
       mention("r1:Журавкино/57-7-81/1907/birth/m120/godfather", "sergej_vasilevich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/marriage/2/groom", "sergej_vasilevich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m134/godfather", "sergej_vasilevich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m88/father", "sergej_vasilevich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/796/person", "sergej_vasilevich_sandin"))

person("sofron_pavlovich_sandin",
       mention("r1:Журавкино/57-8-87/1911/birth/m69/father", "sofron_pavlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m87/godfather", "sofron_pavlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m122/father", "sofron_pavlovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m36/relative1", "sofron_pavlovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m74/godfather", "sofron_pavlovich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/800/person", "sofron_pavlovich_sandin"))

person("tatjana_grigorevna_sandina",
       mention("r1:Журавкино/57-8-87/1909/birth/f22/godmother", "tatjana_grigorevna_sandina"),
       mention("r1:Журавкино/57-8-87/1909/marriage/31/bride", "tatjana_grigorevna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/66/person", "tatjana_grigorevna_abmashkina"))

# ai: Крестила в 1842 году (мужская № 32) Потапа, сына Трофима Никитича Сандина, по отчеству —
# ai: брата. Её тёзка тех же лет — Евдокия Никитична Цыбина, урождённая Тишкина, венчанная в 1841
# ai: году (№ 3) с Платоном Савельевичем Цыбиным.
person("evdokija_nikitichna_sandina",
       mention("r1:Журавкино/57-1-405/1839/birth/m14/godmother", "evdokija_nikitichna_sandina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m6/godmother", "evdokija_nikitichna_sandina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m32/godmother", "evdokija_nikitichna_sandina"),
       mention("r1:Журавкино/57-6-245/1843/birth/m14/godmother", "evdokija_nikitichna_sandina"),
       mention("r1:Журавкино/57-6-245/1843/birth/m32/godmother", "evdokija_nikitichna_sandina"))

person("fedor_karpovich_sandin",
       mention("r1:Журавкино/57-8-87/1914/birth/f23/godfather", "fedor_karpovich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/birth/f87/godfather", "fedor_karpovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m58/godfather", "fedor_karpovich_sandin"))

person("evdokija_iosifovna_sandina",
       mention("r1:Журавкино/57-8-87/1909/birth/m27/godmother", "evdokija_iosifovna_sandina"),
       mention("r1:Журавкино/57-8-87/1909/birth/f83/godmother", "evdokija_iosifovna_sandina"))

person("fedor_pavlovich_sandin",
       mention("r1:Журавкино/57-7-81/1907/death/f36/relative1", "fedor_pavlovich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/birth/m116/godfather", "fedor_pavlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m41/godfather", "fedor_pavlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/marriage/2/witness1", "fedor_pavlovich_sandin"))

person("ivan_ivanovich_sandin",
       mention("r1:Журавкино/57-7-81/1903/marriage/9/witness1", "ivan_ivanovich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/marriage/17/witness2", "ivan_ivanovich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/birth/f29/father", "ivan_ivanovich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/birth/m135/godfather", "ivan_ivanovich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m57/godfather", "ivan_ivanovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/marriage/7/witness2", "ivan_ivanovich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/789/person", "ivan_ivanovich_sandin"))

person("matrona_semenovna_sandina",
       mention("r1:Журавкино/57-6-304/1847/birth/m18/godmother", "matrona_semenovna_sandina"),
       mention("r1:Журавкино/?-?-?/1848/birth/f35/godmother", "matrona_semenovna_sandina"))

person("vassa_nikitichna_sandina",
       mention("r1:Журавкино/57-1-416/1846/birth/m15/godmother", "vassa_nikitichna_sandina"),
       mention("r1:Журавкино/?-?-?/1848/birth/m3/godmother", "vassa_nikitichna_sandina"))

# ai: Егор и Георгий в разных записях; жена Фёкла Марковна, рядом с ней он стоит в списке
# ai: избирателей 1917 года (№ 798 и 799).
person("georgij_pavlovich_sandin",
       mention("r1:Журавкино/57-7-81/1907/death/f38/relative1", "egor_pavlovich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/birth/f44/godfather", "georgij_pavlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m59/godfather", "egor_pavlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/marriage/2/witness2", "georgij_pavlovich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m133/father", "georgij_pavlovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m35/relative1", "egor_pavlovich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/798/person", "egor_pavlovich_sandin"))

# ai: Родился 20.12.1914 (мужская № 133), умер 17.07.1915 (мужская № 35), «8 месяцев».
person("petr_georgievich_sandin",
       mention("r1:Журавкино/57-8-87/1914/birth/m133/child", "petr_georgievich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m35/deceased", "petr_egorovich_sandin"),
       name=Name(aliases=["Егорович"]))

person("iosif_prokopievich_sandin",
       mention("r1:Журавкино/57-7-81/1903/marriage/9/witness3", "iosif_prokopievich_sandin"),
       mention("r1:Журавкино/57-7-81/1907/marriage/17/witness1", "iosif_prokopievich_sandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/f33/father", "iosif_prokopievich_sandin"),
       mention("r1:Журавкино/57-8-87/1914/marriage/8/witness3", "iosif_prokopievich_sandin"))

# ai: Незаконнорождённый сын солдатки Мелании Иудовны Сандиной: родился 27.09.1839 (мужская № 21),
# ai: умер 19.10.1839 (мужская № 15), «3 недели».
person("petr_melanievich_sandin",
       mention("r1:Журавкино/57-1-405/1839/birth/m21/child", "petr_sandin"),
       mention("r1:Журавкино/57-1-405/1839/death/m15/deceased", "petr_sandin"))

# ai: Сын Софрона Павловича: родился 1.11.1914, умер 18.07.1915, «8 месяцев».
person("kuzma_sofronovich_sandin",
       mention("r1:Журавкино/57-8-87/1914/birth/m122/child", "kuzma_sofronovich_sandin"),
       mention("r1:Журавкино/57-4-1244/1915/death/m36/deceased", "kuzma_sofronovich_sandin"))

person("darja_ivanovna_sandina_2",
       mention("r1:Журавкино/57-8-87/1909/birth/f38/mother", "darja_ivanovna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/683/person", "darja_ivanovna_sandina"))

person("efrosinija_matveevna_sandina",
       mention("r1:Журавкино/57-7-81/1907/birth/f29/mother", "efrosinija_matveevna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/790/person", "efrosinija_matveevna_sandina"))

person("fekla_markovna_sandina",
       mention("r1:Журавкино/57-8-87/1914/birth/m133/mother", "fekla_markovna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/799/person", "fekla_markovna_sandina"))

person("feodosija_ivanovna_sandina",
       mention("r1:Журавкино/57-8-87/1909/birth/m27/mother", "feodosija_ivanovna_sandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/725/person", "feodosija_ivanovna_sandina"))

person("georgij_prokopievich_sandin",
       mention("r1:Журавкино/57-8-87/1909/birth/m27/father", "georgij_prokopievich_sandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/724/person", "georgij_prokopievich_sandin"))
