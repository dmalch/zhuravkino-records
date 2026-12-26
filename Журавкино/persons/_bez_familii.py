# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Baptism, Birth, Burial, CauseOfDeath, Date, Death, Known, Name, Occupation, Reject, Residence, implied, mention, person

# ai: Крестьянин села Каргашина, отец невесты в венчании 1849 года (№ 8). Отчество в метрике
# ai: написано «Филатов», то есть Феофилактович; «Филиппович» — по родословной другого
# ai: исследователя.
person("kirill_filippovich_kargashino",
       mention("r1:Журавкино/57-1-423/1849/marriage/8/relative1", "kirill_feofilaktovich"),
       name=Name(patronymic="Филиппович", aliases=["Феофилактович"]))

# ai: Родился 21.03.1842 (мужская № 14), умер 18.08.1842 (мужская № 12), «полгода».
person("ilarion_stepanovich_artemov",
       mention("r1:Журавкино/57-1-409/1842/birth/m14/child", "ilarion_stepanovich"),
       mention("r1:Журавкино/57-1-409/1842/death/m12/deceased", "ilarion_stepanovich"))

# ai: Из Пичевки, дочь Михаила Трофимова, невеста 18 лет; в ревизии 1850 года жена Петра, двор 101.
person("ekaterina_mihajlovna_mitkova",
       mention("r1:Журавкино/57-1-409/1842/marriage/1/bride", "ekaterina_mihajlovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/101/member6", "ekaterina_mihajlovna"))

# ai: Жена Платона Петровича: венчание 1842 года (№ 4) и ревизия 1850-го (двор 95). Её тёзка, жена
# ai: Ивана Гавриловича, рожала в 1904–1915 годах.
person("agafja_timofeevna_leksjutkina",
       mention("r1:Журавкино/57-1-409/1842/marriage/4/bride", "agafja_timofeevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/95/member10", "agafja_timofeevna"))

# ai: В записях «Лука» и «Лукерья»: родилась 13.12.1816 (женская № 17), умерла от оспы 23.01.1821
# ai: (женская № 4), 4 лет. Отец назван «Моисей Григорьев» и «Моисей Иванов»; это Моисей Баландин: у
# ai: второго Моисея Ивановича дочь родилась через одиннадцать месяцев после Гликерии.
person("glikerija_moiseevna_balandina",
       mention("r1:Журавкино/57-6-90/1816/birth/f17/child", "glikerija_moiseevna"),
       mention("r1:Журавкино/57-6-102/1821/death/f4/deceased", "glikerija_moiseevna"))

# ai: Жена Савелия Феоктистовича, родилась около 1824 года: ревизия 1850 года (двор 50, «Авдотья
# ai: Михайлова», 26 лет) и рождение дочери Ольги (1855, женская № 21). Её тёзка, дочь Михаила
# ai: Семёновича, в 1850 году ещё не замужем и живёт у отца.
person("evdokija_mihajlovna_artemova_2",
       mention("r1:Журавкино/12-1-1767/1850/household/50/member9", "evdokija_mihajlovna"),
       mention("r1:Журавкино/57-1-431/1855/birth/f21/mother", "evdokija_mihajlovna"))

person("anna_gavriilovna_rs54_1795",
       mention("r1:Журавкино/12-1-229/1795/household/54/member6", "anna_gavriilovna"))

person("fevronija_fedorovna_rs25_1795",
       mention("r1:Журавкино/12-1-229/1795/household/25/member2", "fevronija_fedorovna"))

person("tatjana_alekseevna_rs66_1850",
       mention("r1:Журавкино/12-1-1767/1850/household/66/member8", "tatjana_alekseevna"),
       known=[Known(Name(surname="Казяева"))])

person("varvara_evsevievna_rs85_1850",
       mention("r1:Журавкино/12-1-1767/1850/household/85/member13", "varvara_evsevievna"),
       known=[Known(Name(surname="Кулькова"))])

person("praskovja_grigorevna_rs38_1850",
       mention("r1:Журавкино/12-1-1767/1850/household/38/member13", "praskovja_grigorevna"))

person("praskovja_semenovna_rs96_1850",
       mention("r1:Журавкино/12-1-1767/1850/household/96/member11", "praskovja_semenovna"))

person("akilina_kallinikovna_rs17_1834",
       mention("r1:Журавкино/12-1-1385/1834/household/17/member17", "akilina_kallinikovna"))

person("efrosinija_ignatievna_rs36_1834",
       mention("r1:Журавкино/12-1-1385/1834/household/36/member7", "efrosinija_ignatievna"),
       known=[Known(Death(Date(1849, 11, 21, range='after')))])

person("evgenija_fedorovna_rs2_1834",
       mention("r1:Журавкино/12-1-1385/1834/household/2/member7", "evgenija_fedorovna"),
       known=[Known(Death(Date(1850, 2, 3, range='after')))])

# ai: Дочь Ивана Егоровича, 7 лет в ревизии 1834 года (двор 91), и жена Феодула Дмитриевича, 23 лет
# ai: в ревизии 1850-го (двор 48).
person("praskovja_ivanovna_1827",
       mention("r1:Журавкино/12-1-1385/1834/household/91/member12", "praskovja_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member6", "praskovja_ivanovna"),
       known=[Known(Death(Date(1860, 3, 5, range='after')))])

person("marfa_ivanovna_rs104_1850",
       mention("r1:Журавкино/12-1-1767/1850/household/104/member12", "marfa_ivanovna"),
       known=[Known(Name(surname="Кичкарова"), Death(Date(1866, 11, 21, range='after')))],
       fixed=[Residence("Каргашино")])

person("_1795_00_00_evdokija_konstantinovna_rs_2_41_family_member",
       mention("r1:Журавкино/12-1-229/1795/household/2/member41", "evdokija_konstantinovna"),
       known=[Known(Death(after=1850))],
       fixed=[Residence("Крюковка")])

# ai: Отец невесты, Марии Галактионовны из Промзина, в венчании 1840 года (№ 8).
person("galaktion_petrovich_bride_relative_1840",
       mention("r1:Журавкино/57-1-406/1840/marriage/8/relative2", "galaktion_petrovich"),
       known=[Known(Birth(Date(1787)))])

person("melanija_m7_1835",
       mention("r1:Журавкино/57-1-404/1835/marriage/7/witness3", "melanija"))

person("terentij_fokich_b15_1858",
       mention("r1:Журавкино/57-6-422/1858/birth/m15/father", "terentij_fokich"))

person("akilina_konstantinovna",
       mention("r1:Авдалово/627-298-17/1784/birth/f10/child", "akilina_konstantinovna"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member39", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-1-389а/1804/birth/f2/godmother", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-6-63/1806/marriage/4/bride", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-6-96/1818/birth/f3/godmother", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-6-100/1820/birth/f8/godmother", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-6-100/1820/marriage/8/witness4", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/4/witness4", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-1-397/1823/marriage/5/bride", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f27/godmother", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-6-124/1827/marriage/11/witness4", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/14/witness4", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f7/godmother", "akilina_konstantinovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/55/member2", "akilina_konstantinovna"))

person("akilina_konstantinovna_2",
       mention("r1:Авдалово/627-255-15/1773/marriage/2/bride", "akilina_konstantinovna"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member17", "akilina_konstantinovna"),
       mention("r1:Журавкино/57-1-393/1814/death/f3/deceased", "akilina_konstantinovna"),
       fixed=[Birth(place="Анаево")])

person("akilina_zinovevna",
       mention("r1:Журавкино/57-6-63/1806/marriage/2/bride", "akilina_zinovevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member2", "akilina"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member8", "akilina_zinovevna"))

person("vukol_ivanovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m4/child", "vukol_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m1/deceased", "vukol_ivanovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/3/member4", "vukol_ivanovich"))

person("fedor_vasilevich",
       mention("r1:Журавкино/350-2-1074/1762/household/20/member4", "fedor_vasilevich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m15/father", "fedor_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/20/member4", "fedor_vasilevich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/f6/godfather", "fedor_vasilevich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m10/godfather", "fedor_vasilevich"),
       mention("r1:Журавкино/57-6-118/1826/death/m2/deceased", "fedor_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member1", "fedor_vasilevich"))

person("fedor_vasilevich_2",
       mention("r1:Журавкино/57-6-148/1832/marriage/6/groom", "fedor_vasilevich"),
       mention("r1:Журавкино/57-6-153/1833/death/m22/deceased", "fedor_vasilevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f19/father", "fedor_vasilevich"),
       mention("r1:Журавкино/57-6-153/1833/death/f39/relative1", "fedor_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member4", "fedor_vasilevich"))

person("perfil_titovich",
       mention("r1:Журавкино/12-1-229/1795/household/25/member7", "perfil_titovich"),
       mention("r1:Журавкино/57-6-65/1808/marriage/6/groom", "perfil_titovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m1/relative1", "perfil_titovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f20/father", "perfil_titovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m10/father", "perfil_titovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f26/father", "perfil_titovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m10/father", "perfil_titovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m1/father", "perfil_titovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/21/member2", "perfil_titovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member2", "perfil_titovich"))

person("_1850_10_01_aleksandr_ermolaevich_rs_62_3_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/62/member3", "aleksandr_ermilovich"),
       known=[Known(Name(surname="Каргин"))])

person("_1850_10_01_egor_antonovich_rs_4_5_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/4/member5", "egor_antonovich"),
       known=[Known(Name(surname="Амелькин"))])

person("_1850_10_01_ivan_antonovich_rs_4_6_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/4/member6", "ivan_antonovich"),
       fixed=[Death(Date(1863, 11, 11))])

person("_1850_10_01_vasilij_longinovich_rs_72_4_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/72/member4", "vasilij_longinovich"),
       known=[Known(Baptism(Date(1849, 4, 16), place="Журавкино"))])

person("_1834_02_20_agafja_neofitovna_rs_29_6_family_member",
       mention("r1:Журавкино/12-1-1385/1834/household/29/member6", "agafja_neofitovna"),
       fixed=[Death(after=1874)])

person("_1850_10_01_agafja_efimovna_rs_61_8_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/61/member8", "agafja_efimovna"),
       known=[Known(Name(surname="Яшкина"))])

person("_1850_10_01_agrippina_nikiforovna_rs_104_11_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/104/member11", "agrippina_nikiforovna"),
       known=[Known(Name(surname="Кочеткова"))])

person("_1850_10_01_evdokija_trofimovna_rs_38_11_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/38/member11", "evdokija_trofimovna"))

person("_1850_10_01_vasilisa_nikolaevna_rs_57_17_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/57/member17", "vasilisa_nikolaevna"))

person("_1850_10_01_evdokija_longinovna_rs_72_12_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/72/member12", "evdokija_longinovna"),
       known=[Known(Name(maiden="Агафонкина")), Known(Baptism(Date(1846, 2, 25), place="Журавкино"))],
       fixed=[Birth(Date(1846, 2, 22), place="Журавкино")])

person("_1850_10_01_evdokim_egorovich_rs_19_3_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/19/member3", "evdokim_egorovich"),
       known=[Known(Name(surname="Терешкин")), Known(Baptism(Date(1847, 8, 8), place="Журавкино"))])

person("_1850_10_01_timofej_ermolaevich_rs_19_6_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/19/member6", "timofej_ermilovich"),
       known=[Known(Name(surname="Шумарин")), Known(Baptism(Date(1847, 1, 17), place="Журавкино"))])

person("potap_gavriilovich",
       mention("r1:Авдалово/627-255-6/1766/birth/m8/child", "potap_gavriilovich"),
       mention("r1:Авдалово/281-1-31/1793/birth/f2/father", "potap_gavriilovich"),
       mention("r1:Журавкино/12-1-229/1795/household/55/member4", "potap_gavriilovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m9/father", "potap_gavriilovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m1/father", "potap_gavriilovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m8/godfather", "potap_gavriilovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m2/deceased", "potap_gavriilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/50/member1", "potap_gavriilovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/56", "head", "grigorij_potapovich_kozlov"))

person("platon_iosifovich",
       mention("r1:Журавкино/12-1-229/1795/household/47/member10", "platon_iosifovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m12/father", "platon_iosifovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f14/father", "platon_iosifovich"),
       mention("r1:Журавкино/57-6-65/1808/death/m10/relative1", "platon_iosifovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m22/father", "platon_iosifovich"),
       mention("r1:Журавкино/57-6-76/1811/death/m9/relative1", "platon_iosifovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m18/father", "platon_iosifovich"),
       mention("r1:Журавкино/57-1-394/1815/death/m8/relative1", "platon_iosifovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f11/father", "platon_iosifovich"),
       mention("r1:Журавкино/57-1-400/1828/death/m1/relative1", "platon_iosifovich"),
       mention("r1:Журавкино/57-6-134/1830/death/f6/relative1", "platon_iosifovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member1", "platon_iosifovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/63/member1", "platon_iosifovich"),
       known=[Known(Name(surname="Зарешнов"))])

# ai: Крепостная Слепцовых из Авдалова; в 1837 году вышла за Ивана Ефимовича Роткина, в 1840-м мать
# ai: Мавры. Евдокия Андреевна Остапова, родившаяся в 1835 году, — другая: она из казённых крестьян
# ai: Журавкина.
person("evdokija_andreevna_rotkina",
       mention("r1:Журавкино/57-6-172/1837/marriage/6/bride", "evdokija_andreevna"),
       mention("r1:Журавкино/57-1-406/1840/birth/f8/mother", "evdokija_andreevna"))

person("vladimir_efimovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m28/child", "vladimir_efimovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m7/deceased", "vladimir_efimovich"))

# ai: Дочь Лукьяна Михайловича из Авдалова, 10 лет в ревизии 1816 года (двор 11).
person("vasilisa_lukjanovna",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/11/member3", "vasilisa_lukjanovna"))

# ai: Жена Фрола Андреевича, 19 лет в ревизии 1816 года (двор 11). Он там назван зятем Лукьяна
# ai: Михайловича, поэтому Мавра считается его дочерью. В ревизии 1834 года женщины двора не записаны.
person("mavra_lukjanovna",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/11/member5", "mavra"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/8/member3", "mavra_lukjanovna"))

# ai: Зять Лукьяна Михайловича из Авдалова (двор 11 в 1816 году, двор 8 в 1834-м). В ревизии 1816 года
# ai: он «Андреянов», 22 лет, в ревизии 1834 года «Андреев», прежний возраст тоже 22.
person("flor_andreevich_1794",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/11/member4", "flor_adrianovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/8/member2", "flor_andreevich"),
       name=Name(patronymic="Андреевич", aliases=["Адрианович"]))

person("vasilisa_nikitichna",
       mention("r1:Журавкино/57-6-131/1829/birth/f31/child", "vassa_nikitichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/31/member5", "vassa_nikitichna"),
       mention("r1:Журавкино/12-1-1767/1850/household/34/member5", "vasilisa_nikitichna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("vasilij_kirillovich",
       mention("r1:Журавкино/57-6-80/1813/birth/m8/child", "vasilij_kirillovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/36/member8", "vasilij_kirillovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/40/member4", "vasilij_kirillovich"))

person("vasilij_filippovich_sherov",
       mention("r1:Журавкино/57-6-148/1832/birth/m10/child", "vasilij_filippovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member10", "vasilij_filippovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member9", "vasilij_filippovich"),
       known=[Known(Name(surname="Шеров"), Death(Date(1906, 6, 27)))])

person("vasilij_filippovich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/4/member3", "vasilij_filippovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/4/member7", "vasilij_filippovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m52/father", "vasilij_filippovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m2/father", "vasilij_filippovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m41/godfather", "vasilij_filippovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member14", "vasilij_filippovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m12/godfather", "vasilij_filippovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f10/father", "vasilij_filippovich"))

person("timofej_stepanovich",
       mention("r1:Журавкино/627-298-30/1794/birth/m4~апр/godfather", "timofej_stepanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/12/member1", "timofej_stepanovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/9/witness1", "timofej_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/21/member1", "timofej_stepanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member1", "timofej_stepanovich"))

person("timofej_emeljanovich",
       mention("r1:Журавкино/57-6-102/1821/birth/m6/child", "timofej_emeljanovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m1/deceased", "timofej_emeljanovich"))

person("tatjana_mihajlovna",
       mention("r1:Журавкино/57-6-100/1820/birth/f1/child", "tatjana_mihajlovna"),
       mention("r1:Журавкино/57-6-100/1820/death/f11/deceased", "tatjana_mihajlovna"))

person("tatjana_ignatievna",
       mention("r1:Журавкино/57-6-118/1826/birth/f2/child", "tatjana_ignatievna"),
       mention("r1:Журавкино/57-6-124/1827/death/f8/deceased", "tatjana_ignatievna"))

person("taras_ivanovich_2",
       mention("r1:Журавкино/57-6-90/1816/birth/m8/child", "taras_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/10/member3", "taras_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/10/member2", "taras_ivanovich"))

person("stepan_vasilevich",
       mention("r1:Журавкино/57-6-96/1818/birth/m3/father", "stepan_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/death/f5/relative1", "stepan_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/death/m8/relative1", "stepan_vasilevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m15/father", "stepan_vasilevich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/5/groom", "stepan_vasilevich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/4/witness2", "stepan_vasilevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m28/father", "stepan_vasilevich"),
       mention("r1:Журавкино/57-6-124/1827/death/m6/relative1", "stepan_vasilevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m27/godfather", "stepan_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/55/member1", "stepan_vasilevich"))

person("stepan_moiseevich",
       mention("r1:Журавкино/12-1-229/1795/household/45/member5", "stepan_moiseevich"),
       mention("r1:Журавкино/57-6-40а/1802/marriage/4/groom", "stepan_moiseevich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m14/father", "stepan_moiseevich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m10/father", "stepan_moiseevich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f5/father", "stepan_moiseevich"),
       mention("r1:Журавкино/57-1-393/1814/birth/f3/father", "stepan_moiseevich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m20/father", "stepan_moiseevich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f14/father", "stepan_moiseevich"),
       mention("r1:Журавкино/57-6-100/1820/death/f4/relative1", "stepan_moiseevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m15/father", "stepan_moiseevich"),
       mention("r1:Журавкино/57-6-134/1830/death/m9/relative1", "stepan_moiseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/68/member1", "stepan_moiseevich"),
       mention("r1:Журавкино/57-6-168/1836/death/m4/deceased", "stepan_moiseevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/78/member1", "stepan_moiseevich"))

person("sofron_jakovlevich",
       mention("r1:Журавкино/57-6-114/1824/birth/m10/child", "sofron_jakovlevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/81/member9", "sofron_jakovlevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f8/godfather", "sofron_jakovlevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m33/godfather", "sofron_jakovlevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/91/member2", "sofron_jakovlevich"))

person("simon_maksimovich",
       mention("r1:Журавкино/350-2-1074/1762/household/35/member6", "simon_maksimovich"),
       mention("r1:Авдалово/627-255-15/1773/marriage/2/groom", "simon_maksimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member3", "simon_maksimovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m21/godfather", "simon_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/67/member1", "simon_maksimovich"))

person("semen_konstantinovich",
       mention("r1:Журавкино/350-2-1074/1762/household/28/member3", "semen_konstantinovich"),
       mention("r1:Авдалово/627-255-3/1764/birth/m3/father", "semen_konstantinovich"),
       mention("r1:Журавкино/12-1-229/1795/household/27/member1", "semen_konstantinovich"),
       mention("r1:Журавкино/57-6-63/1806/death/m2/deceased", "semen_konstantinovich"))

person("semen_afanasievich",
       mention("r1:Авдалово/627-255-15/1773/birth/f10/father", "semen_afanasievich"),
       mention("r1:Журавкино/57-1-389а/1804/death/m2/deceased", "semen_afanasievich"))

person("savva_ivanovich",
       mention("r1:Журавкино/57-6-63а/1807/birth/m14/child", "savva_ivanovich"),
       mention("r1:Журавкино/57-6-65/1808/death/m4/deceased", "savva_ivanovich"))

person("savelij_nikiforovich_2",
       mention("r1:Авдалово/627-255-15/1773/birth/m7/child", "savva_nikiforovich"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member21", "savelij_nikiforovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member2", "savelij_nikiforovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/17/member1", "savelij_nikiforovich"),
       name=Name(given="Савелий", aliases=["Савва"]))

person("prokopij_aleksandrovich_sandin",
       mention("r1:Журавкино/627-298-30/1794/birth/m2/father", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/12-1-229/1795/household/33/member8", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m3/father", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m5/godfather", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m14/father", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m16/father", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m11/father", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-1-394/1815/death/m5/relative1", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m7/father", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m8/godfather", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m16/godfather", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member2", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m7/deceased", "prokopij_aleksandrovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member2", "prokopij_aleksandrovich"),
       known=[Known(Name(surname="Сандин"))])

person("agafja_vasilevna_sandina",
       mention("r1:Журавкино/12-1-229/1795/household/33/member7", "agafja_vasilevna"),
       mention("r1:Журавкино/57-6-68/1809/death/f10/deceased", "agafja_vasilevna"),
       known=[Known(Name(surname="Сандина"))])

person("ivan_prokopievich_sandin",
       mention("r1:Журавкино/57-6-63/1806/birth/m14/child", "ivan_prokopievich"),
       mention("r1:Журавкино/57-1-394/1815/death/m5/deceased", "ivan_prokopievich"),
       name=Name(aliases=["Прокофьевич"]),
       known=[Known(Name(surname="Сандин"))])

person("marfa_aleksandrovna_sandina",
       mention("r1:Авдалово/627-255-24/1778/birth/f14/child", "marfa_aleksandrovna"),
       mention("r1:Журавкино/12-1-229/1795/household/33/member9", "marfa_aleksandrovna"),
       mention("r1:Журавкино/1049-10-90/1800/marriage/1/bride", "marfa_aleksandrovna"),
       known=[Known(Name(maiden="Сандина"))])

person("matrona_aleksandrovna_sandina",
       mention("r1:Журавкино/12-1-229/1795/household/33/member10", "matrona_aleksandrovna"),
       known=[Known(Name(maiden="Сандина"))])

person("marka_aleksandrovich_sandin",
       mention("r1:Журавкино/627-298-30/1794/birth/m5/child", "mark_aleksandrovich"),
       mention("r1:Журавкино/12-1-229/1795/household/33/member11", "mark_aleksandrovich"),
       known=[Known(Name(surname="Сандин"))])

person("juliana_aleksandrovna_sandina",
       mention("r1:Журавкино/12-1-229/1795/household/33/member12", "juliana_aleksandrovna"),
       mention("r1:Журавкино/57-6-52/1805/birth/f6/godmother", "juliana_aleksandrovna"),
       mention("r1:Журавкино/57-6-63/1806/marriage/5/bride", "juliana_aleksandrovna"),
       mention("r1:Журавкино/57-6-96/1818/birth/f4/godmother", "juliana_aleksandrovna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f21/godmother", "juliana_aleksandrovna"),
       mention("r1:Журавкино/57-1-400/1828/death/m11/relative1", "juliana_aleksandrovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f41/mother", "juliana_aleksandrovna"),
       known=[Known(Name(maiden="Сандина"))])

person("sofja_aleksandrovna_sandina",
       mention("r1:Журавкино/12-1-229/1795/household/33/member13", "sofja_aleksandrovna"),
       known=[Known(Name(maiden="Сандина"))])

person("irina_aleksandrovna_sandina",
       mention("r1:Журавкино/12-1-229/1795/household/33/member14", "irina_aleksandrovna"),
       known=[Known(Name(maiden="Сандина"))])

person("matrona_semenovna_tyuzina",
       mention("r1:Журавкино/57-1-402/1831/birth/f46/child", "matrona_semenovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member13", "matrona_semenovna"),
       known=[Known(Name(maiden="Тюжина", aliases=["Сандина"]))])

person("ekaterina_semenovna_tyuzina",
       mention("r1:Журавкино/57-1-395/1817/birth/f15/child", "ekaterina_semenovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f46/godmother", "ekaterina_semenovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member12", "ekaterina_semenovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m5/godmother", "ekaterina_semenovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f10/godmother", "ekaterina_semenovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f2/godmother", "ekaterina_semenovna"),
       known=[Known(Name(maiden="Тюжина", aliases=["Сандина"]))])

person("irina_semenovna_tyuzina",
       mention("r1:Журавкино/57-1-397/1823/birth/f5~апр/child", "irina_semenovna"),
       known=[Known(Name(maiden="Тюжина", aliases=["Сандина"]))])

person("praskovja_antonovna_tyuzhina",
       mention("r1:Журавкино/12-1-1767/1850/household/100/member11", "praskovja_antonovna"),
       known=[Known(Name(maiden="Тюжина", aliases=["Сандина"]))])

person("vasilisa_egorovna_tyuzhina",
       mention("r1:Журавкино/12-1-1767/1850/household/100/member8", "vasilisa_egorovna"),
       known=[Known(Name(maiden="Тюжина", aliases=["Сандина"]))])

person("prohor_fedorovich",
       mention("r1:Журавкино/627-298-30/1794/birth/m8/child", "prokopij_fedorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member28", "prohor_fedorovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f41/godfather", "prohor_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/76/member2", "prohor_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/86/member1", "prohor_fedorovich"),
       name=Name(given="Прохор", aliases=["Прокопий"]))

person("praskovja_mihajlovna",
       mention("r1:Журавкино/57-6-134/1830/birth/f38/child", "praskovja_mihajlovna"),
       mention("r1:Журавкино/57-6-134/1830/death/f13/deceased", "praskovja_mihajlovna"))

person("polikarp_iudich",
       mention("r1:Журавкино/57-6-114/1824/birth/m8/child", "polikarp_iudich"),
       mention("r1:Журавкино/12-1-1385/1834/household/64/member8", "polikarp_iudich"),
       mention("r1:Журавкино/12-1-1767/1850/household/73/member3", "polikarp_iudich"))

person("pimen_avksentievich",
       mention("r1:Журавкино/57-6-134/1830/birth/m30/child", "pimen_avksentievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/58/member4", "pimen_avksentievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/66/member3", "pimen_avksentievich"),
       known=[Known(Name(surname="Казяев"))])

person("petr_nikolaevich",
       mention("r1:Журавкино/12-1-229/1795/household/17/member10", "petr_nikolaevich"),
       mention("r1:Журавкино/1049-10-90/1799/birth/m1/father", "petr_nikolaevich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m9/father", "petr_nikolaevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m12/father", "petr_nikolaevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member2", "petr_nikolaevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/103/member1", "petr_nikolaevich"),
       implied("r1:Журавкино/12-1-1767/1850/household/102", "head", "fedor_petrovich"))

person("perfil_fedorovich",
       mention("r1:Журавкино/12-1-229/1795/household/48/member27", "perfil_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/76/member9", "perfil_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/86/member12", "perfil_fedorovich"))

person("tatjana_timofeevna",
       mention("r1:Журавкино/12-1-229/1795/household/12/member3", "tatjana_timofeevna"),
       mention("r1:Журавкино/57-6-65/1808/marriage/6/bride", "tatjana_timofeevna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f24/godmother", "tatjana_timofeevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m1/mother", "tatjana_timofeevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/21/member3", "tatjana_timofeevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member15", "tatjana_timofeevna"))

person("pelageja_grigorevna",
       mention("r1:Журавкино/57-6-124/1827/birth/f47/child", "pelageja_grigorevna"),
       mention("r1:Журавкино/57-6-131/1829/death/f1/deceased", "pelageja_grigorevna"))

person("nikifor_ivanovich_chudaev",
       mention("r1:Журавкино/350-2-1074/1762/household/23/member9", "nikifor_ivanovich"),
       mention("r1:Авдалово/627-255-15/1773/birth/m1/father", "nikifor_ivanovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/m11/father", "nikifor_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member5", "nikifor_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member1", "nikifor_ivanovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/105", "head", "pavel_nikiforovich_chudajkin"),
       known=[Known(Name(surname="Чудаев", aliases=["Чудайкин"]))])

person("olga_efimovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f12/child", "olga_efimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/31/member9", "olga_efimovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/34/member7", "olga_efimovna"))

person("nikita_nestorovich",
       mention("r1:Журавкино/12-1-229/1795/household/49/member18", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-68/1809/marriage/5/groom", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m23/father", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m6/godfather", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f4/father", "nikita_nestorovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f11/father", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m26/godfather", "nikita_nestorovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m2/father", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-118/1826/death/f18/relative1", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f15/father", "nikita_nestorovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m44/godfather", "nikita_nestorovich"),
       mention("r1:Журавкино/57-1-400/1828/death/f11/relative1", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f31/father", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-153/1833/death/f14/relative1", "nikita_nestorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/31/member2", "nikita_nestorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m2/relative1", "nikita_nestorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/34/member1", "nikita_nestorovich"))

person("nikifor_trofimovich",
       mention("r1:Журавкино/12-1-229/1795/household/26/member11", "nikifor_trofimovich"),
       mention("r1:Журавкино/57-6-52/1805/marriage/5/groom", "nikifor_trofimovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m12/godfather", "nikifor_trofimovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m15/father", "nikifor_trofimovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f4/father", "nikifor_trofimovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m14/father", "nikifor_trofimovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/4/witness1", "nikifor_trofimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member21", "nikifor_trofimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member19", "nikifor_trofimovich"))

person("nikifor_kondratevich",
       mention("r1:Журавкино/350-2-1074/1762/household/44/member4", "nikifor_kondratevich"),
       mention("r1:Авдалово/627-255-15/1773/birth/m7/father", "nikifor_kondratevich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m8/godfather", "nikifor_kondratevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m13/godfather", "nikifor_kondratevich"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member2", "nikifor_kondratevich"),
       mention("r1:Журавкино/57-1-396/1819/death/m9/deceased", "nikifor_kondratevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member1", "nikifor_kondratevich"),
       implied("r1:Журавкино/12-1-1767/1850/household/17", "head", "savelij_nikiforovich"))

person("nestor_semenovich",
       mention("r1:Журавкино/350-2-1074/1762/household/46/member4", "nestor_semenovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m7/father", "nestor_semenovich"),
       mention("r1:Журавкино/12-1-229/1795/household/49/member4", "nestor_semenovich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m6/father", "nestor_semenovich"),
       mention("r1:Журавкино/57-1-400/1828/death/m3/deceased", "nestor_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/31/member1", "nestor_semenovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/34", "head", "nikita_nestorovich"))

person("moisej_ivanovich",
       mention("r1:Журавкино/12-1-229/1795/household/38/member4", "moisej_ivanovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m11/father", "moisej_ivanovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m17/father", "moisej_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f12/father", "moisej_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/57/member1", "moisej_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/65/member1", "moisej_ivanovich"))

person("mihail_nikitich",
       mention("r1:Авдалово/627-298-12/1782/marriage/1/groom", "mihail_nikitich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member22", "mihail_nikitich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/9/witness1", "mihail_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/52/member1", "mihail_nikitich"),
       mention("r1:Журавкино/12-1-1767/1850/household/59/member1", "mihail_nikitich"))

person("mefodij_jakovlevich",
       mention("r1:Журавкино/57-6-100/1820/birth/m9/child", "mefodij_jakovlevich"),
       mention("r1:Журавкино/57-6-100/1820/death/m17/deceased", "mefodij_jakovlevich"))

person("matvej_nestorovich",
       mention("r1:Журавкино/12-1-229/1795/household/49/member17", "matvej_nestorovich"),
       mention("r1:Журавкино/57-6-63/1806/marriage/2/groom", "matvej_nestorovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m23/father", "matvej_nestorovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m13/father", "matvej_nestorovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m15/father", "matvej_nestorovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/f6/father", "matvej_nestorovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m10/godfather", "matvej_nestorovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m6/father", "matvej_nestorovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m2/father", "matvej_nestorovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m9/godfather", "matvej_nestorovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f8/father", "matvej_nestorovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/4/witness2", "matvej_nestorovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m26/father", "matvej_nestorovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m42/godfather", "matvej_nestorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member1", "matvej_nestorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member1", "matvej_nestorovich"))

person("matvej_mihajlovich",
       mention("r1:Журавкино/12-1-229/1795/household/23/member39", "matvej_mihajlovich"),
       mention("r1:Журавкино/57-6-63/1806/marriage/3/groom", "matvej_mihajlovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m15/father", "matvej_mihajlovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f14/father", "matvej_mihajlovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f37/father", "matvej_mihajlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/52/member2", "matvej_mihajlovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m1/relative1", "matvej_mihajlovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/59/member2", "matvej_mihajlovich"))

person("matrona_egorovna",
       mention("r1:Журавкино/57-6-68/1809/marriage/5/bride", "matrona_egorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/31/member3", "matrona"),
       mention("r1:Журавкино/12-1-1767/1850/household/34/member4", "matrona_egorovna"))

person("maksim_sergeevich",
       mention("r1:Журавкино/350-2-1074/1762/household/41/member4", "maksim_sergeevich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m4/father", "maksim_sergeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/45/member2", "maksim_sergeevich"))

person("maksim_petrovich",
       mention("r1:Журавкино/350-2-1071/1745/household/35/member1", "maksim_petrovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/35/member1", "maksim_petrovich"),
       implied("r1:Журавкино/12-1-229/1795/household/36", "head", "fedot_maksimovich"))

person("maksim_kuzmich",
       mention("r1:Журавкино/12-1-229/1795/household/26/member23", "maksim_kuzmich"),
       mention("r1:Журавкино/12-1-1767/1850/household/52/member1", "maksim_kuzmich"))

person("maksim_ivanovich",
       mention("r1:Журавкино/57-1-394/1815/birth/m12/child", "maksim_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/32/member8", "maksim_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/35/member5", "maksim_ivanovich"),
       reject=[Reject(Birth(Date(1815, 8, 5)))])

person("maksim_antonovich_rakin",
       mention("r1:Журавкино/57-6-153/1833/birth/m23/child", "maksim_antonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member8", "maksim_antonovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member6", "maksim_antonovich"),
       known=[Known(Name(surname="Ракин"))])

person("makar_trofimovich",
       mention("r1:Журавкино/627-298-30/1794/birth/m11/father", "makar_trofimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member13", "makar_dorofeevich"),
       mention("r1:Журавкино/1049-10-90/1800/birth/f3/father", "makar_trofimovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m4/father", "makar_trofimovich"),
       mention("r1:Журавкино/57-6-102/1821/marriage/3/witness1", "makar_trofimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/58/member1", "makar_dorofeevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/66/member1", "makar_dorofeevich"),
       name=Name(aliases=["Дорофеевич"]))

person("illarion_agafonovich",
       mention("r1:Журавкино/57-6-90/1816/birth/m10/child", "ilarion_agafonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member15", "lavrentij_agafonovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/72/member6", "lavrentij_agafonovich"),
       name=Name(given="Илларион", aliases=["Лаврентий"]),
       reject=[Reject(Birth(Date(1816, 3, 8)))])

person("kuzma_jakovlevich",
       mention("r1:Журавкино/57-1-397/1823/birth/m16/child", "kuzma_jakovlevich"),
       mention("r1:Журавкино/57-6-118/1826/death/m13/deceased", "kuzma_jakovlevich"))

person("kuzma_grigorevich",
       mention("r1:Журавкино/350-2-1074/1762/household/27/member7", "kuzma_grigorevich"),
       mention("r1:Авдалово/281-1-31/1793/birth/m5/godfather", "kuzma_grigorevich"),
       mention("r1:Журавкино/12-1-229/1795/household/26/member4", "kuzma_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/24/member1", "kuzma_grigorevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member1", "kuzma_grigorevich"))

person("kornilij_makarovich",
       mention("r1:Журавкино/627-298-30/1794/birth/m11/child", "kornilij_makarovich"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member16", "kornilij_makarovich"))

person("kliment_ivanovich",
       mention("r1:Журавкино/12-1-229/1795/household/26/member18", "kliment_ivanovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m13/father", "kliment_ivanovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m1/father", "kliment_ivanovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m9/father", "kliment_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f3/father", "kliment_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member2", "kliment_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/75/member1", "kliment_ivanovich"))

person("kirill_mihajlovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m12/child", "kirill_mihajlovich"),
       mention("r1:Журавкино/57-1-400/1828/death/m6/deceased", "kirill_mihajlovich"))

person("kirill_karpovich",
       mention("r1:Журавкино/12-1-229/1795/household/54/member11", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-36/1801/marriage/3/groom", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f12/father", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m10/father", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f3/father", "kirill_karpovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/f2/father", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-90/1816/death/f1/relative1", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f18/father", "kirill_karpovich"),
       mention("r1:Журавкино/57-1-395/1817/death/f8/relative1", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m23/father", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-105/1822/death/m1/relative1", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m23/father", "kirill_karpovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f30/relative1", "kirill_karpovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m14/relative1", "kirill_karpovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/3/member1", "kirill_karpovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/3/member1", "kirill_karpovich"),
       name=Name(aliases=["Кирей"]))

person("kirill_jakovlevich",
       mention("r1:Журавкино/57-6-131/1829/birth/m24/child", "kirill_jakovlevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/81/member10", "kirill_jakovlevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/91/member3", "kirill_jakovlevich"))

person("kirill_fedorovich",
       mention("r1:Журавкино/12-1-229/1795/household/2/member11", "kirill_fedorovich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m14/godfather", "kirill_fedorovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m24/father", "kirill_fedorovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m8/father", "kirill_fedorovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/f7/father", "kirill_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/36/member1", "kirill_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/40/member1", "kirill_fedorovich"))

person("justina_jakovlevna",
       mention("r1:Журавкино/57-6-76/1811/birth/f9/child", "justina_jakovlevna"),
       mention("r1:Журавкино/57-6-90/1816/death/f3/deceased", "justina_jakovlevna"))

person("justina_emeljanovna",
       mention("r1:Журавкино/57-1-397/1823/birth/f15/child", "justina_emeljanovna"),
       mention("r1:Журавкино/57-6-114/1824/death/f1/deceased", "justina_emeljanovna"))

person("juliana_kirillovna",
       mention("r1:Журавкино/57-6-90/1816/birth/f18/child", "juliana_kirillovna"),
       mention("r1:Журавкино/57-1-395/1817/death/f8/deceased", "juliana_kirillovna"))

person("juliana_jakovlevna",
       mention("r1:Журавкино/57-1-402/1831/birth/f53/child", "juliana_jakovlevna"),
       mention("r1:Журавкино/57-6-148/1832/death/f16/deceased", "juliana_jakovlevna"))

person("jakov_maksimovich",
       mention("r1:Журавкино/12-1-229/1795/household/2/member35", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-63/1806/marriage/8/groom", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m16/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f12/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/f11/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/f6/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f5/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-1-396/1819/death/f14/relative1", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m9/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m17/relative1", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f29/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/5/witness2", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m10/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f21/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/8/witness2", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/11/witness2", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m24/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f33/godfather", "jakov_maksimovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/5/witness2", "jakov_maksimovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f53/father", "jakov_maksimovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f16/relative1", "jakov_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/81/member2", "jakov_maksimovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/1/witness2", "jakov_maksimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/91/member1", "jakov_maksimovich"))

person("jakov_kirillovich",
       mention("r1:Журавкино/57-6-96/1818/birth/m23/child", "jakov_kirillovich"),
       mention("r1:Журавкино/57-6-105/1822/death/m1/deceased", "jakov_kirillovich"))

person("ivan_semenovich_2",
       mention("r1:Журавкино/57-6-79а/1812/birth/m5/child", "ivan_semenovich"),
       mention("r1:Журавкино/57-1-394/1815/death/m10/deceased", "ivan_semenovich"))

person("ivan_nestorovich",
       mention("r1:Журавкино/12-1-229/1795/household/49/member13", "ivan_nestorovich"),
       mention("r1:Журавкино/627-298-32/1796/marriage/1/groom", "ivan_nestorovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m16/father", "ivan_nestorovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m12/father", "ivan_nestorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/32/member1", "ivan_nestorovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m16/deceased", "ivan_nestorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/35/member1", "ivan_nestorovich"))

person("ivan_leontievich",
       mention("r1:Журавкино/12-1-229/1795/household/13/member2", "ivan_leontievich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m14/father", "ivan_leontievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member10", "ivan_leontievich"),
       mention("r1:Журавкино/57-1-404/1835/death/m2/deceased", "ivan_leontievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/20/member1", "ivan_leontievich"))

person("ivan_kuzmich",
       mention("r1:Журавкино/12-1-229/1795/household/26/member22", "ivan_kuzmich"),
       mention("r1:Журавкино/57-6-68/1809/birth/f9/father", "ivan_kuzmich"),
       mention("r1:Журавкино/57-1-393/1814/birth/f8/father", "ivan_kuzmich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m4/father", "ivan_kuzmich"),
       mention("r1:Журавкино/12-1-1385/1834/household/24/member2", "ivan_kuzmich"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member2", "ivan_kuzmich"))

person("ivan_konstantinovich",
       mention("r1:Журавкино/12-1-229/1795/household/2/member38", "ivan_konstantinovich"),
       mention("r1:Журавкино/1049-10-85/1799/marriage/2/groom", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/f2/father", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f6/father", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m5/father", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m14/godfather", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m15/godfather", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m11/godfather", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m17/godfather", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m15/father", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m23/godfather", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m4/godfather", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m20/godfather", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m12/father", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m1/godfather", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/8/witness1", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/9/witness1", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/8/witness1", "ivan_konstantinovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m38/relative1", "ivan_konstantinovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/37/member2", "ivan_konstantinovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/41/member2", "ivan_konstantinovich"))

person("ivan_jakovlevich",
       mention("r1:Журавкино/57-6-80/1813/birth/m21/child", "ivan_jakovlevich"),
       mention("r1:Журавкино/57-6-90/1816/death/m3/deceased", "ivan_jakovlevich"))

person("ivan_fedotovich",
       mention("r1:Журавкино/12-1-229/1795/household/33/member4", "ivan_fedotovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m2/father", "ivan_fedotovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member1", "ivan_fedotovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member19", "ivan_fedotovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/97/member1", "ivan_fedotovich"))

person("ivan_fedorovich",
       mention("r1:Журавкино/350-2-1074/1762/household/21/member4", "ivan_fedorovich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m12/father", "ivan_fedorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/21/member3", "ivan_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member1", "ivan_fedorovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/85", "head", "egor_ivanovich"))

person("ivan_efimovich",
       mention("r1:Журавкино/12-1-229/1795/household/24/member11", "ivan_efimovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m16/father", "ivan"),
       mention("r1:Журавкино/57-6-65/1808/death/m5/relative1", "ivan_efimovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m8/father", "ivan_efimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/10/member1", "ivan_efimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/10/member1", "ivan_efimovich"))

person("ivan_arhippovich",
       mention("r1:Авдалово/627-255-15/1773/birth/m15/child", "ivan_arhippovich"),
       mention("r1:Авдалово/281-1-31/1793/birth/f9/father", "ivan_arhippovich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m11/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/12-1-229/1795/household/14/member4", "ivan_arhippovich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m15/father", "ivan_arhippovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m7/father", "ivan_arhippovich"),
       mention("r1:Журавкино/1049-10-90/1800/birth/m6/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m4/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m13/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m14/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-65/1808/death/m4/relative1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-68/1809/death/f7/relative1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f15/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m19/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f9/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m15/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/f8/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-90/1816/death/f6/relative1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m10/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/10/witness1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/2/witness1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/11/witness1", "ivan_arhippovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/60/member2", "ivan_arhippovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/68/member1", "ivan_arhippovich"))

person("ivan_arhippovich_2",
       mention("r1:Журавкино/1049-10-85/1799/birth/m8/child", "ivan_arhippovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/7/member3", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-393/1814/marriage/4/groom", "ivan_arhippovich"),
       mention("r1:Журавкино/12-1-688/1816/household/10/member1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m10/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-96/1818/death/m9/relative1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f4/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m18/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/6/witness1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f16/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/11/witness1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m32/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-114/1824/death/m11/relative1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m13/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/10/witness2", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m9/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/1/witness1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m16/relative1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m23/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m5/father", "ivan_arhippovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3в/member1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m11/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f3/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m8/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m24/relative1", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m10/father", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f26/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f35/godfather", "ivan_arhippovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m30/godfather", "ivan_arhippovich"),
       fixed=[Birth(place="Свищово")])

person("ivan_andreevich",
       mention("r1:Журавкино/12-1-229/1795/household/51/member3", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m3/father", "ivan_andreevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/2/member1", "ivan_andreevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/2/member1", "ivan_andreevich"))

person("ivan_andreevich_2",
       mention("r1:Авдалово/627-298-17/1784/birth/m9/child", "andreevich"),
       mention("r1:Журавкино/1049-10-90/1800/marriage/7/groom", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-63/1806/death/m3/relative1", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-63/1806/death/f1/relative1", "ivan_andreevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f14/father", "ivan_andreevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/2/member3", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m5/godfather", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m12/father", "ivan_andreevich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m11/father", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-90/1816/death/m9/relative1", "ivan_andreevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/3/member1", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/9/witness3", "ivan_andreevich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m5/godfather", "ivan_andreevich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f11/father", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m25/godfather", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m4/father", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/10/witness2", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m4/father", "ivan_andreevich"),
       mention("r1:Журавкино/57-6-124/1827/death/m1/relative1", "ivan_andreevich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/3/member1", "ivan_andreevich"))

person("isaakij_platonovich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m12/child", "isaakij_platonovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/9/groom", "isaakij_platonovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f42/father", "isaakij_platonovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m19/father", "isaakij_platonovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m19/relative1", "isaakij_platonovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m17/father", "isaakij_platonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member4", "isaakij_platonovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f4/father", "isaakij_platonovich"),
       mention("r1:Журавкино/57-1-404/1835/death/f16/relative1", "isaakij_platonovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f25/father", "isaakij_platonovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f5/relative1", "isaakij_platonovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f34/father", "isaakij_platonovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/63/member2", "isaakij_platonovich"),
       reject=[Reject(Birth(Date(1804, 11, 8)))])

person("irina_ignatovna",
       mention("r1:Журавкино/57-1-402/1831/birth/f14/child", "irina_ignatievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member6", "irina_ignatievna"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member8", "irina_ignatievna"))

person("iosif_ivanovich",
       mention("r1:Журавкино/12-1-229/1795/household/6/member5", "iosif_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/54/member1", "iosif_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/61/member1", "iosif_ivanovich"))

person("fedor_nikiforovich",
       mention("r1:Авдалово/281-1-31/1793/birth/f3/father", "fedor_nikiforovich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m8/father", "fedor_nikiforovich"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member20", "fedor_nikiforovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m10/godfather", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/f4/father", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m16/godfather", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m3/godfather", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m4/godfather", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f1/father", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m23/godfather", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-63а/1807/death/f4/relative1", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m2/godfather", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m10/godfather", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m18/godfather", "fedor_nikiforovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m7/deceased", "fedor_nikiforovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/76/member1", "fedor_nikiforovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/86", "head", "prohor_fedorovich"))

person("agafon_vasilevich",
       mention("r1:Авдалово/627-255-18/1774/birth/m6/child", "agafonik_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/20/member5", "agafon_vasilevich"),
       mention("r1:Журавкино/1049-10-90/1800/birth/m6/father", "agafon_vasilevich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m13/father", "agafon_vasilevich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f4/father", "agafon_vasilevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m19/father", "agafon_vasilevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m15/father", "agafon_vasilevich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m10/father", "agafon_vasilevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m18/godfather", "agafon_vasilevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f7/father", "agafon_vasilevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f8/father", "agafon_vasilevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m18/father", "agafon_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member1", "agafon_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/71/member1", "agafon_vasilevich"),
       implied("r1:Журавкино/12-1-1767/1850/household/72", "head", "longin_agafonovich"),
       reject=[Reject(Name(given="Агафоник"))])

person("semen_leontievich",
       mention("r1:Журавкино/350-2-1074/1762/household/4/member6", "semen_leontievich"),
       mention("r1:Авдалово/627-255-15/1773/marriage/4/groom", "semen_leontievich"),
       mention("r1:Журавкино/12-1-229/1795/household/4/member4", "semen_leontievich"),
       mention("r1:Журавкино/57-6-100/1820/death/m7/deceased", "semen_leontievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member1", "semen_leontievich"),
       implied("r1:Журавкино/12-1-1767/1850/household/45", "head", "kondratij_semenovich_tarakanov"))

person("semen_tihonovich",
       mention("r1:Журавкино/350-2-1074/1762/household/3/member4", "semen_tihonovich"),
       mention("r1:Авдалово/627-255-15/1773/marriage/3/groom", "semen_tihonovich"),
       mention("r1:Авдалово/627-298-12/1782/birth/f7/father", "semen_tihonovich"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member3", "semen_tihonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member1", "semen_tihonovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/18", "head", "moisej_semenovich"))

person("grigorij_ivanovich",
       mention("r1:Журавкино/12-1-229/1795/household/17/member14", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m14/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m17/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m3/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m10/godfather", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m20/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m10/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m5/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m17/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m32/godfather", "grigorij_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member12", "grigorij_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member24", "grigorij_ivanovich"))

person("grigorij_ivanovich_2",
       mention("r1:Журавкино/57-1-395/1817/birth/m10/child", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/death/m9/deceased", "grigorij_ivanovich"))

person("gordej_fedotovich",
       mention("r1:Журавкино/12-1-229/1795/household/36/member6", "gordej_fedotovich"),
       mention("r1:Журавкино/57-6-40а/1801/birth/m3/father", "gordej_fedotovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m6/godfather", "gordej_fedotovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/f6/father", "gordej_fedotovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m13/godfather", "gordej_fedotovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m14/father", "gordej_fedotovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/51/member2", "gordej_fedotovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m19/deceased", "gordej_fedotovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member1", "gordej_fedotovich"))

person("gerasim_sozonovich",
       mention("r1:Журавкино/57-6-148/1832/birth/m4/child", "gerasim_sozonovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m13/deceased", "gerasim_sozonovich"))

person("georgij_matveevich",
       mention("r1:Журавкино/57-6-105/1822/birth/m26/child", "georgij_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member11", "egor_matveevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member15", "egor_matveevich"),
       name=Name(aliases=["Егор"]))

person("georgij_emeljanovich",
       mention("r1:Журавкино/12-1-229/1795/household/28/member7", "egor_emeljanovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m4/father", "egor_emeljanovich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m7/relative1", "egor_emeljanovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f13/father", "egor_emeljanovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m10/father", "georgij_emeljanovich"),
       mention("r1:Журавкино/57-6-96/1818/marriage/1/witness3", "georgij_emeljanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/47/member1", "egor_emeljanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/53/member1", "egor_emeljanovich"),
       name=Name(given="Георгий", aliases=["Егор"]))

person("gavriil_ivanovich",
       mention("r1:Журавкино/350-2-1074/1762/household/57/member1", "gavriil_ivanovich"),
       mention("r1:Авдалово/627-255-6/1766/birth/m8/father", "gavriil_ivanovich"),
       mention("r1:Авдалово/627-255-15/1773/birth/m3/father", "gavriil_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/55/member1", "gavriil_ivanovich"),
       mention("r1:Журавкино/1049-10-90/1800/death/m5/deceased", "gavriil_ivanovich"))

person("flor_nikitich",
       mention("r1:Журавкино/627-298-30/1794/marriage/5/groom", "flor_nikitich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member23", "flor_nikitich"),
       mention("r1:Журавкино/57-6-40а/1801/birth/m1/father", "flor_nikitich"),
       mention("r1:Журавкино/57-6-45/1803/birth/f5/father", "flor_nikitich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f15/father", "flor_nikitich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f16/father", "flor_nikiforovich"),
       mention("r1:Журавкино/57-6-68/1809/death/f12/relative1", "flor_nikitich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m13/father", "flor_nikiforovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/72/member1", "flor_nikitich"),
       mention("r1:Журавкино/12-1-1767/1850/household/82/member1", "flor_nikitich"),
       reject=[Reject(Name(patronymic="Никифорович"))])

person("filipp_potapovich",
       mention("r1:Журавкино/12-1-229/1795/household/55/member7", "filipp_potapovich"),
       mention("r1:Журавкино/57-6-63/1806/marriage/4/groom", "filipp_potapovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m11/godfather", "filipp_potapovich"),
       mention("r1:Журавкино/57-6-105/1822/death/m2/deceased", "filipp_potapovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/94/member1", "filipp_potapovich"))

person("fevronija_iudichna",
       mention("r1:Журавкино/57-6-118/1826/birth/f23/child", "fevronija_iudichna"),
       mention("r1:Журавкино/57-6-124/1827/death/f7/deceased", "fevronija_iudichna"))

# ai: Первая жена Егора Степанова, крепостного Кугушевых; умерла в 1816 году. Мать Козьмы и Павла.
person("fevronija_egorova",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/9/member4", "fevronija"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/8/member18", "fevronija"))

person("feoktist_klimentovich",
       mention("r1:Журавкино/12-1-229/1795/household/22/member9", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m9/father", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m1/godfather", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f2/father", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m15/godfather", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f10/father", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m11/godfather", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m23/godfather", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f4/father", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m8/godfather", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m3/godfather", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/3/witness2", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-96/1818/marriage/2/witness1", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f4/father", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m30/godfather", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f21/father", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m16/godfather", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m2/father", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f36/relative1", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/12/witness1", "feoktist_klimentovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/44/member1", "feoktist_klimentovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/16/witness1", "feoktist_klimentovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/50/member1", "feoktist_klimentovich"),
       name=Name(aliases=["Иаким"]))

person("fekla_fedorovna_zhdanova",
       mention("r1:Журавкино/12-1-229/1795/household/31/member4", "fekla_fedorovna"),
       known=[Known(Name(surname="Жданова"))])

person("fedot_maksimovich",
       mention("r1:Журавкино/350-2-1071/1745/household/35/member2", "fedot_maksimovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/35/member3", "fedot_maksimovich"),
       mention("r1:Авдалово/627-255-15/1773/birth/m4/father", "fedot_maksimovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/m4/father", "fedot_maksimovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m11/godfather", "fedot_maksimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member1", "fedot_maksimovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m18/deceased", "fedot_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/51/member1", "fedot_maksimovich"))

person("fedot_gerasimovich",
       mention("r1:Журавкино/12-1-229/1795/household/22/member16", "fedot_gerasimovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m9/father", "fedot_gerasimovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f9/father", "fedot_gerasimovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f11/father", "fedot_gerasimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/13/member1", "fedot_gerasimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/13/member1", "fedot_gerasimovich"))

person("evdokim_trofimovich",
       mention("r1:Журавкино/12-1-229/1795/household/26/member12", "evdokim_trofimovich"),
       mention("r1:Журавкино/57-1-391/1810/marriage/7/groom", "evdokim_trofimovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m12/father", "evdokim_trofimovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m14/father", "evdokim_trofimovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/f1/father", "evdokim_trofimovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f4/father", "evdokim_trofimovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f16/father", "evdokim_trofimovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f9/father", "evdokim_trofimovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f35/father", "evdokim_trofimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member2", "evdokim_trofimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member20", "evdokim_trofimovich"))

person("evdokija_romanovna",
       mention("r1:Журавкино/12-1-229/1795/household/15/member7", "evdokija_romanovna"),
       mention("r1:Журавкино/57-6-63/1806/marriage/8/bride", "evdokija_romanovna"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f11/godmother", "evdokija_romanovna"),
       mention("r1:Журавкино/57-1-397/1823/marriage/5/witness4", "evdokija_romanovna"),
       mention("r1:Журавкино/57-6-124/1827/marriage/9/witness4", "evdokija_romanovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f53/mother", "evdokija_romanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/81/member3", "evdokija"))

person("evdokija_kirillovna_2",
       mention("r1:Журавкино/57-6-79а/1812/birth/f3/child", "evdokija_kirillovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f30/godmother", "evdokija_kirillovna"))

person("epifan_agafonovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m18/child", "epifan_agafonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member16", "epifan_agafonovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/71/member7", "epifan_agafonovich"))

person("ekaterina_stepanovna",
       mention("r1:Журавкино/57-1-395/1817/birth/f14/child", "ekaterina_stepanovna"),
       mention("r1:Журавкино/57-6-100/1820/death/f4/deceased", "ekaterina_stepanovna"))

person("ekaterina_ivanovna",
       mention("r1:Журавкино/57-6-79а/1812/birth/f9/child", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-6-90/1816/death/f6/deceased", "ekaterina_ivanovna"))

person("ekaterina_ignatievna",
       mention("r1:Журавкино/57-6-52/1805/birth/f18/child", "ekaterina_ignatievna"),
       mention("r1:Журавкино/57-6-105/1822/birth/f13/godmother", "ekaterina_ignatievna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f2/godmother", "ekaterina_ignatievna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f8/godmother", "ekaterina_ignatievna"),
       mention("r1:Журавкино/57-6-134/1830/marriage/2/bride", "ekaterina_ignatievna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f14/godmother", "ekaterina_ignatievna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m20/mother", "ekaterina_ignatievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member10", "ekaterina"),
       mention("r1:Журавкино/57-6-168/1836/birth/f13/mother", "ekaterina_ignatievna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m36/mother", "ekaterina_ignatievna"),
       mention("r1:Журавкино/57-6-225/1841/birth/m30/mother", "ekaterina_ignatievna"))

person("efrem_ignatievich",
       mention("r1:Журавкино/57-1-400/1828/birth/m23/child", "efrem_ignatievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member13", "efrem_ignatievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member7", "efrem_ignatievich"),
       reject=[Reject(Birth(Date(1828, 5, 2)))])

person("dmitrij_stepanovich_pashikin",
       mention("r1:Журавкино/12-1-1385/1834/household/68/member9", "dmitrij_stepanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/78/member6", "dmitrij_stepanovich"),
       known=[Known(Name(surname="Пашикин"))])

person("dmitrij_jakovlevich",
       mention("r1:Журавкино/57-6-134/1830/birth/m35/child", "dmitrij_jakovlevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member9", "dmitrij_jakovlevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/75/member4", "dmitrij_jakovlevich"),
       reject=[Reject(Birth(Date(1830, 9, 7)))])

person("darja_ermolaevna",
       mention("r1:Журавкино/12-1-229/1795/household/26/member9", "darja_ermilovna"),
       mention("r1:Журавкино/57-6-118/1826/marriage/3/witness4", "darja_ermilovna"))

person("arhipp_gavriilovich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/14/member3", "arhipp_gavriilovich"),
       mention("r1:Авдалово/627-255-15/1773/birth/m15/father", "arhipp_gavriilovich"),
       mention("r1:Журавкино/12-1-229/1795/household/14/member2", "arhipp_gavriilovich"),
       mention("r1:Журавкино/57-6-102/1821/death/m13/deceased", "arhipp_gavriilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/60/member1", "arhipp_gavriilovich"))

person("anton_matveevich_2",
       mention("r1:Журавкино/12-1-435;part-2/1811/household/1/member4", "anton_matveevich"),
       mention("r1:Журавкино/12-1-688/1816/household/5/member4", "anton_matveevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m51/godfather", "anton_matveevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m6/father", "anton_matveevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f18/godfather", "anton_matveevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4/member5", "anton_matveevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m25/father", "anton_matveevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f24/godfather", "anton_matveevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m25/father", "anton_matveevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f41/godfather", "anton_matveevich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f22/relative1", "anton_matveevich"))

person("anisja_emeljanovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f2/child", "anisja_emeljanovna"),
       mention("r1:Журавкино/57-6-131/1829/death/f8/deceased", "anisja_emeljanovna"))

person("andrej_iosifovich",
       mention("r1:Журавкино/12-1-229/1795/household/47/member8", "andrej_iosifovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m7/father", "andrej_iosifovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m7/father", "andrej_iosifovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m1/father", "andrej_iosifovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f6/father", "andrej_iosifovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m12/godfather", "andrej_iosifovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/9/witness2", "andrej_iosifovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/7/witness2", "andrej_iosifovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/29/member1", "andrej_iosifovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/32/member1", "andrej_iosifovich"))

person("aleksej_maksimovich",
       mention("r1:Авдалово/627-298-12/1782/birth/m4/child", "aleksej_maksimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/45/member15", "aleksej_maksimovich"))

person("mark_semenovich",
       mention("r1:Журавкино/350-2-1074/1762/household/61/member3", "mark_semenovich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m4/godfather", "mark_semenovich"),
       mention("r1:Журавкино/12-1-229/1795/household/59/member3", "mark_semenovich"),
       mention("r1:Журавкино/57-6-134/1830/death/m8/deceased", "mark_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member1", "markej_semenovich"),
       name=Name(aliases=["Маркей"]))

person("semen_savelievich",
       mention("r1:Журавкино/350-2-1074/1762/household/61/member1", "semen_savelevich"),
       mention("r1:Авдалово/627-255-3/1764/birth/m5/father", "semen_savelevich"),
       mention("r1:Авдалово/627-255-10/1769/birth/m2/father", "semen_savelevich"),
       mention("r1:Журавкино/12-1-229/1795/household/59/member1", "semen_savelevich"))

person("agafja_maksimovna",
       mention("r1:Журавкино/350-2-1074/1762/household/61/member2", "agafja_maksimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/59/member2", "agafja_maksimovna"))

person("illarion_daniilovich",
       mention("r1:Журавкино/57-6-76/1811/marriage/6/groom", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f11/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m5/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m9/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m13/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f6/father", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m5/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m10/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/5/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/10/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m10/father", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m25/father", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m34/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m3/father", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/3/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/13/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/17/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m11/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/3/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/4/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f28/father", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f11/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m11/relative1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-402/1831/death/f17/relative1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/3/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/2/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/8/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f20/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f22/father", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f15/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m15/father", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/1/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f1/godfather", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/6/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/8/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/9/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/2/witness1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f9/father", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-181/1838/death/f7/relative1", "ilarion_daniilovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m13/relative1", "ilarion_daniilovich"),
       name=Name(aliases=["Илларион"]))

person("fedot_leontievich",
       mention("r1:Журавкино/350-2-1071/1745/household/32/member2", "fedot_leontievich"),
       mention("r1:Журавкино/350-2-1074/1762/household/32/member2", "fedot_leontievich"),
       mention("r1:Журавкино/12-1-229/1795/household/33/member1", "fedot_leontievich"),
       implied("r1:Журавкино/12-1-1385/1834/household/86", "head", "ivan_fedotovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/96", "head", "kuzma_fedotovich"))

person("nikifor_nestorovich",
       mention("r1:Авдалово/627-298-17/1784/birth/m7/child", "nikifor_nestorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/49/member16", "nikifor_nestorovich"),
       mention("r1:Журавкино/57-6-45/1803/marriage/4/groom", "nikifor_nestorovich"),
       mention("r1:Журавкино/57-6-63/1806/death/m5/relative1", "nikifor_nestorovich"))

# ai: Родился около 1764 года: так по ревизии 1795 года и венчанию 1784-го. В записи о смерти 1814
# ai: года от возраста видна только первая цифра, «4», вторая закрыта корешком; вероятно, там «49».
person("taras_dmitrievich",
       mention("r1:Авдалово/627-298-17/1784/marriage/4/groom", "taras_dmitrievich"),
       mention("r1:Журавкино/12-1-229/1795/household/28/member4", "taras_dmitrievich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m17/father", "taras_dmitrievich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m5/father", "taras_dmitrievich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m1/father", "taras_dmitrievich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m21/father", "taras_dmitrievich"),
       mention("r1:Журавкино/57-1-393/1814/death/m3/deceased", "taras_dmitrievich"),
       implied("r1:Журавкино/12-1-1385/1834/household/7", "head", "vasilij_tarasovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/7", "head", "vasilij_tarasovich"))

person("anisja_vasilevna",
       mention("r1:Журавкино/627-298-30/1794/marriage/2/bride", "anisja_vasilevna"),
       mention("r1:Журавкино/12-1-229/1795/household/11/member16", "anisja_vasilevna"))

person("evgenija_andreevna_neveshkina",
       mention("r1:Журавкино/57-6-153/1833/birth/f27/child", "evgenija_andreevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/62/member8", "evgenija_andreevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/70/member7", "evgenija_andreevna"))

person("mefodij_emeljanovich",
       mention("r1:Журавкино/627-298-30/1794/birth/m7/child", "mefodij_emeljanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/29/member12", "mefodij_emeljanovich"),
       mention("r1:Журавкино/57-6-79а/1812/marriage/4/groom", "neofit_emeljanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m6/father", "neofit_emeljanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f45/father", "neofit_emeljanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m39/godfather", "mefodij_emeljanovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m24/deceased", "mefodij_emeljanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/61/member2", "nefed_emeljanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member19", "nefed_emeljanovich"),
       name=Name(aliases=["Неофит", "Нефед"]))

person("emeljan_vasilevich",
       mention("r1:Авдалово/627-298-17/1784/birth/m8/father", "emeljan_vasilevich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m7/father", "emeljan_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/29/member4", "emeljan_vasilevich"),
       mention("r1:Журавкино/57-6-36/1801/birth/f3/father", "emeljan_vasilevich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m8/godfather", "emeljan_vasilevich"),
       mention("r1:Журавкино/57-1-394/1815/marriage/1/witness1", "emeljan_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/11/witness1", "emeljan_vasilevich"),
       mention("r1:Журавкино/57-6-153/1833/death/m3/deceased", "emeljan_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/61/member1", "emeljan_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member20", "emeljan"))

person("vasilisa_feodosievna",
       mention("r1:Журавкино/12-1-229/1795/household/46/member9", "vasilisa_feodosievna"),
       mention("r1:Журавкино/57-6-45/1803/marriage/6/bride", "vasilisa_feodosievna"))

person("semen_feodosievich",
       mention("r1:Авдалово/627-298-17/1784/birth/m13/child", "semen_feodosievich"),
       mention("r1:Журавкино/12-1-229/1795/household/46/member6", "semen_feodosievich"),
       mention("r1:Журавкино/57-6-134/1830/death/m22/deceased", "semen_feodosievich"))

person("potap_timofeevich",
       mention("r1:Журавкино/57-6-90/1816/birth/m23/child", "potap_timofeevich"),
       mention("r1:Журавкино/57-6-102/1821/death/m2/deceased", "potap_timofeevich"))

person("ivan_feodosievich",
       mention("r1:Журавкино/12-1-229/1795/household/46/member7", "ivan_feodosievich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m4/godfather", "ivan_feodosievich"),
       mention("r1:Журавкино/57-6-68/1809/marriage/2/groom", "ivan_feodosievich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f10/father", "ivan_feodosievich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m16/godfather", "ivan_feodosievich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m9/father", "ivan_feodosievich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m6/godfather", "ivan_feodosievich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f28/father", "ivan_feodosievich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m22/godfather", "ivan_feodosievich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f13/father", "ivan_feodosievich"),
       mention("r1:Журавкино/57-6-118/1826/death/f11/relative1", "ivan_feodosievich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m42/father", "ivan_feodosievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/27/member2", "ivan_feodosievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/30/member1", "ivan_feodosievich"))

person("irina_ivanovna_2",
       mention("r1:Журавкино/57-1-391/1810/marriage/5/bride", "irina_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m27/mother", "irina_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/27/member5", "irina"),
       mention("r1:Журавкино/12-1-1767/1850/household/30/member4", "irina_ivanovna"))

person("iakim_feodosievich",
       mention("r1:Журавкино/12-1-229/1795/household/46/member8", "iakim_feodosievich"),
       mention("r1:Журавкино/57-1-391/1810/marriage/5/groom", "iakim_feodosievich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m19/father", "iakim_feodosievich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m8/father", "iakim_feodosievich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m18/father", "iakim_feodosievich"),
       mention("r1:Журавкино/57-6-118/1826/death/m9/relative1", "iakim_feodosievich"),
       mention("r1:Журавкино/57-1-400/1828/death/m14/relative1", "iakim_feodosievich"),
       mention("r1:Журавкино/57-1-400/1828/death/m15/relative1", "iakim_feodosievich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m27/father", "iakim_feodosievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/27/member4", "iakim_feodosievich"),
       mention("r1:Журавкино/57-6-172/1837/death/m10/relative1", "iakim_feodosievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/30/member2", "iakim_feodosievich"))

person("feodosij_terentievich",
       mention("r1:Журавкино/350-2-1074/1762/household/42/member3", "feodosij_terentevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m13/father", "feodosij_sergeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/46/member1", "feodosij_terentevich"),
       mention("r1:Журавкино/57-6-100/1820/death/m4/deceased", "feodosij_terentevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/27/member1", "feodosij_terentevich"),
       implied("r1:Журавкино/12-1-1767/1850/household/30", "head", "ivan_feodosievich"),
       name=Name(patronymic="Терентиевич", aliases=["Сергеевич"]),
       reject=[Reject(Name(patronymic="Терентьевич"))])

person("filipp_arhippovich",
       mention("r1:Журавкино/57-6-40а/1802/birth/m8/child", "filipp_arhippovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/7/member4", "filipp_arhippovich"),
       mention("r1:Журавкино/57-6-96/1818/marriage/3/groom", "filipp_arhippovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m49/father", "filipp_arhippovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m6/godfather", "filipp_arhippovich"),
       mention("r1:Журавкино/57-6-134/1830/death/m10/relative1", "filipp_arhippovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m24/father", "filipp_arhippovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3в/member6", "filipp_arhippovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m13/father", "filipp_arhippovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m25/godfather", "filipp_arhippovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m3/relative1", "filipp_arhippovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m1/father", "filipp_arhippovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m25/godfather", "filipp_arhippovich"))

person("darja_ivanovna",
       mention("r1:Журавкино/57-6-114/1824/birth/f13/child", "darja_ivanovna"),
       mention("r1:Журавкино/57-6-118/1826/death/f11/deceased", "darja_ivanovna"))

person("arhipp_ivanovich",
       mention("r1:Журавкино/1049-10-85/1799/birth/m3/godfather", "arhipp_ivanovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m8/father", "arhipp_ivanovich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m8/father", "arhipp_ivanovich"),
       mention("r1:Журавкино/57-6-52/1805/death/m10/deceased", "arhipp_ivanovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/7/member2", "arhipp_ivanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3в/member11", "arhipp_ivanovich"))

person("akilina_ivanovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f28/child", "akilina_ivanovna"),
       mention("r1:Журавкино/57-1-400/1828/death/f10/deceased", "akilina_ivanovna"))

person("anna_semenovna",
       mention("r1:Журавкино/627-298-30/1794/marriage/4/bride", "anna_semenovna"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member17", "anna_semenovna"),
       mention("r1:Журавкино/12-1-229/1795/household/59/member5", "anna_semenovna"))

person("praskovja_sergeevna",
       mention("r1:Авдалово/627-298-17/1784/marriage/4/bride", "praskovja_sergeevna"),
       mention("r1:Журавкино/12-1-229/1795/household/28/member10", "praskovja_sergeevna"),
       mention("r1:Журавкино/12-1-229/1795/household/60/member3", "praskovja_sergeevna"))

person("natalija_avraamovna",
       mention("r1:Авдалово/627-255-24/1778/birth/f19/child", "natalja_avraamovna"),
       mention("r1:Журавкино/12-1-229/1795/household/49/member7", "natalja_avraamovna"))

person("evdokija_vasilevna_rs27_1795",
       mention("r1:Журавкино/12-1-229/1795/household/27/member10", "evdokija_vasilevna"))

person("georgij_grigorevich_barmin",
       mention("r1:Журавкино/57-6-76/1811/birth/m17/child", "georgij_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member17", "egor_grigorevich"),
       name=Name(aliases=["Егор"]))

person("ivan_fedorovich_barmin",
       mention("r1:Журавкино/350-2-1074/1762/household/17/member4", "ivan_fedorovich"),
       mention("r1:Журавкино/627-298-30/1794/birth/f6/father", "ivan_fedorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/17/member4", "ivan_fedorovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m1/father", "ivan_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member1", "ivan_fedorovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/38", "head", "perfil_ivanovich"))

person("melanija_mihajlovna",
       mention("r1:Журавкино/57-6-100/1820/marriage/9/bride", "melanija_mihajlovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/m17/godmother", "melanija_mihajlovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m17/mother", "melanija_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member5", "melanija"),
       mention("r1:Журавкино/57-1-404/1835/birth/f4/mother", "melanija_mihajlovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f25/mother", "melanija_mihajlovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f34/mother", "melanija_mihajlovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/63/member6", "melanija_mihajlovna"))

person("arhipp_petrovich",
       mention("r1:Журавкино/57-6-90/1816/birth/m16/child", "arhipp_petrovich"),
       mention("r1:Журавкино/57-1-395/1817/death/m4/deceased", "arhipp_petrovich"))

person("averkij_ivanovich",
       mention("r1:Журавкино/57-6-114/1824/birth/m32/child", "averkij_ivanovich"),
       mention("r1:Журавкино/57-6-114/1824/death/m11/deceased", "averkij_ivanovich"))

person("averkij_prokofevich",
       mention("r1:Журавкино/57-6-63/1806/birth/m17/child", "averkij_prokopievich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/1/member6", "averkij_prokopievich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/3/member6", "averkij_prokopievich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m44/father", "averkij_prokopievich"),
       mention("r1:Журавкино/57-1-400/1828/death/m10/relative1", "averkij_prokopievich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f31/father", "averkij_prokopievich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/5/member5", "averkij_prokopievich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f20/godfather", "averkij_prokopievich"),
       name=Name(aliases=["Прокофьевич"]))

person("dmitrij_gavriilovich",
       mention("r1:Журавкино/57-6-80/1813/birth/m11/godfather", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-1-393/1814/marriage/2/groom", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m8/father", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-6-102/1821/death/m1/relative1", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m6/father", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m36/father", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m3/relative1", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m16/father", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f35/father", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m33/father", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member6", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m5/relative1", "dmitrij_gavriilovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member3", "dmitrij_gavriilovich"))

person("marija_ivanovna",
       mention("r1:Журавкино/57-6-96/1818/birth/f10/child", "marija_ivanovna"),
       mention("r1:Журавкино/57-1-396/1819/death/f2/deceased", "marija_ivanovna"))

person("ivan_feofilaktovich",
       mention("r1:Журавкино/57-6-52/1805/birth/f19/father", "ivan_feofilaktovich"),
       mention("r1:Журавкино/12-1-434;part-1/1811/household/4/member2", "ivan_feofilaktovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f10/father", "ivan_feofilaktovich"),
       mention("r1:Журавкино/57-1-396/1819/death/f2/relative1", "ivan_feofilaktovich"))

person("feofilakt_sevastjanovich",
       mention("r1:Журавкино/12-1-434;part-1/1811/household/4/member1", "feofilakt_sevastjanovich"),
       mention("r1:Журавкино/57-6-96/1818/death/m18/deceased", "feofilakt_sevastjanovich"))

person("mihail_andreevich",
       mention("r1:Журавкино/12-1-434;part-1/1811/household/6/member1", "mihail_andreevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m7/godfather", "mihail_andreevich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/2/groom", "mihail_andreevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m3/godfather", "mihail_andreevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f14/father", "mihail_andreevich"),
       mention("r1:Журавкино/57-6-124/1827/death/f11/relative1", "mihail_andreevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f36/father", "mihail_andreevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f1/father", "mihail_andreevich"),
       fixed=[Residence("Авдалово")])

person("marija_mihajlovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f14/child", "mavra_mihajlovna"),
       mention("r1:Журавкино/57-6-124/1827/death/f11/deceased", "marija_mihajlovna"),
       name=Name(given="Мария", aliases=["Марва"]))

person("efim_petrovich",
       mention("r1:Авдалово/627-298-17/1784/birth/m6/godfather", "efim_petrovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m5/godfather", "efim_petrovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m10/godfather", "efim_petrovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/1/member2", "efim_petrovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m10/father", "efim_petrovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f17/father", "efim_petrovich"))

person("anton_evdokimovich",
       mention("r1:Журавкино/12-1-434;part-1/1811/household/7/member1", "anton_evdokimovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m12/godfather", "anton_evdokimovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/8/groom", "anton_evdokimovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m4/father", "anton_evdokimovich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/1/witness2", "anton_evdokimovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2а/member1", "anton_evdokimovich"))

person("vasilij_zaharovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/8/member1", "vasilij_zaharovich"),
       mention("r1:Журавкино/57-6-76/1811/death/m4/deceased", "vasilij_zaharovich"))

person("jakov_vasilevich",
       mention("r1:Журавкино/57-6-40а/1802/birth/m8/godfather", "jakov_vasilevich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m15/father", "jakov_vasilevich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/8/member3", "jakov_vasilevich"),
       mention("r1:Журавкино/57-6-96/1818/death/m6/deceased", "jakov_vasilevich"))

person("mitrofan_jakovlevich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/8/member8", "mitrofan_jakovlevich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/5/groom", "mitrofan_jakovlevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m18/father", "mitrofan_jakovlevich"),
       mention("r1:Журавкино/57-6-134/1830/death/m12/relative1", "mitrofan_jakovlevich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/2/witness1", "mitrofan_jakovlevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m14/father", "mitrofan_jakovlevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1г/member1", "mitrofan_jakovlevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/14/witness2", "mitrofan_jakovlevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m3/father", "mitrofan_jakovlevich"))

person("ekaterina_ivanovna_2",
       mention("r1:Журавкино/57-1-395/1817/marriage/5/bride", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m14/mother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1г/member3", "ekaterina"),
       mention("r1:Журавкино/57-6-181/1838/birth/m3/mother", "ekaterina_ivanovna"))

person("ivan_mitrofanovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m18/child", "ivan_mitrofanovich"),
       mention("r1:Журавкино/57-6-134/1830/death/m12/deceased", "ivan_mitrofanovich"))

person("efrem_vasilevich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/8/member2", "efrem_vasilevich"),
       mention("r1:Журавкино/57-6-114/1824/death/m8/deceased", "efrem_vasilevich"))

person("ivan_efremovich",
       mention("r1:Журавкино/1049-10-85/1799/birth/m10/father", "ivan_efremovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/f4/father", "ivan_efremovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f9~b/father", "ivan_efremovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m2/father", "ivan_efremovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m8/godfather", "ivan_efremovich"),
       mention("r1:Журавкино/57-6-68/1809/death/m13/deceased", "ivan_efremovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/8/member4", "ivan_efremovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1к/member11", "ivan_efremovich"))

person("savelij_ivanovich",
       mention("r1:Журавкино/57-6-68/1809/birth/m2/child", "savva_ivanovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/8/member7", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/10/groom", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m49/godfather", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m1/father", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m24/godfather", "savva_ivanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1к/member4", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m34/father", "savva_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m42/father", "savva_ivanovich"),
       name=Name(given="Савелий", aliases=["Савва"]))

person("sergej_egorovich",
       mention("r1:Журавкино/350-2-1071/1745/household/2/member1", "sergej_egorovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/2/member1", "sergej_egorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member1", "sergej_egorovich"))

person("moisej_sergeevich",
       mention("r1:Журавкино/350-2-1071/1745/household/2/member2", "moisej_sergeevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/2/member3", "moisej_sergeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member7", "moisej_sergeevich"))

person("anna_semenovna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member8", "anna_semenovna"),
       mention("r1:Авдалово/281-1-31/1793/death/f1/deceased", "anna_semenovna"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member6", "anna_semenovna"))

person("sergej_egorovich_2",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/4/member2", "sergej_egorovich"),
       mention("r1:Журавкино/57-6-96/1818/marriage/3/witness2", "sergej_egorovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f17/father", "sergej_egorovich"),
       mention("r1:Журавкино/57-1-396/1819/death/m4/deceased", "sergej_egorovich"),
       mention("r1:Журавкино/57-1-396/1819/death/f11/relative1", "sergej_egorovich"))

person("matrona_sergeevna",
       mention("r1:Журавкино/57-6-96/1818/birth/f17/child", "matrona_sergeevna"),
       mention("r1:Журавкино/57-1-396/1819/death/f11/deceased", "matrona_sergeevna"))

person("savelij_egorovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/4/member3", "savelij_egorovich"),
       mention("r1:Журавкино/57-1-393/1814/marriage/3/groom", "savelij_egorovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f13/father", "savelij_egorovich"),
       mention("r1:Журавкино/57-1-395/1817/death/f6/relative1", "savelij_egorovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f9/father", "savelij_georgievich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/3/witness2", "savelij_egorovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f17/father", "savelij_egorovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m13/father", "savelij_egorovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f21/father", "savelij_egorovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m2/father", "savelij_egorovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/7б/member1", "savelij_egorovich"),
       name=Name(patronymic="Георгиевич", aliases=["Егорович"]))

person("feodora_savelievna",
       mention("r1:Журавкино/57-6-90/1816/birth/f13/child", "feodora_savelevna"),
       mention("r1:Журавкино/57-1-395/1817/death/f6/deceased", "feodora_savelevna"))

person("roman_fedotovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/6/member2", "roman_fedotovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/5/witness1", "roman_fedotovich"))

person("petr_romanovich",
       mention("r1:Журавкино/57-6-63/1807/marriage/2/groom", "petr_romanovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/6/member4", "petr_romanovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m1/father", "petr_romanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/7а/member1", "petr_romanovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m7/deceased", "petr_romanovich"))

person("pavel_romanovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/6/member3", "pavel_romanovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m4/father", "pavel_romanovich"),
       mention("r1:Журавкино/57-1-393/1814/death/m5/relative1", "pavel_romanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m1/father", "pavel_romanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/11/member1", "pavel_romanovich"))

person("pavel_petrovich",
       mention("r1:Журавкино/57-6-68/1809/death/m8/deceased", "pavel_petrovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/5/member2", "pavel_petrovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/6в/member7", "pavel_petrovich"))

person("moisej_pavlovich",
       mention("r1:Журавкино/57-6-40а/1802/marriage/5/groom", "moisej_pavlovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/f8/father", "moisej_pavlovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/5/member4", "moisej_pavlovich"),
       mention("r1:Журавкино/57-1-393/1814/death/m8/relative1", "moisej_pavlovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f13/father", "moisej_pavlovich"),
       mention("r1:Журавкино/57-6-102/1821/death/m10/relative1", "moisej_pavlovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m31/father", "moisej_pavlovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f32/father", "moisej_pavlovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m15/deceased", "moisej_pavlovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/6в/member6", "moisej"))

person("ivan_pavlovich",
       mention("r1:Журавкино/57-6-80/1813/birth/m4/child", "ivan_pavlovich"),
       mention("r1:Журавкино/57-1-393/1814/death/m5/deceased", "ivan_pavlovich"))

person("jakov_makarovich",
       mention("r1:Журавкино/3-1-16/1745/household/7/member2", "jakov_makarovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/9/member1", "jakov_makarovich"),
       mention("r1:Журавкино/57-6-79а/1812/death/m2/deceased", "jakov_makarovich"))

person("ivan_nikiforovich",
       mention("r1:Журавкино/3-1-16/1745/household/4/member2", "ivan_nikiforovich"),
       mention("r1:Журавкино/57-6-65/1808/death/m3/deceased", "ivan_nikiforovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/7/member1", "ivan_nikiforovich"))

person("glikerija_timofeevna",
       mention("r1:Журавкино/57-6-96/1818/marriage/3/bride", "glikerija_timofeevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m24/mother", "glikerija_timofeevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/3в/member10", "glikerija"),
       mention("r1:Журавкино/57-1-404/1835/birth/m13/mother", "glikerija_timofeevna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m1/mother", "glikerija_timofeevna"))

person("evgraf_filippovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m49/child", "evgraf_filippovich"),
       mention("r1:Журавкино/57-6-134/1830/death/m10/deceased", "evgraf_filippovich"))

person("maksim_sergeevich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/2/member5", "maksim_sergeevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/2/member6", "maksim_sergeevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/f5/father", "maksim_sergeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member4", "maksim_sergeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/81/member1", "maksim_sergeevich"))

person("fedot_fedotovich",
       mention("r1:Авдалово/627-298-17/1784/death/f3/relative1", "fedot_fedotovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/6/member1", "fedot_fedotovich"),
       mention("r1:Журавкино/57-6-80/1813/death/m6/deceased", "fedot_fedotovich"))

person("fedor_jakovlevich",
       mention("r1:Журавкино/3-1-16/1745/household/1/member6", "fedor_jakovlevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m4/godfather", "fedor_jakovlevich"),
       mention("r1:Журавкино/57-6-36/1801/birth/f4/father", "fedor_jakovlevich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/3/member1", "fedor_jakovlevich"),
       mention("r1:Журавкино/57-6-76/1811/death/m5/deceased", "fedor_jakovlevich"))

person("evgenija_denisovna",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member13", "evgenija_denisovna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/11/bride", "evgenija_denisovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m6/mother", "evgenija_denisovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/7а/member6", "evgenija"))

person("aleksej_timofeevich",
       mention("r1:Журавкино/57-6-105/1822/marriage/11/groom", "aleksej_timofeevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m6/father", "aleksej_timofeevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/7а/member2", "aleksej_petrovich"),
       name=Name(aliases=["Петрович"]))

person("elisej_sergeevich",
       mention("r1:Журавкино/350-2-1071/1745/household/2/member4", "elisej_sergeevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/2/member5", "elisej_sergeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member3", "elisej_sergeevich"),
       mention("r1:Журавкино/57-1-393/1814/death/m4/deceased", "elisej_sergeevich"))

person("arhipp_arhippovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/7/member5", "arhipp_arhippovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/6/groom", "arhipp_arhippovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m51/father", "arhipp_arhippovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m28/father", "arhipp_arhippovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4а/member1", "arhipp_arhippovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m18/father", "arhipp_arhippovich"),
       mention("r1:Журавкино/57-6-225/1841/birth/m24/father", "arhipp_arhippovich"))

person("sofja_gavriilovna",
       mention("r1:Журавкино/57-6-105/1822/marriage/6/bride", "sofja_gavriilovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m28/mother", "sofja_gavriilovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/4а/member3", "sofja"),
       mention("r1:Журавкино/57-6-172/1837/birth/m18/mother", "sofja_gavriilovna"),
       mention("r1:Журавкино/57-6-225/1841/birth/m24/mother", "sofja_gavriilovna"))

person("sisoj_perfilovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m16/child", "sisoj_perfilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/61/member11", "sisoj_perfilovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member3", "sisoj_perfilovich"))

person("grigorij_averkievich",
       mention("r1:Журавкино/57-6-124/1827/birth/m44/child", "grigorij_averkievich"),
       mention("r1:Журавкино/57-1-400/1828/death/m10/deceased", "grigorij_averkievich"))

person("ieronim_matveevich",
       mention("r1:Журавкино/57-6-96/1818/birth/m15/child", "ieronim_matveevich"),
       mention("r1:Журавкино/57-6-114/1824/death/m6/deceased", "ieronim_matveevich"))

person("isaakij_dmitrievich",
       mention("r1:Журавкино/57-6-100/1820/birth/m8/child", "isaakij_dmitrievich"),
       mention("r1:Журавкино/57-6-102/1821/death/m1/deceased", "isaakij_dmitrievich"))

person("isaakij_kornilievich",
       mention("r1:Журавкино/57-6-105/1822/birth/m11/child", "isaakij_kornilievich"),
       mention("r1:Журавкино/57-1-397/1823/death/m4/deceased", "isaakij_kornilievich"))

person("vassa_spiridonovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f16/child", "vassa_spiridonovna"),
       mention("r1:Журавкино/57-6-148/1832/death/f13/deceased", "vassa_spiridonovna"))

person("varvara_maksimovna",
       mention("r1:Журавкино/627-298-30/1794/marriage/3/bride", "varvara_maksimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member17", "varvara_maksimovna"),
       fixed=[Residence("Пичевка")])

person("trofim_emeljanovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m10/child", "trofim_emeljanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/13/member4", "trofim_emeljanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/13/member4", "trofim_emeljanovich"))

person("timofej_leontievich",
       mention("r1:Журавкино/627-298-30/1794/marriage/3/groom", "timofej_leontievich"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member6", "timofej_leontievich"))

person("iosif_titovich",
       mention("r1:Журавкино/1049-10-85/1799/marriage/1/groom", "iosif_titovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m1/father", "iosif_titovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m6/father", "iosif_titovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/14/member2", "iosif_kitaevich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/2/member2", "iosif_kitaevich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m9/godfather", "iosif_titovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m14/father", "iosif_titovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member2", "iosif_kitaevich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/2/witness1", "iosif_titovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m19/father", "iosif_titovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m12/father", "iosif_titovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f31/father", "iosif_titovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f4/father", "iosif_titovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f23/godfather", "iosif_titovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member2", "iosif_kitaevich"),
       name=Name(aliases=["Китаев", "Китаевич"]),
       fixed=[Birth(Date(1785, circa=True))])

person("agrippina_grigorevna",
       mention("r1:Журавкино/57-6-131/1829/marriage/1/bride", "agrippina_grigorevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f16/mother", "agrippina_grigorevna"))

person("agafja_egorovna",
       mention("r1:Журавкино/57-6-76/1811/birth/f1/child", "agafja_egorovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f29/deceased", "agafja_egorovna"))

# ai: Жена Петра Яковлевича: в ревизии 1816 года «Агафья», в ревизии 1834-го «Аграфена».
person("agafja_1791",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/10/member3", "agafja"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/7/member2", "agrippina"))

person("matrona_fedotovna",
       mention("r1:Журавкино/1049-10-85/1799/marriage/1/bride", "matrona_fedotovna"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member8", "matrona"),
       mention("r1:Журавкино/57-1-395/1817/birth/f1/godmother", "matrona_fedotovna"),
       mention("r1:Журавкино/57-6-148/1832/death/f3/deceased", "matrona_fedotovna"))

person("longin_platonovich",
       mention("r1:Журавкино/57-6-80/1813/birth/m18/child", "longin_platonovich"),
       mention("r1:Журавкино/57-1-394/1815/death/m8/deceased", "longin_platonovich"))

person("sisoj_petrovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m25/child", "sisoj_petrovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m9/deceased", "sisoj_petrovich"))

person("petr_moiseevich",
       mention("r1:Журавкино/57-6-68/1809/birth/f7/father", "petr_moiseevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/5/member8", "petr_moiseevich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m9/father", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/4/witness3", "petr_moiseevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member9", "petr_moiseevich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/3/witness2", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f20/father", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m10/godfather", "petr_moiseevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f11/father", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m25/godfather", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-118/1826/death/f14/relative1", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m25/father", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f28/godfather", "petr_moiseevich"),
       mention("r1:Журавкино/57-1-402/1831/death/m9/relative1", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f22/godfather", "petr_moiseevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/12/member1", "petr_moiseevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m15/godfather", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/1/witness2", "petr_moiseevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f9/godfather", "petr_moiseevich"))

person("miron_iakimovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m18/child", "miron_iakimovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m9/deceased", "miron_iakimovich"))

person("matvej_timofeevich",
       mention("r1:Журавкино/57-1-395/1817/marriage/6/witness1", "matvej_timofeevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m15/father", "matvej_timofeevich"),
       mention("r1:Журавкино/57-6-114/1824/death/m6/relative1", "matvej_timofeevich"),
       mention("r1:Журавкино/57-6-114/1824/marriage/2/witness2", "matvej_timofeevich"))

person("markell_alekseevich",
       mention("r1:Журавкино/57-1-396/1819/birth/m25/child", "markell_alekseevich"),
       mention("r1:Журавкино/57-6-100/1820/death/m1/deceased", "markell_alekseevich"))

# ai: Дочь Филиппа Евдокимовича Шерова и Анастасии Меркуловны: родилась 1.11.1841 (женская № 39), в
# ai: ревизии 1850 года (двор 24) ей «10» лет. Ревизия прибавляет ей год; другой Прасковьи у Филиппа
# ai: нет.
person("praskovja_filippovna_sherova",
       mention("r1:Журавкино/57-6-225/1841/birth/f39/child", "praskovja_filippovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member18", "praskovja_filippovna"))

person("jakov_nikitich",
       mention("r1:Журавкино/12-1-229/1795/household/23/member24", "jakov_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/79/member1", "jakov_nikitich"),
       mention("r1:Журавкино/12-1-1767/1850/household/89/member1", "jakov_nikitich"))

person("matvej_gavriilovich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m14/father", "matvej_vasilevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f18/father", "matvej_gavriilovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/13/member2", "matvej_gavriilovich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/1/member2", "matvej_gavriilovich"),
       mention("r1:Журавкино/12-1-688/1816/household/5/member2", "matvej_gavriilovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/6/witness3", "matvej_gavriilovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4г/member1", "matvej_gavriilovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4/member1", "matvej_gavriilovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m8/deceased", "matvej_gavriilovich"),
       reject=[Reject(Name(patronymic="Васильевич"))])

person("arhipp_gavriilovich",
       mention("r1:Авдалово/627-255-15/1773/birth/m3/child", "arhipp_gavriilovich"),
       mention("r1:Журавкино/12-1-229/1795/household/55/member5", "arhipp_gavriilovich"))

person("praskovja_ivanovna",
       mention("r1:Журавкино/57-6-63/1806/marriage/1/bride", "praskovja_ivanovna"))

person("ulita_artemievna",
       mention("r1:Журавкино/350-2-1074/1762/household/22/member12", "iulitta_artemievna"),
       mention("r1:Авдалово/627-255-15/1773/marriage/4/bride", "iulitta_artemievna"),
       mention("r1:Журавкино/12-1-229/1795/household/4/member10", "iulitta_artemievna"))

person("efimija_fominichna",
       mention("r1:Журавкино/350-2-1074/1762/household/28/member5", "efimija_fominichna"),
       mention("r1:Журавкино/12-1-229/1795/household/27/member2", "efimija_fominichna"),
       fixed=[Residence("Журавкино")])

person("matrona_dmitrievna",
       mention("r1:Журавкино/350-2-1074/1762/household/32/member4", "matrona_dmitrievna"),
       mention("r1:Журавкино/12-1-229/1795/household/33/member2", "matrona_dmitrievna"))

person("elena_fedotovna",
       mention("r1:Журавкино/12-1-229/1795/household/33/member6", "elena_fedotovna"))

person("demid_ivanovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m31/child", "demid_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m1/deceased", "demid_ivanovich"))

person("ivan_uljanovich",
       mention("r1:Журавкино/57-6-65/1808/marriage/5/groom", "ivan_julianovich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/6/member6", "ivan_julianovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f1/father", "ivan_julianovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/f1/father", "ivan_julianovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member9", "ivan_julianovich"),
       mention("r1:Журавкино/57-1-396/1819/death/f8/relative1", "ivan_julianovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f19/father", "ivan_julianovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m2/father", "ivan_julianovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m31/father", "ivan_julianovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m1/relative1", "ivan_julianovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m29/father", "ivan_julianovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/6/member6", "ivan_julianovich"),
       fixed=[Name(aliases=["Ульянович"])])

person("demid_ivanovich_2",
       mention("r1:Журавкино/1049-10-85/1799/birth/f1/father", "demid_ivanovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/f1/father", "demid_ivanovich"))

person("terentij_iakimovich",
       mention("r1:Журавкино/12-1-229/1795/household/11/member5", "terentij_iakimovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m5/godfather", "terentij_iakimovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m11/godfather", "terentij_iakimovich"),
       mention("r1:Журавкино/1049-10-90/1800/birth/m3/godfather", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m8/godfather", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-40а/1801/birth/m1/godfather", "terentij_iakimovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m17/godfather", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m8/godfather", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m18/godfather", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m3/godfather", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/1/witness1", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/3/witness1", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/13/witness1", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/1/witness1", "terentij_iakimovich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/2/witness1", "terentij_iakimovich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/3/witness1", "terentij_iakimovich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/4/witness1", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/3/witness1", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/15/witness1", "terentij_iakimovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m3/deceased", "terentij_iakimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member1", "terentij_iakimovich"))

person("zinovija_filippovna",
       mention("r1:Журавкино/57-6-76/1811/marriage/1/bride", "zinovija_meeva"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member3", "zinovija"),
       mention("r1:Журавкино/12-1-1767/1850/household/19/member7", "zinovija_filippovna"),
       reject=[Reject(Name(patronymic="?меева"))])

person("evdokija_pavlovna",
       mention("r1:Журавкино/57-6-134/1830/birth/f24/child", "evdokija_pavlovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f19/deceased", "evdokija_pavlovna"))

person("vasilij_pavlovich",
       mention("r1:Журавкино/57-6-96/1818/birth/m1/child", "vasilij_pavlovich"),
       mention("r1:Журавкино/57-1-396/1819/death/m14/deceased", "vasilij_pavlovich"))

person("vassa_ivanovna",
       mention("r1:Журавкино/57-1-402/1831/birth/m38/godmother", "vassa_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/6/bride", "vassa_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f19/mother", "vassa_ivanovna"))

person("ivan_kuzmich_2",
       mention("r1:Журавкино/57-1-400/1828/birth/m13/child", "ivan_kuzmich"),
       mention("r1:Журавкино/12-1-1385/1834/household/68/member8", "ivan_kuzmich"),
       mention("r1:Журавкино/12-1-1767/1850/household/78/member3", "ivan_kuzmich"),
       fixed=[Birth(Date(1828, 2, 15))])

person("ivan_kuzmich_4",
       mention("r1:Журавкино/57-6-118/1826/birth/f20/father", "ivan_kuzmich"),
       mention("r1:Журавкино/57-6-124/1827/death/f18/relative1", "ivan_kuzmich"))

person("ivan_kuzmich_5",
       mention("r1:Журавкино/57-6-105/1822/birth/f15/father", "ivan_kuzmich"),
       mention("r1:Журавкино/57-6-118/1826/death/f7/relative1", "ivan_kuzmich"))

person("konstantin_perfilovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m10/child", "konstantin_perfilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/21/member12", "konstantin_perfilovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member5", "konstantin_perfilovich"))

person("kondratij_artemievich",
       mention("r1:Журавкино/12-1-229/1795/household/22/member5", "kondratij_artemievich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m4/godfather", "kondratij_artemievich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m14/godfather", "kondratij_artemievich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m10/godfather", "kondratij_artemievich"),
       mention("r1:Журавкино/57-6-131/1829/death/m7/deceased", "kondratij_artemievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/74/member1", "kondratij_artemievich"))

person("pavel_grigorevich_2",
       mention("r1:Журавкино/57-6-36/1801/birth/m2/father", "pavel_grigorevich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/f3/father", "pavel_grigorevich"))

person("praskovja_fedorovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f19/child", "praskovja_fedorovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f39/deceased", "praskovja_fedorovna"))

# ai: Брат Феоктиста Перфиловича Челамеева: в обеих ревизиях, 1834 и 1850 годов, они живут в одном
# ai: дворе. В записях о самом Тимофее фамилии нет, она дана по брату, который назван «Челамеев» в
# ai: 1837 году.
person("timofej_perfilovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m10/child", "timofej_perfilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/21/member13", "timofej_perfilovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member7", "timofej_perfilovich"),
       known=[Known(Name(surname="Челамеев", aliases=["Челомеев"]), Death(Date(1851, 11, 21, range='after')))])

person("tit_kuzmich",
       mention("r1:Журавкино/350-2-1074/1762/household/26/member3", "tit_kuzmich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m4/father", "tit_kuzmich"),
       mention("r1:Журавкино/12-1-229/1795/household/25/member1", "tit_kuzmich"),
       mention("r1:Журавкино/1049-10-85/1799/death/m3/deceased", "tit_kuzmich"))

person("pelageja_ivanovna",
       mention("r1:Журавкино/57-6-105/1822/birth/f15/child", "pelageja_ivanovna"),
       mention("r1:Журавкино/57-6-118/1826/death/f7/deceased", "pelageja_ivanovna"))

person("ivan_dementievich",
       mention("r1:Журавкино/1049-10-85/1799/birth/m9/godfather", "ivan_dementievich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m8/godfather", "ivan_dementievich"),
       mention("r1:Журавкино/57-6-68/1809/death/m3/deceased", "ivan_dementievich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/9/member2", "ivan_dementievich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/7/member7", "ivan_dementievich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member13", "ivan_dementievich"))

person("glikerija_ivanovna",
       mention("r1:Журавкино/57-6-118/1826/birth/f20/child", "glikerija_ivanovna"),
       mention("r1:Журавкино/57-6-124/1827/death/f18/deceased", "glikerija_ivanovna"))

person("fevronija_simonovna",
       mention("r1:Журавкино/12-1-229/1795/household/36/member21", "fevronija_simonovna"),
       mention("r1:Журавкино/57-6-63/1806/birth/f6/godmother", "fevronija_simonovna"))

person("domna_fedorovna",
       mention("r1:Журавкино/57-6-63/1806/birth/f1/child", "domna_fedorovna"),
       mention("r1:Журавкино/57-6-63а/1807/death/f4/deceased", "domna_fedorovna"))

person("agafja_pavlovna",
       mention("r1:Журавкино/57-6-100/1820/birth/f5/child", "agafja_pavlovna"),
       mention("r1:Журавкино/57-6-100/1820/death/f7/deceased", "agafja_pavlovna"))

person("praskovja_iosifovna",
       mention("r1:Журавкино/12-1-229/1795/household/33/member15", "praskovja_iosifovna"))

person("varvara_ivanovna",
       mention("r1:Журавкино/12-1-229/1795/household/33/member17", "varvara_ivanovna"))

person("juliana_ivanovna",
       mention("r1:Журавкино/12-1-229/1795/household/33/member18", "juliana_ivanovna"))

person("nikifor_semenovich",
       mention("r1:Авдалово/627-255-10/1769/birth/m2/child", "nikifor_semenovich"),
       mention("r1:Журавкино/12-1-229/1795/household/59/member4", "nikifor_semenovich"),
       mention("r1:Журавкино/57-1-391/1810/death/m6/deceased", "nikifor_semenovich"))

person("konstantin_nikiforovich",
       mention("r1:Авдалово/627-255-24/1778/birth/m11/child", "konstantin_nikiforovich"),
       mention("r1:Журавкино/627-298-30/1794/marriage/4/groom", "konstantin_nikiforovich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member9", "konstantin_nikiforovich"))

person("evdokija_iakimovna",
       mention("r1:Журавкино/12-1-229/1795/household/53/member4", "evdokija_iakimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/59/member7", "evdokija_iakimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member2", "evdokija"))

person("praskovja_markovna",
       mention("r1:Журавкино/12-1-229/1795/household/59/member9", "praskovja_markovna"),
       mention("r1:Журавкино/57-6-40а/1802/marriage/3/bride", "praskovja_markovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member3", "praskovja"))

person("marina_maksimovna",
       mention("r1:Журавкино/12-1-229/1795/household/59/member10", "marina_maksimovna"))

person("stepanida_egorovna",
       mention("r1:Журавкино/12-1-229/1795/household/20/member9", "stepanida_egorovna"),
       mention("r1:Журавкино/12-1-229/1795/household/47/member4", "stepanida_egorovna"))

person("irina_dmitrievna",
       mention("r1:Журавкино/12-1-229/1795/household/28/member5", "irina_dmitrievna"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member26", "irina_dmitrievna"))

person("neonilla_ivanovna",
       mention("r1:Журавкино/12-1-229/1795/household/14/member8", "neonilla_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/death/f15/deceased", "neonilla_ivanovna"))

person("taras_dmitrievich_2",
       mention("r1:Журавкино/57-6-105/1822/birth/m6/child", "taras_dmitrievich"),
       mention("r1:Журавкино/57-6-118/1826/death/m3/deceased", "taras_dmitrievich"))

person("ekaterina_leontievna",
       mention("r1:Журавкино/350-2-1074/1762/household/4/member8", "ekaterina_leontievna"),
       mention("r1:Журавкино/12-1-229/1795/household/4/member6", "ekaterina_leontievna"),
       fixed=[Residence("Журавкино")])

person("ekaterina_fedorovna",
       mention("r1:Журавкино/12-1-229/1795/household/2/member12", "ekaterina_fedorovna"))

person("leontij_ivanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/4/member1", "leontij_ivanovich"),
       mention("r1:Авдалово/1049-12-4/1754/birth/m5/father", "leontij_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/4/member1", "leontij_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/4/member1", "leontij_ivanovich"),
       mention("r1:Журавкино/57-6-36/1800/death/m1/deceased", "leontij_ivanovich"))

person("irina_rodionovna",
       mention("r1:Журавкино/57-6-76/1811/marriage/6/bride", "irina_rodionovna"),
       mention("r1:Журавкино/57-6-100/1820/birth/f15/godmother", "irina_rodionovna"),
       mention("r1:Журавкино/57-6-114/1824/birth/f1/godmother", "irina_rodionovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f22/mother", "irina_rodionovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m15/mother", "irina_rodionovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f9/mother", "irina_rodionovna"))

person("ermolaj_ilarionovich",
       mention("r1:Журавкино/57-6-102/1821/birth/m10/child", "ermolaj_ilarionovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m11/deceased", "ermolaj_ilarionovich"))

person("vassa_ilarionovna",
       mention("r1:Журавкино/57-6-134/1830/birth/f28/child", "vassa_ilarionovna"),
       mention("r1:Журавкино/57-1-402/1831/death/f17/deceased", "vassa_ilarionovna"))

person("savelij_nikiforovich",
       mention("r1:Журавкино/350-2-1071/1745/household/20/member1", "savelij_nikiforovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/20/member1", "savelij_nikiforovich"),
       mention("r1:Журавкино/12-1-229/1795/household/20/member1", "savelij_nikiforovich"))

person("vasilij_savelievich",
       mention("r1:Журавкино/350-2-1071/1745/household/20/member2", "vasilij_savelevich"),
       mention("r1:Авдалово/1049-12-4/1754/birth/f7/father", "vasilij_savelevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/20/member2", "vasilij_savelevich"),
       mention("r1:Авдалово/627-255-18/1774/birth/m6/father", "vasilij_savvich"),
       mention("r1:Журавкино/12-1-229/1795/household/20/member2", "vasilij_savelevich"),
       mention("r1:Журавкино/627-298-32/1796/death/m4/deceased", "vasilij_savvich"),
       name=Name(aliases=["Саввич"]))

person("akilina_evstafievna",
       mention("r1:Журавкино/57-6-148/1832/birth/f12/mother", "akilina_evstafievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/31/member7", "akilina"),
       mention("r1:Журавкино/57-6-168/1836/death/f13/deceased", "akilina_faddeevna"),
       name=Name(aliases=["Фаддеевна"]))

person("avraam_semenovich",
       mention("r1:Журавкино/350-2-1074/1762/household/46/member3", "avraam_semenovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/f19/father", "avraam_semenovich"),
       mention("r1:Журавкино/12-1-229/1795/household/49/member3", "avraam_semenovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m22/father", "avraam_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member1", "avraam_semenovich"))

person("akindin_ivanovich",
       mention("r1:Журавкино/57-6-148/1832/birth/m31/child", "akindin_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/45/member4", "akindin_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/51/member3", "akindin_ivanovich"))

person("evdokija_neofitovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f45/child", "evdokija_mefodievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/61/member4", "evdokija_neofitovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f16/godmother", "evdokija_mefodievna"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member12", "evdokija_nefedovna"),
       name=Name(aliases=["Неофитовна", "Нефедовна"]))

person("feodul_dmitrievich",
       mention("r1:Журавкино/57-6-124/1827/birth/m16/child", "feodul_dmitrievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member9", "fedot_dmitrievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member5", "feodul_dmitrievich"),
       name=Name(aliases=["Федот"]))

person("gavriil_gavriilovich_boldankov",
       mention("r1:Авдалово/627-255-3/1764/birth/m2/child", "gavriil_gavriilovich"),
       mention("r1:Авдалово/627-298-12/1782/marriage/3/groom", "gavriil_gavriilovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/f3/father", "gavriil_gavriilovich"),
       mention("r1:Журавкино/12-1-229/1795/household/54/member4", "gavriil_gavriilovich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m4/father", "gavriil_gavriilovich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m13/godfather", "gavriil_gavriilovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m13/father", "gavriil_gavriilovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f8/father", "gavriil_gavriilovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m1/godfather", "gavriil_gavriilovich"),
       mention("r1:Журавкино/57-1-394/1815/marriage/1/witness2", "gavriil_gavriilovich"),
       mention("r1:Журавкино/57-6-105/1822/death/m6/deceased", "gavriil_gavriilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member1", "gavriil_gavriilovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/48", "head", "ivan_gavriilovich"))

person("vassa_ivanovna_boldankova",
       mention("r1:Журавкино/57-6-131/1829/marriage/3/bride", "vasilisa_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member19", "vassa"),
       mention("r1:Журавкино/57-1-404/1835/birth/m7/mother", "vassa_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member12", "vassa_ivanovna"),
       name=Name(aliases=["Василиса"]),
       known=[Known(Name(surname="Болданкова"))])

person("kallinik_semenovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m41/child", "kallinik_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member15", "kallinik_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/20/member3", "kallinik_semenovich"))

person("matrona_trofimovna",
       mention("r1:Журавкино/57-6-76/1811/marriage/5/bride", "matrona_trofimovna"),
       mention("r1:Журавкино/57-6-114/1824/death/f2/deceased", "matrona_trofimovna"))

person("mihail_isaakievich",
       mention("r1:Журавкино/57-6-148/1832/birth/m17/child", "mihail_isaakievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member6", "mihail_isaakievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/63/member3", "mihail_isaakievich"))

person("mitrofan_perfilovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m25/child", "mitrofan_perfilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/61/member10", "mitrofan_perfilovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member2", "mitrofan_perfilovich"))

person("perfil_ilich",
       mention("r1:Журавкино/57-6-131/1829/birth/m5/child", "perfil_ilich"),
       mention("r1:Журавкино/57-6-134/1830/death/m17/deceased", "porfirij_ilich"))

# ai: Отца пишут то «Нефёд», то «Мефодий», а сестёр в ревизии 1834 года — «Неофитовы»; сам Пётр в
# ai: ревизиях 1834 и 1850 годов «Нефедов».
person("petr_neofitovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m20/child", "petr_mefodievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/29/member5", "petr_nefedovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/32/member3", "petr_nefedovich"),
       name=Name(aliases=["Неофитович", "Нефедович"]),
       fixed=[Birth(Date(1831, 6, 18))])

person("sisoj_tarasovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m25/child", "sisoj_tarasovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member16", "sisoj_tarasovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member9", "sisoj_tarasovich"))

person("vasilij_gavriilovich",
       mention("r1:Журавкино/12-1-229/1795/household/54/member14", "vasilij_gavriilovich"),
       mention("r1:Журавкино/57-6-52/1805/marriage/2/groom", "vasilij_gavriilovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m9/godfather", "vasilij_gavriilovich"),
       mention("r1:Журавкино/57-6-68/1809/death/m12/relative1", "vasilij_gavriilovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f20/father", "vasilij_gavriilovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m6/father", "vasilij_gavriilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member21", "vasilij_gavriilovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member15", "vasilij_gavriilovich"),
       fixed=[Death(before=1834)])

person("efimija_semenovna",
       mention("r1:Журавкино/12-1-1385/1834/household/73/member4", "efimija"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member10", "efimija_semenovna"))

person("foka_ivanovich_3",
       mention("r1:Журавкино/57-6-124/1827/birth/m40/child", "foka_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/45/member3", "foka_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/51/member2", "foka_ivanovich"),
       fixed=[Birth(Date(1827, 9, 15))])

person("georgij_semenovich_2",
       mention("r1:Журавкино/57-1-400/1828/birth/m17/child", "georgij_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member15", "egor_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/97/member8", "egor_semenovich"),
       name=Name(aliases=["Егор"]))

person("afanasij_avksentievich",
       mention("r1:Журавкино/57-6-114/1824/birth/m30/child", "afanasij_avksentievich"))

person("afanasij_efimovich",
       mention("r1:Журавкино/57-6-96/1818/birth/m4/child", "afanasij_efimovich"),
       mention("r1:Журавкино/57-6-96/1818/death/m16/deceased", "afanasij_efimovich"))

person("agafja_kirillovna",
       mention("r1:Журавкино/57-1-394/1815/birth/f2/child", "agafja_kirillovna"),
       mention("r1:Журавкино/57-6-90/1816/death/f1/deceased", "agafja_kirillovna"))

person("agafja_klimentovna_2",
       mention("r1:Журавкино/12-1-229/1795/household/36/member15", "agafja_klimentovna"),
       mention("r1:Журавкино/57-6-90/1816/death/f12/deceased", "agafja_klimentovna"))

person("semen_vasilevich",
       mention("r1:Журавкино/57-6-79а/1812/birth/m5/father", "semen_vasilevich"),
       mention("r1:Журавкино/57-1-394/1815/death/m10/relative1", "semen_vasilevich"))

person("jakov_nikitich_2",
       mention("r1:Журавкино/57-6-76/1811/birth/f9/father", "jakov_nikitich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m21/father", "jakov_nikitich"),
       mention("r1:Журавкино/57-6-90/1816/death/m3/relative1", "jakov_nikitich"),
       mention("r1:Журавкино/57-6-90/1816/death/f3/relative1", "jakov_nikitich"))

person("darja_borisovna",
       mention("r1:Журавкино/57-1-393/1814/marriage/3/bride", "darja_borisovna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/6/witness4", "darja_borisovna"),
       mention("r1:Журавкино/57-1-400/1828/marriage/1/witness4", "darja_borisovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f18/godmother", "darja_borisovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m2/mother", "darja_borisovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f42/deceased", "darja_borisovna"))

person("ivan_gavriilovich_2",
       mention("r1:Журавкино/57-6-102/1821/birth/m3/father", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m8/relative1", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f34/father", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m4/relative1", "ivan_gavriilovich"))

person("stepanida_grigorevna",
       mention("r1:Авдалово/627-298-17/1784/birth/f3/godmother", "stepanida_grigorevna"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member11", "stepanida_grigorevna"),
       mention("r1:Журавкино/57-6-65/1808/death/f7/deceased", "stepanida_grigorevna"),
       fixed=[Name(aliases=["Стефанида"])])

person("petr_stepanovich",
       mention("r1:Журавкино/57-6-63/1806/birth/m1/child", "petr_stepanovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/10/member4", "petr_stepanovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f4/relative1", "petr_stepanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m2/godfather", "petr_stepanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m17/father", "petr_stepanovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m13/relative1", "petr_stepanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/8/member2", "petr_stepanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f13/father", "petr_stepanovich"),
       mention("r1:Журавкино/57-1-406/1840/birth/m5/father", "petr_stepanovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/f19/father", "petr_stepanovich"))

person("petr_grigorevich",
       mention("r1:Журавкино/57-6-105/1822/birth/m28/child", "petr_grigorevich"),
       mention("r1:Журавкино/57-6-118/1826/death/m5/deceased", "petr_grigorevich"))

person("pelageja_vasilevna",
       mention("r1:Журавкино/57-6-96/1818/marriage/1/bride", "pelageja_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/76/member4", "pelageja"),
       mention("r1:Журавкино/12-1-1767/1850/household/86/member5", "pelageja_vasilevna"))

person("pelageja_leontievna",
       mention("r1:Журавкино/57-6-76/1811/marriage/8/bride", "pelageja_leontievna"),
       mention("r1:Журавкино/57-6-131/1829/death/f7/deceased", "pelageja_leontievna"))

person("nadezhda_feofilaktovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f27/godmother", "nadezhda_feofilaktovna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f4/godmother", "nadezhda_feofilaktovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f21/godmother", "nadezhda_feofilaktovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m2/godmother", "nadezhda_feofilaktovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f22/deceased", "nadezhda_feofilaktovna"))

person("mihail_petrovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m17/child", "mihail_petrovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m13/deceased", "mihail_petrovich"))

person("mavra_avraamovna",
       mention("r1:Авдалово/627-298-12/1782/marriage/3/bride", "mavra_avraamovna"),
       mention("r1:Журавкино/12-1-229/1795/household/24/member6", "mavra_pavlovna"),
       mention("r1:Журавкино/12-1-229/1795/household/54/member13", "mavra_pavlovna"),
       mention("r1:Журавкино/57-6-96/1818/death/f5/deceased", "mavra_avraamovna"),
       name=Name(aliases=["Павловна"]))

person("matrona_gavriilovna",
       mention("r1:Журавкино/12-1-229/1795/household/54/member16", "matrona_gavriilovna"),
       mention("r1:Журавкино/57-6-65/1808/birth/f8/godmother", "matrona_gavriilovna"))

person("maksim_ivanovich_2",
       mention("r1:Журавкино/57-6-118/1826/birth/m37/child", "maksim_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m3/deceased", "maksim_ivanovich"))

person("ksenofont_pimenovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m4/child", "ksenofont_pimenovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m17/deceased", "ksenofont_pimenovich"))

person("ksenija_gavriilovna",
       mention("r1:Авдалово/627-298-17/1784/birth/f3/child", "ksenija_gavriilovna"),
       mention("r1:Журавкино/12-1-229/1795/household/54/member15", "ksenija_gavriilovna"),
       mention("r1:Журавкино/57-6-52/1805/birth/f12/godmother", "ksenija_gavriilovna"),
       mention("r1:Журавкино/57-1-391/1810/birth/f20/godmother", "ksenija_gavriilovna"),
       mention("r1:Журавкино/57-6-90/1816/birth/f18/godmother", "ksenija_gavriilovna"))

person("grigorij_fedorovich",
       mention("r1:Журавкино/57-6-96/1818/marriage/1/groom", "grigorij_fedorovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m28/father", "grigorij_fedorovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m5/relative1", "grigorij_fedorovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m26/father", "grigorij_fedorovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m12/godfather", "grigorij_fedorovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m3/godfather", "grigorij_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/76/member3", "grigorij_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/86/member2", "grigorij_fedorovich"))

person("fekla_titovna",
       mention("r1:Журавкино/57-1-394/1815/marriage/3/bride", "fekla_kitaevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m4/mother", "fekla_titovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f28/deceased", "fekla_titovna"),
       name=Name(aliases=["Китаевна"]))

person("fedor_fedotovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m20/child", "fedor_fedotovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m4/deceased", "fedor_fedotovich"))

person("stepan_leontievich",
       mention("r1:Авдалово/627-298-17/1784/birth/f3/relative1", "stepan_leontievich"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member5", "stepan_leontievich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m7/father", "stepan_leontievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member2", "stepan_leontievich"),
       implied("r1:Журавкино/12-1-1767/1850/household/81", "head", "afanasij_stepanovich"))

person("gavriil_semenovich",
       mention("r1:Журавкино/350-2-1074/1762/household/56/member1", "gavriil_semenovich"),
       mention("r1:Авдалово/627-255-3/1764/birth/m2/father", "gavriil_semenovich"),
       mention("r1:Авдалово/627-255-15/1773/birth/f13/father", "gavriil_semenovich"),
       mention("r1:Журавкино/12-1-229/1795/household/54/member1", "gavriil_semenovich"),
       mention("r1:Журавкино/57-6-79а/1812/death/m10/deceased", "gavriil_semenovich"))

person("evdokija_ivanovna",
       mention("r1:Журавкино/57-1-396/1819/marriage/3/bride", "evdokija_ivanovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m42/mother", "evdokija_ivanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/7/member3", "evdokija"),
       mention("r1:Журавкино/57-1-404/1835/birth/m31/mother", "evdokija_ivanovna"))

person("evdokija_maksimovna",
       mention("r1:Авдалово/627-298-17/1784/birth/f5/child", "evdokija_maksimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member36", "evdokija_maksimovna"))

person("evdokija_stepanovna",
       mention("r1:Журавкино/57-6-100/1820/marriage/7/bride", "evdokija_stepanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f3/mother", "evdokija_stepanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member13", "evdokija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m11/mother", "evdokija_stepanovna"))

person("evdokim_maksimovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m29/child", "evdokim_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member15", "evdokim_maksimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/49/member6", "evdokim_maksimovich"))

person("irina_lukinichna",
       mention("r1:Журавкино/57-6-153/1833/birth/f4/mother", "irina_lukjanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/80/member2", "irina"),
       mention("r1:Журавкино/12-1-1767/1850/household/90/member5", "irina_lukinichna"),
       name=Name(aliases=["Лукинична"]))

person("mark_stepanovich",
       mention("r1:Журавкино/57-6-45/1803/birth/m5/child", "mark_stepanovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/10/member3", "mark_stepanovich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/3/groom", "mark_stepanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f35/father", "mark_stepanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m42/father", "mark_stepanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/7/member1", "mark_stepanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m31/father", "mark_stepanovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m20/relative1", "mark_stepanovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m22/relative1", "mark_stepanovich"),
       name=Name(given="Марка"),
       reject=[Reject(Name(given="Марк"))])

person("matrona_nikolaevna",
       mention("r1:Журавкино/57-6-153/1833/birth/f4/child", "matrona_nikolaevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/80/member7", "matrona_nikolaevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/90/member7", "matrona_nikolaevna"))

person("matvej_artemievich",
       mention("r1:Журавкино/57-6-148/1832/birth/m32/child", "matvej_artemievich"),
       mention("r1:Журавкино/57-6-153/1833/death/m6/deceased", "matvej_artemievich"))

person("nikolaj_aleksandrovich",
       mention("r1:Журавкино/12-1-443/1811/household/2/member2", "nikolaj_aleksandrovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m20/godfather", "nikolaj_aleksandrovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m21/father", "nikolaj_aleksandrovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f12/father", "nikolaj_aleksandrovich"),
       mention("r1:Журавкино/57-6-124/1827/death/f9/relative1", "nikolaj_aleksandrovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/5/witness1", "nikolaj_aleksandrovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f4/father", "nikolaj_aleksandrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/80/member1", "nikolaj_aleksandrovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/90/member1", "nikolaj_aleksandrovich"))

# ai: Лукьян Михайлович из Авдалова, отец Василисы: ревизии 1816 и 1834 годов.
person("lukjan_mihajlovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/11/member1", "lukjan_mihajlovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/8/member1", "lukjan_mihajlovich"))

person("petr_savvatievich",
       mention("r1:Журавкино/12-1-443/1811/household/6/member3", "petr_savvatievich"),
       mention("r1:Журавкино/12-1-511/1815/household/5/member4", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f23/father", "petr_savvatievich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m7/father", "petr_savvatievich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m11/godfather", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m18/godfather", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f50/father", "petr_savvatievich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m43/godfather", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f9/father", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m43/godfather", "petr_savvatievich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m4/father", "petr_savvatievich"),
       mention("r1:Журавкино/57-1-402/1831/death/m13/relative1", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f4/godfather", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f11/relative1", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-153/1833/death/f16/relative1", "petr_savvatievich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m30/relative1", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m24/godfather", "petr_savvatievich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m5/relative1", "petr_savvatievich"))

person("savva_egorovich",
       mention("r1:Журавкино/57-6-118/1826/birth/m16/father", "savva_egorovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m11/relative1", "savva_egorovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f27/father", "savva_egorovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m5/godfather", "savva_egorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m10/godfather", "savva_egorovich"))

person("stepanida_lukjanovna",
       mention("r1:Журавкино/57-6-131/1829/birth/f45/child", "stepanida_lukjanovna"),
       mention("r1:Журавкино/57-1-402/1831/death/f14/deceased", "stepanida_lukjanovna"))

person("terentij_savvich",
       mention("r1:Журавкино/57-6-118/1826/birth/m16/child", "terentij_savvich"),
       mention("r1:Журавкино/57-6-118/1826/death/m11/deceased", "terentij_savvich"))

person("vasilij_petrovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m4/child", "vasilij_petrovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m13/deceased", "vasilij_petrovich"))

person("agrippina_isaievna",
       mention("r1:Журавкино/57-1-393/1814/marriage/4/bride", "agrippina_semenovna"),
       mention("r1:Журавкино/57-1-397/1823/birth/f19~дек/godmother", "agrippina_isaievna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m5/mother", "agrippina_isaievna"),
       mention("r1:Журавкино/12-1-1378/1834/household/3в/member8", "agrippina"),
       mention("r1:Журавкино/57-1-404/1835/birth/m11/mother", "agrippina_isaievna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m10/mother", "agrippina_isaievna"),
       name=Name(aliases=["Семеновна"]))

person("domna_pavlovna",
       mention("r1:Журавкино/57-1-395/1817/birth/f13/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-1-396/1819/birth/f12/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-6-105/1822/birth/f1/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-6-105/1822/birth/f16/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-6-114/1824/birth/f23/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f34/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f40/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f23/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m9/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f49/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f1/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m5/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m9/godmother", "domna_pavlovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f2/deceased", "domna_pavlovna"))

person("grigorij_grigorevich",
       mention("r1:Журавкино/57-6-63/1806/birth/m12/godfather", "grigorij_grigorevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m14/godfather", "grigorij_grigorevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/6/member3", "grigorij_grigorevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m20/godfather", "grigorij_grigorevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m9/godfather", "grigorij_grigorevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/5/member1", "grigorij_grigorevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member1", "grigorij_grigorevich"),
       mention("r1:Журавкино/57-6-172/1837/death/m4/deceased", "grigorij_grigorevich"))

person("pimen_ivanovich",
       mention("r1:Журавкино/57-6-134/1830/birth/m29/child", "pimen_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m9/deceased", "pimen_ivanovich"))

person("stepanida_alekseevna",
       mention("r1:Журавкино/57-6-40а/1802/birth/f3/godmother", "stepanida_alekseevna"),
       mention("r1:Журавкино/57-6-96/1818/death/f9/deceased", "stepanida_alekseevna"))

person("anna_grigorevna",
       mention("r1:Журавкино/57-1-400/1828/birth/f40/child", "anna_grigorevna"),
       mention("r1:Журавкино/57-6-131/1829/death/f4/deceased", "anna_grigorevna"))

person("anton_aleksandrovich",
       mention("r1:Журавкино/57-6-40а/1801/birth/m2/father", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m21/father", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m13/father", "anton_alekseevich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member9", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m5/father", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m19/godfather", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/f4/father", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-1-394/1815/marriage/4/witness2", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m6/relative1", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m7/relative1", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-6-90/1816/death/f9/relative1", "anton_aleksandrovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member4", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f16/father", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f6/father", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m12/godfather", "anton_aleksandrovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member1", "anton_aleksandrovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/9/witness1", "anton_aleksandrovich"),
       reject=[Reject(Name(patronymic="Алексеевич"))])

person("efimija_ivanovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f1/godmother", "efimija_ivanovna"),
       mention("r1:Журавкино/57-6-105/1822/birth/f14/godmother", "efimija_ivanovna"),
       mention("r1:Журавкино/57-6-124/1827/marriage/15/bride", "efimija_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m11/godmother", "efimija_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member8", "efimija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m9/godmother", "efimija_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f36/godmother", "efimija_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member10", "efimija_ivanovna"))

person("fedor_matveevich",
       mention("r1:Журавкино/57-6-65/1808/birth/m15/child", "fedor_matveevich"),
       mention("r1:Журавкино/57-6-114/1824/marriage/1/groom", "fedor_matveevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f13/father", "fedor_matveevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m15/father", "fedor_matveevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m29/relative1", "fedor_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/52/member7", "fedor_matveevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/59/member13", "fedor_matveevich"))

person("fedot_mihajlovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m13/child", "fedot_mihajlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member13", "fedot_mihajlovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m14/deceased", "fedot"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member7", "fedot_mihajlovich"))

person("grigorij_petrovich",
       mention("r1:Журавкино/57-6-148/1832/marriage/10/groom", "grigorij_petrovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m28/father", "grigorij_petrovich"))

# ai: Дата рождения взята из метрической книги; ревизия, считающая по возрасту, даёт другую.
person("ilarion_vasilevich",
       mention("r1:Журавкино/57-6-96/1818/birth/m24/child", "ilarion_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/65/member7", "ilarion_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/74/member2", "ilarion_vasilevich"),
       reject=[Reject(Birth(Date(1819, 10, 19)))])

person("irina_ivanovna_3",
       mention("r1:Журавкино/57-6-118/1826/birth/f38/godmother", "irina_ivanovna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f25/godmother", "irina_ivanovna"),
       mention("r1:Журавкино/57-1-402/1831/death/m8/relative1", "irina_ivanovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m48/mother", "irina_ivanovna"))

person("irina_jakovlevna",
       mention("r1:Журавкино/57-6-153/1833/birth/f7/mother", "irina_jakovlevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/65/member4", "irina"),
       mention("r1:Журавкино/12-1-1767/1850/household/74/member4", "irina_jakovlevna"))

person("irina_semenovna",
       mention("r1:Авдалово/627-298-12/1782/birth/f7/child", "irina_semenovna"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member17", "irina_semenovna"))

person("lazar_grigorevich",
       mention("r1:Журавкино/57-6-118/1826/birth/m36/child", "lazar_grigorevich"),
       mention("r1:Журавкино/57-6-124/1827/death/m9/deceased", "lazar_grigorevich"))

person("marija_antonovna",
       mention("r1:Журавкино/57-1-394/1815/birth/f4/child", "marija_antonovna"),
       mention("r1:Журавкино/57-6-90/1816/death/f9/deceased", "marija_antonovna"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member11", "marija_antonovna"))

person("marija_grigorevna",
       mention("r1:Журавкино/57-6-114/1824/birth/f23/child", "marija_grigorevna"),
       mention("r1:Журавкино/57-6-118/1826/death/f12/deceased", "marija_grigorevna"))

person("marija_grigorevna_2",
       mention("r1:Журавкино/57-6-134/1830/birth/f23/child", "marija_grigorevna"),
       mention("r1:Журавкино/57-1-402/1831/death/f13/deceased", "marija_grigorevna"))

person("mihail_evdokimovich",
       mention("r1:Журавкино/57-6-79а/1812/birth/m14/child", "mihail_evdokimovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m2/godfather", "mihail_evdokimovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m13/father", "mihail_evdokimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member11", "mihail_evdokimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member6", "mihail_evdokimovich"))

person("rodion_nikolaevich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/7/member2", "rodion"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/7/member2", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m36/godfather", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/3/groom", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m43/father", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m9/godfather", "rodion_nikolaevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/3/member3", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m6/godfather", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m1/father", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f4/godfather", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m22/godfather", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-168/1836/death/m8/relative1", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-168/1836/death/m9/relative1", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m32/godfather", "rodion_nikolaevich"))

person("stepan_antonovich",
       mention("r1:Журавкино/57-6-63/1806/birth/m21/child", "stepan_antonovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member14", "stepan_antonovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m6/deceased", "stepan_antonovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member7", "stepan_antonovich"))

person("varvara_alekseevna",
       mention("r1:Журавкино/57-1-395/1817/birth/f17/child", "varvara_alekseevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m10/godmother", "varvara_alekseevna"),
       mention("r1:Журавкино/57-6-153/1833/death/f18/deceased", "varvara_alekseevna"))

person("vasilij_avraamovich",
       mention("r1:Журавкино/57-1-391/1810/marriage/4/groom", "vasilij_avraamovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m24/father", "vasilij_avraamovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/8/witness2", "vasilij_avraamovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m16/relative1", "vasilij_avraamovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f7/father", "vasilij_avraamovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/65/member3", "vasilij_avraamovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f15/relative1", "vasilij_avraamovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/74/member1", "vasilij_avraamovich"))

person("vasilij_moiseevich",
       mention("r1:Журавкино/57-6-68/1809/birth/m4/child", "vasilij_moiseevich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/15/groom", "vasilij_moiseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member7", "vasilij_moiseevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member2", "vasilij_moiseevich"))

person("akilina_mihajlovna",
       mention("r1:Журавкино/57-1-395/1817/marriage/8/bride", "akilina_mihajlovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f31/godmother", "akilina_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member15", "akilina"),
       mention("r1:Журавкино/12-1-1767/1850/household/26/member6", "akilina_mihajlovna"))

person("akilina_perfilovna",
       mention("r1:Журавкино/57-1-402/1831/birth/f19/child", "akilina_perfilovna"),
       mention("r1:Журавкино/57-6-148/1832/death/f10/deceased", "akilina_perfilovna"))

person("andrej_zaharovich",
       mention("r1:Журавкино/57-1-396/1819/birth/m12/child", "andrej_zaharovich"),
       mention("r1:Журавкино/57-1-396/1819/death/m16/deceased", "andrej_zaharovich"))

person("anton_sisojovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/9/member5", "anton_sisojovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/7/member3", "anton_sisoevich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/6/groom", "anton_sisojovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m16/godfather", "anton_sisojovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f55/father", "anton_sisojovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m41/father", "anton_sisojovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m15/godfather", "anton_sisojovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member3", "anton_sisojovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m12/father", "anton_sisojovich"),
       reject=[Reject(Name(patronymic="Сисоевич"))])

person("evdokija_zaharovna",
       mention("r1:Журавкино/57-6-100/1820/birth/f13/child", "evdokija_zaharovna"),
       mention("r1:Журавкино/57-6-100/1820/death/f18/deceased", "evdokija_zaharovna"))

person("feodosija_savelievna",
       mention("r1:Журавкино/57-1-402/1831/birth/f19/godmother", "feodosija_savelevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m16/godmother", "feodosija_savelevna"))

person("glikerija_ermolaevna",
       mention("r1:Журавкино/57-6-40а/1802/birth/f1/child", "glikerija_ermilovna"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member4", "glikerija_ermolaevna"),
       mention("r1:Журавкино/57-6-90/1816/marriage/10/bride", "glikerija_ermolaevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f49/mother", "glikerija_ermolaevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f1/mother", "glikerija_ermolaevna"),
       mention("r1:Авдалово/12-1-1386/1834/household/6/member7", "glikerija"),
       mention("r1:Журавкино/57-6-181/1838/birth/m7/mother", "glikerija_ermolaevna"),
       name=Name(patronymic="Ермолаевна", aliases=["Ермиловна"]))

person("glikerija_ilarionovna",
       mention("r1:Журавкино/57-6-118/1826/birth/f21/child", "glikerija_ilarionovna"),
       mention("r1:Журавкино/57-6-124/1827/death/f6/deceased", "glikerija_ilarionovna"))

person("illarion_pavlovich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member8", "lavrentij_pavlovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member8", "lavrentij_pavlovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m21/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m7/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m18/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m13/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m3/father", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f21/father", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/2/witness2", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-124/1827/death/f6/relative1", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f45/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m3/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-1-400/1828/death/m5/relative1", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f23/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m9/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m12/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m16/godfather", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/8/witness2", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f4/father", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m5/relative1", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f9/godfather", "ilarion_pavlovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member10", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-168/1836/death/f9/relative1", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-168/1836/death/f11/relative1", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/4/witness1", "ilarion_pavlovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m8/godfather", "ilarion_pavlovich"),
       name=Name(aliases=["Илларион", "Лаврентий"]))

person("iosif_zaharovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m36/child", "iosif_zaharovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member17", "iosif_zaharovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/26/member5", "iosif_zaharovich"))

person("ivan_ilarionovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m3/child", "ivan_ilarionovich"),
       mention("r1:Журавкино/57-1-400/1828/death/m5/deceased", "ivan_ilarionovich"))

person("konon_ivanovich",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member10", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m11/godfather", "konon_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/4/member10", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/10/groom", "konon_ivanovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m22/godfather", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/death/m4/relative1", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f15/father", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f26/father", "konon_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f49/father", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f1/father", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f1/relative1", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m17/godfather", "konon_ivanovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/6/member6", "konon_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/3/witness1", "konon_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/9/witness2", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/3/witness1", "konon_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m7/father", "konon_ivanovich"))

person("matrona_egorovna_2",
       mention("r1:Журавкино/57-6-153/1833/birth/m16/mother", "matrona_egorovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f31/deceased", "matrona_egorovna"))

person("matrona_egorovna_3",
       mention("r1:Журавкино/57-1-400/1828/birth/f16/child", "matrona_egorovna"),
       mention("r1:Журавкино/57-6-131/1829/death/f6/deceased", "matrona_egorovna"))

person("sergej_filippovich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/4/member2", "sergej_filippovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/4/member4", "sergej_filippovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f13/father", "sergej_filippovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f8/father", "sergej_filippovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m5/godfather", "sergej_filippovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m17/godfather", "sergej_filippovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m34/father", "sergej_filippovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m15/father", "sergej_filippovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member3", "sergej_filippovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m38/father", "sergej_filippovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m26/relative1", "sergej_filippovich"))

person("trofim_zaharovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m12/child", "trofim_zaharovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member16", "trifon_zaharovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/26/member3", "trofim_zaharovich"),
       name=Name(aliases=["Трифон"]))

person("zahar_vasilevich",
       mention("r1:Журавкино/57-1-395/1817/marriage/8/groom", "zahar_vasilevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m12/father", "zahar_vasilevich"),
       mention("r1:Журавкино/57-1-396/1819/death/m16/relative1", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f13/father", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/death/f18/relative1", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m12/father", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m36/father", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/3/witness2", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m9/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m46/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f19/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m11/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m16/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m22/godfather", "zahar_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member14", "zahar_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/26/member2", "zahar_vasilevich"))

person("efim_petrovich_2",
       mention("r1:Журавкино/57-1-397/1823/birth/m7/child", "efim_petrovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f11/godfather", "efim_petrovich"))

person("irina_stepanovna",
       mention("r1:Журавкино/57-6-63а/1807/birth/f5/child", "irina_stepanovna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/13/bride", "irina_stepanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f11/mother", "irina_stepanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/28/member3", "irina"),
       mention("r1:Журавкино/57-6-168/1836/birth/m24/mother", "irina_stepanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/31/member3", "irina_stepanovna"))

person("praskovja_andreevna",
       mention("r1:Журавкино/57-6-114/1824/birth/f33/godmother", "praskovja_andreevna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f19/godmother", "praskovja_andreevna"))

person("praskovja_andreevna_2",
       mention("r1:Журавкино/57-6-114/1824/birth/f37/godmother", "praskovja_andreevna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f6/godmother", "praskovja_andreevna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f21/godmother", "praskovja_andreevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f7/godmother", "praskovja_andreevna"))

person("savva_semenovich",
       mention("r1:Журавкино/57-6-45/1803/birth/m19/child", "savva_semenovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/13/groom", "savelij_semenovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f48/father", "savva_semenovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f11/father", "savva_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/28/member1", "savelij_semenovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m24/father", "savva_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/31/member1", "savelij_semenovich"),
       name=Name(given="Савелий", aliases=["Савва"]))

person("semen_fedorovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m35/child", "semen_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member20", "semen_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/28/member2", "semen_fedorovich"))

person("akindin_alekseevich",
       mention("r1:Журавкино/57-6-118/1826/birth/m29/father", "akindin_alekseevich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m34/godfather", "akindin_alekseevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m13/relative1", "akindin_alekseevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f50/father", "akindin_alekseevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m13/father", "akindin_alekseevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f53/godfather", "akindin_alekseevich"),
       mention("r1:Журавкино/57-6-148/1832/death/m10/relative1", "akindin_alekseevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m20/godfather", "akindin_alekseevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f15/father", "akindin_alekseevich"),
       mention("r1:Малышевы Дубровки/57-6-168/1836/marriage/13/relative1", "akindin_alekseevich"))

person("anna_vasilevna",
       mention("r1:Журавкино/57-1-402/1831/marriage/2/bride", "anna_vasilevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f13/mother", "anna_vasilevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/3б/member3", "anna_vasilevna"))

person("avraam_akindinovich",
       mention("r1:Журавкино/57-6-118/1826/birth/m29/child", "avraam_akindinovich"),
       mention("r1:Журавкино/57-1-400/1828/death/m13/deceased", "avraam_akindinovich"))

person("efim_efimovich_3",
       mention("r1:Авдалово/281-1-31/1793/marriage/2/groom", "efim_efimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/24/member9", "efim_efimovich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m19/father", "efim_efimovich"))

person("efim_ilich",
       mention("r1:Журавкино/12-1-229/1795/household/7/member6", "efim_ilich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m6/godfather", "efim_ilich"),
       mention("r1:Журавкино/57-6-52/1805/marriage/7/groom", "efim_ilich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m6/godfather", "efim_ilich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m16/godfather", "efim_ilich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m6/father", "efim_ilich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m14/godfather", "efim_ilich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m20/father", "efim_ilich"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member20", "efim_ilich"),
       implied("r1:Журавкино/12-1-1767/1850/household/43", "head", "petr_efimovich_chepaev"))

person("egor_akindinovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m13/child", "egor_akindinovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m10/deceased", "georgij_akindinovich"),
       name=Name(given="Георгий", aliases=["Егор"]))

person("matvej_efimovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m20/child", "matvej_efimovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m21/deceased", "matvej_efimovich"))

person("natalja_iudichna",
       mention("r1:Журавкино/57-6-90/1816/birth/f12/child", "natalja_iudichna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f28/godmother", "natalja_iudichna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f16/godmother", "natalja_iudichna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m20/godmother", "natalja_iudichna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f28/godmother", "natalja_iudichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/64/member3", "natalja_iudichna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m33/godmother", "natalja_iudichna"))

person("stepan_alekseevich",
       mention("r1:Журавкино/57-6-102/1821/marriage/6/groom", "stepan_alekseevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f19~дек/father", "stepan_alekseevich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/8/witness1", "stepan_alekseevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f36/godfather", "stepan_alekseevich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/2/witness2", "stepan_alekseevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f32/relative1", "stepan_alekseevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m1/godfather", "stepan_alekseevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m21/godfather", "stepan_alekseevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1ж/member1", "stepan_alekseevich"))

person("vasilij_lavrovich",
       mention("r1:Журавкино/57-1-402/1831/marriage/2/groom", "vasilij_lavrovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m14/godfather", "vasilij_lavrovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m21/godfather", "vasilij_lavrovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f13/father", "vasilij_lavrovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3б/member2", "vasilij_lavrovich"))

person("afanasij_stepanovich_1",
       mention("r1:Журавкино/57-1-393/1814/marriage/5/groom", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m11/father", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m14/father", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m11/father", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-134/1830/death/m14/deceased", "afanasij_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member4", "afanasij_stepanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member17", "afanasij_stepanovich"))

person("akilina_afanasievna",
       mention("r1:Журавкино/57-6-124/1827/birth/f23/child", "akilina_afanasievna"),
       mention("r1:Журавкино/57-1-400/1828/death/f18/deceased", "akilina_afanasievna"))

person("anton_egorovich_2",
       mention("r1:Журавкино/57-6-102/1821/birth/f27/father", "anton_egorovich"),
       mention("r1:Журавкино/57-6-105/1822/death/f2/relative1", "anton_egorovich"))

person("elena_semenovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f11/godmother", "elena_semenovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f20/godmother", "elena_semenovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m5/godmother", "elena_semenovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m24/godmother", "elena_semenovna"))

person("ivan_spiridonovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/11/member2", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f1/father", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/6/witness2", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m9/father", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-6-96/1818/death/f1/relative1", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f22/father", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-6-100/1820/death/f13/relative1", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f17/father", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f19/father", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-6-124/1827/death/f2/relative1", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m15/father", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m3/father", "ivan_spiridonovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3а/member1", "ivan_spiridonovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m6/father", "ivan_spiridonovich"))

person("petr_alekseevich_2",
       mention("r1:Авдалово/627-298-12/1782/birth/m9/child", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m2/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-65/1808/death/m6/relative1", "petr_alekseevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f28/father", "petr_alekseevich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member3", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m17/godfather", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/f8/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m2/godfather", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-90/1816/death/f8/relative1", "petr_alekseevich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member7", "petr_alekseevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m6/godfather", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m8/godfather", "petr_alekseevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m31/relative1", "petr_alekseevich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member9", "petr_alekseevich"))

# ai: Записи 1833 года. Её тёзка из записей 1802 и 1818 годов — другая женщина.
person("stepanida_alekseevna_1833",
       mention("r1:Журавкино/57-6-153/1833/birth/m6/godmother", "stepanida_alekseevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m30/godmother", "stepanida_alekseevna"))

person("aleksandra_maksimovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f50/godmother", "aleksandra_maksimovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m13/godmother", "aleksandra_maksimovna"),
       mention("r1:Журавкино/57-6-148/1832/death/m8/relative1", "aleksandra_maksimovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f15/godmother", "aleksandra_maksimovna"))

person("anastasija_antonovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f27/child", "anastasija_antonovna"),
       mention("r1:Журавкино/57-6-105/1822/death/f2/deceased", "anastasija_antonovna"))

person("andrej_fedorovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m29/child", "andrej_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/2/member6", "andrej_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/2/member5", "andrej_fedorovich"),
       fixed=[Birth(Date(1833, 9, 27))])

person("anton_isaievich",
       mention("r1:Журавкино/12-1-688/1816/household/6/member3", "anton_isaievich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/2/groom", "anton_isaievich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f50/father", "anton_isaievich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m37/father", "anton_isaievich"),
       mention("r1:Журавкино/57-6-153/1833/death/m12/deceased", "anton_isaievich"),
       mention("r1:Журавкино/12-1-1378/1834/household/5/member4", "anton_isaievich"),
       fixed=[Birth(Date(1805, circa=True))])

person("elena_borisovna",
       mention("r1:Журавкино/57-6-102/1821/marriage/1/bride", "elena_borisovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f14/godmother", "elena_borisovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m23/godmother", "elena_borisovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m31/mother", "elena_borisovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/4/member7", "elena"),
       mention("r1:Журавкино/57-6-168/1836/birth/m16/mother", "elena_borisovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f27/mother", "elena_borisovna"))

person("elena_ivanovna",
       mention("r1:Журавкино/57-6-118/1826/marriage/10/bride", "elena_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m1/mother", "elena_ivanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1к/member10", "elena"),
       mention("r1:Журавкино/57-6-168/1836/birth/m34/mother", "elena_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m42/mother", "elena_ivanovna"))

person("fedor_petrovich_2",
       mention("r1:Журавкино/57-6-63а/1807/birth/m2/child", "fedor_petrovich"),
       mention("r1:Журавкино/57-6-65/1808/death/m6/deceased", "fedor_petrovich"))

person("fedot_ivanovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/9/member4", "fedot_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/4/groom", "fedot_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/7/member5", "fedot_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f3/father", "fedot_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f17/father", "fedot_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f25/godfather", "fedot_ivanovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member7", "fedot_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m23/godfather", "fedot_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f19/godfather", "fedot_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/death/f6/relative1", "fedot_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m30/godfather", "fedot_ivanovich"))

person("feoktist_ilarionovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m26/child", "feoktist_ilarionovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member7", "feoktist_lavrentievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/101/member4", "feoktist_lavrentievich"),
       name=Name(aliases=["Лаврентиевич"]))

person("filipp_afanasievich",
       mention("r1:Журавкино/57-1-402/1831/birth/m40/child", "filipp_afanasievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member11", "filipp_afanasievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member3", "filipp_afanasievich"))

person("filipp_petrovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/14/member6", "filipp_petrovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/10/member8", "filipp_petrovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m13/father", "filipp_petrovich"),
       mention("r1:Журавкино/57-1-397/1823/death/m2/relative1", "filipp_petrovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m3/father", "filipp_petrovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m12/father", "filipp_petrovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m20/relative1", "filipp_petrovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m5/godfather", "filipp_petrovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f23/father", "filipp_petrovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/1/member5", "filipp_petrovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m21/godfather", "filipp_petrovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f44/godfather", "filipp_petrovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/f27/godfather", "filipp_petrovich"))

person("glikerija_ivanovna_2",
       mention("r1:Журавкино/57-6-124/1827/birth/f19/child", "glikerija_ivanovna"),
       mention("r1:Журавкино/57-6-124/1827/death/f2/deceased", "glikerija_ivanovna"))

person("iosif_ivanovich_2",
       mention("r1:Журавкино/57-6-153/1833/birth/m30/child", "iosif_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/77/member6", "iosif_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m18/deceased", "iosif_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/87/member2", "iosif_ivanovich"))

person("ivan_filippovich_2",
       mention("r1:Журавкино/57-1-402/1831/birth/m12/child", "ivan_filippovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m20/deceased", "ivan_filippovich"))

person("ksenija_afanasievna",
       mention("r1:Журавкино/57-6-102/1821/birth/f4/child", "ksenija_afanasievna"),
       mention("r1:Журавкино/57-6-102/1821/death/f8/deceased", "ksenija_afanasievna"))

person("lev_afanasievich",
       mention("r1:Журавкино/57-6-131/1829/birth/m7/child", "lev_afanasievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member10", "lev_afanasievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member2", "lev_afanasievich"))

person("lev_antonovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m3/child", "lev_antonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/4/member8", "lev_antonovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m17/deceased", "lev_antonovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/4/member4", "lev_antonovich"))

# ai: В записях «Лука»: так писали имя Гликерия.
person("luka_ivanovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f2/godmother", "glikerija_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m29/godmother", "glikerija_ivanovna"))

person("emmanuil_grigorevich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/6/member5", "manuil_grigorevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/5/member3", "emmanuil_grigorevich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/1/groom", "manuil_jakovlevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m27/father", "manuil_erofeevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f6/father", "manuil_erofeevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m27/father", "manuil_erofeevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member3", "emmanuil_grigorevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m26/godfather", "manuil_erofeevich"),
       name=Name(given="Эммануил", patronymic="Григорьевич", aliases=["Мануил", "Ерофеевич", "Яковлевич"]))

person("matvej_matveevich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m14/child", "matvej_matveevich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/1/member3", "matvej_matveevich"),
       mention("r1:Журавкино/12-1-688/1816/household/5/member3", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m2/godfather", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-102/1821/marriage/1/groom", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m24/father", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m56/father", "matvej_matveevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m8/relative1", "matvej_matveevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m20/relative1", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m1/father", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m26/godfather", "matvej_matveevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m21/father", "matvej_matveevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f32/godfather", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-148/1832/death/m11/relative1", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m36/godfather", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m31/father", "matvej_matveevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4/member2", "matvej_matveevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f2/godfather", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m6/godfather", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m16/father", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/5/witness2", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f27/father", "matvej_matveevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f40/godfather", "matvej_matveevich"))

person("melanija_fedotovna",
       mention("r1:Журавкино/57-6-153/1833/birth/m26/mother", "melanija_fedotovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member4", "melanija"),
       mention("r1:Журавкино/57-1-404/1835/birth/m23/mother", "melanija_fedotovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/101/member5", "melanija_fedotovna"))

person("natalja_moiseevna",
       mention("r1:Журавкино/57-6-153/1833/birth/f14/godmother", "natalja_moiseevna"),
       mention("r1:Журавкино/57-6-153/1833/death/f27/deceased", "natalja_moiseevna"))

person("nazar_petrovich",
       mention("r1:Журавкино/57-1-400/1828/birth/f50/relative1", "nazar_petrovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m13/relative2", "nazar_petrovich"))

# ai: Жена Трофима Иванова из Авдалова, родилась около 1757 года: невеста 1801 года (№ 9), 59 лет в
# ai: ревизии 1816-го и вдова 77 лет в ревизии 1834-го, в одном дворе с семьёй Акима, сына Трофима
# ai: (сам Аким умер 28.01.1833, мужская № 2; в ревизии указан 1832 год). Дочь дворового Сидора
# ai: Данилова — её тёзка.
person("praskovja_sidorovna",
       mention("r1:Журавкино/57-6-36/1801/marriage/9/bride", "praskovja_isidorovna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/8/member2", "praskovja"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member2", "praskovja"))

# ai: Дочь дворового Сидора Данилова, крепостного Анастасии Ивановны Слепцовой, родилась около 1808
# ai: года. В 1832, 1835 и 1837 годах крестила у Филиппа Архипова, крестьянина той же помещицы, в
# ai: 1833-м — у его брата Архипа, дворового Григория Григорьевича Слепцова.
person("praskovja_isidorovna_1808",
       mention("r1:Журавкино/12-1-688/1816/household/3/member3", "praskovja_isidorovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m24/godmother", "praskovja_isidorovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m28/godmother", "praskovja_isidorovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m13/godmother", "praskovja_isidorovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m1/godmother", "praskovja_isidorovna"))

person("tatjana_emeljanovna",
       mention("r1:Журавкино/57-6-79а/1812/birth/f2/child", "tatjana_emeljanovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m3/godmother", "tatjana_emeljanovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m25/godmother", "tatjana_emeljanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f24/godmother", "tatjana_emeljanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f26/godmother", "tatjana_emeljanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/4/member3", "tatjana_emeljanovna"))

person("terentij_filippovich",
       mention("r1:Журавкино/57-6-102/1821/birth/m13/child", "terentij_filippovich"),
       mention("r1:Журавкино/57-1-397/1823/death/m2/deceased", "terentij_filippovich"))

person("vasilij_afanasievich",
       mention("r1:Журавкино/57-6-114/1824/birth/m11/child", "vasilij_afanasievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member6", "vasilij_afanasievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member6", "vasilij_afanasievich"),
       fixed=[Birth(Date(1824, 3, 5))])

person("vassa_mihajlovna",
       mention("r1:Журавкино/57-6-105/1822/marriage/2/bride", "vassa_mihajlovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/m4/godmother", "vassa_mihajlovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m37/mother", "vassa_mihajlovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/5/member9", "vasilisa"),
       mention("r1:Журавкино/57-6-181/1838/birth/f46/godmother", "vassa_mihajlovna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("aleksej_kireevich",
       mention("r1:Журавкино/57-1-391/1810/marriage/1/groom", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-1-391/1810/death/m5/relative1", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m16/godfather", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f17/father", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m8/godfather", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m19/godfather", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m9/godfather", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m43/father", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m20/godfather", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f13/father", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f24/father", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m28/relative1", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/6/witness1", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-6-153/1833/death/f18/relative1", "aleksej_kirillovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/11/member2", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/7/witness2", "aleksej_kirillovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/6/witness1", "aleksej_kirillovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/11/member2", "aleksej_kirillovich"),
       fixed=[Name(aliases=["Киреевич"])])

person("aleksej_maksimovich_3",
       mention("r1:Журавкино/57-6-65/1808/birth/m3/child", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f21/father", "aleksej_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member13", "aleksej_maksimovich"))

person("anastasija_fedorovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f7/godmother", "anastasija_fedorovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m25/godmother", "anastasija_fedorovna"))

person("daniil_alekseevich_2",
       mention("r1:Журавкино/1049-10-90/1800/birth/m8/godfather", "daniil_alekseevich"),
       mention("r1:Журавкино/1049-10-90/1800/birth/m9/godfather", "daniil_alekseevich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m5/godfather", "daniil_alekseevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m1/godfather", "daniil_alekseevich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/5/witness1", "daniil_alekseevich"),
       mention("r1:Журавкино/57-6-114/1824/death/m1/deceased", "daniil_alekseevich"))

person("daniil_alekseevich_3",
       mention("r1:Журавкино/57-6-118/1826/birth/m43/child", "daniil_alekseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/11/member4", "daniil_alekseevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/11/member3", "daniil_alekseevich"),
       fixed=[Birth(Date(1826, 12, 11))])

person("ekaterina_petrovna",
       mention("r1:Журавкино/57-1-393/1814/marriage/2/bride", "ekaterina_petrovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m33/mother", "ekaterina_petrovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member7", "ekaterina"))

person("flor_matveevich",
       mention("r1:Журавкино/57-6-148/1832/marriage/17/groom", "flor_matveevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f28/father", "flor_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member8", "flor_matveevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m30/father", "flor_matveevich"),
       mention("r1:Журавкино/57-6-172/1837/death/m11/relative1", "flor_matveevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member8", "flor_matveevich"))

person("gordej_semenovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m34/child", "gordej_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/32/member5", "gordej_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/35/member4", "gordej_semenovich"))

person("ivan_matveevich_2",
       mention("r1:Журавкино/57-6-118/1826/birth/m24/child", "ivan_matveevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m20/deceased", "ivan_matveevich"))

person("luka_andreevich",
       mention("r1:Журавкино/57-6-134/1830/birth/m40/child", "luka_andreevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member15", "luka_andreevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member17", "luka_andreevich"),
       fixed=[Birth(Date(1830, 10, 11))])

person("makar_tarasovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m3/child", "makar_tarasovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member15", "makar_tarasovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member7", "makar_tarasovich"))

person("moisej_perfilovich",
       mention("r1:Журавкино/57-6-114/1824/birth/m27/child", "moisej_perfilovich"),
       mention("r1:Журавкино/57-6-114/1824/death/m10/deceased", "moisej_perfilovich"))

person("petr_matveevich",
       mention("r1:Журавкино/57-6-124/1827/birth/m56/child", "petr_matveevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m8/deceased", "petr_matveevich"))

person("potap_andreevich",
       mention("r1:Журавкино/57-6-134/1830/birth/m44/child", "potap_andreevich"),
       mention("r1:Журавкино/57-1-402/1831/death/m1/deceased", "potap_andreevich"))

person("vasilij_dmitrievich",
       mention("r1:Журавкино/57-6-153/1833/birth/m33/child", "vasilij_dmitrievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member10", "vasilij_dmitrievich"),
       mention("r1:Журавкино/57-6-172/1837/death/m5/deceased", "vasilij_dmitrievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member9", "vasilij_dmitrievich"))

person("andrej_grigorevich",
       mention("r1:Журавкино/57-6-134/1830/birth/m44/father", "andrej_grigorevich"),
       mention("r1:Журавкино/57-1-402/1831/death/m1/relative1", "andrej_grigorevich"))

person("agafja",
       mention("r1:Журавкино/57-6-90/1816/birth/f5/child", "agafja"),
       mention("r1:Журавкино/57-1-395/1817/death/f5/deceased", "agafja"))

person("averkij_kirillovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m23/child", "averkij_kirillovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m14/deceased", "averkij_kirillovich"))

person("evdokija_feofanovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f2/child", "evdokija_feofanovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f7/deceased", "evdokija_feofanovna"))

person("gavriil_emeljanovich",
       mention("r1:Авдалово/627-298-17/1784/birth/m8/child", "gavriil_emeljanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/29/member11", "gavriil_emeljanovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m6/father", "gavriil_emeljanovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m6/father", "gavriil_emeljanovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m14/father", "gavriil_emeljanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/61/member12", "gavriil_emeljanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member21", "gavriil_emeljanovich"))

person("glikerija_klimentovna",
       mention("r1:Журавкино/12-1-229/1795/household/22/member8", "glikerija_klimentovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f10/deceased", "glikerija_klimentovna"))

person("iakim_trofimovich",
       mention("r1:Журавкино/1049-10-90/1800/marriage/3/groom", "iakim_trofimovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f13/father", "iakim_trofimovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f1/father", "iakim_trofimovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m11/godfather", "iakim_trofimovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m14/father", "iakim_trofimovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/11/member1", "iakim_trofimovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m9/father", "iakim_trofimovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/8/member3", "iakim_trofimovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f18/father", "iakim_trofimovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m18/godfather", "iakim_trofimovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f14/father", "iakim_trofimovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f6/father", "iakim_trofimovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f39/father", "iakim_trofimovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m2/deceased", "iakim_trofimovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member3", "iakim_trofimovich"))

person("ilja_andreevich",
       mention("r1:Журавкино/57-6-102/1821/birth/m9/child", "ilja_andreevich"),
       mention("r1:Журавкино/57-1-397/1823/death/m9/deceased", "ilja_andreevich"))

person("iona_timofeevich",
       mention("r1:Журавкино/57-6-63/1806/birth/f10/father", "iona_timofeevich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f12/father", "iona_timofeevich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/16/member1", "iona_timofeevich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/4/member1", "iona_timofeevich"),
       mention("r1:Журавкино/12-1-688/1816/household/4а/member1", "iona_timofeevich"),
       mention("r1:Журавкино/57-6-96/1818/marriage/4/witness2", "iona_timofeevich"),
       mention("r1:Журавкино/57-6-102/1821/marriage/6/witness1", "iona_timofeevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f2/father", "iona_timofeevich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/1/witness2", "iona_timofeevich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/10/witness1", "iona_timofeevich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/7/witness1", "iona_timofeevich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/1/witness1", "iona_timofeevich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/1/witness2", "iona_timofeevich"),
       mention("r1:Журавкино/57-6-153/1833/marriage/1/witness2", "iona_timofeevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f16/godfather", "iona_timofeevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2д/member1", "iona_timofeevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f7/godfather", "iona_timofeevich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/5/witness1", "iona_timofeevich"))

person("ivan_semenovich_3",
       mention("r1:Журавкино/12-1-229/1795/household/36/member19", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m9/godfather", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m9/godfather", "ivan_simonovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m4/godfather", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f10/father", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-79а/1812/death/m4/relative1", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m11/father", "ivan_simonovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m3/godfather", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m13/godfather", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m5/godfather", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m13/father", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-118/1826/death/f9/relative1", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/2/witness2", "ivan_simonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/67/member2", "ivan_simonovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/11/witness2", "ivan_simonovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/77/member1", "ivan_semenovich"),
       name=Name(aliases=["Семенович"]))

person("ivan_titovich",
       mention("r1:Журавкино/57-6-45/1803/birth/m11/child", "ivan_titovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m18/father", "ivan_titovich"),
       mention("r1:Журавкино/57-6-96/1818/marriage/4/witness1", "ivan_titovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m27/godfather", "ivan_titovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f9/father", "ivan_titovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m13/father", "ivan_titovich"),
       mention("r1:Журавкино/57-6-134/1830/death/f2/relative1", "ivan_titovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m26/father", "ivan_titovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f36/father", "ivan_titovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/1/groom", "ivan_titovich"),
       mention("r1:Журавкино/57-1-402/1831/death/f11/relative1", "ivan_titovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m25/godfather", "ivan_titovich"),
       mention("r1:Журавкино/57-6-153/1833/marriage/1/witness1", "ivan_titovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m1/relative1", "ivan_titovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f3/father", "ivan_titovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m19/godfather", "ivan_titovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f35/father", "ivan_titovich"))

person("justina_ivanovna",
       mention("r1:Журавкино/57-6-134/1830/birth/f36/child", "justina_ivanovna"),
       mention("r1:Журавкино/57-1-402/1831/death/f11/deceased", "justina_ivanovna"))

person("petr_feofanovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m26/child", "petr_feofanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/67/member6", "petr_feofanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/77/member3", "petr_feofanovich"))

person("timofej_evlampievich",
       mention("r1:Журавкино/57-6-80/1813/birth/m2/child", "timofej_evlampievich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/7/member6", "timofej_evlampievich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/2/groom", "timofej_evlampievich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m46/father", "timofej_evlampievich"),
       mention("r1:Журавкино/57-6-153/1833/death/m15/deceased", "timofej_evlampievich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/6/member3", "timofej_evlampievich"))

person("andrej_vasilevich",
       mention("r1:Журавкино/57-6-102/1821/birth/m9/father", "andrej_vasilevich"),
       mention("r1:Журавкино/57-1-397/1823/death/m9/relative1", "andrej_vasilevich"))

person("feodosija_sergeevna",
       mention("r1:Журавкино/57-6-90/1816/birth/f5/mother", "feodosija_sergeevna"),
       mention("r1:Журавкино/57-1-395/1817/death/f5/relative1", "feodosija_sergeevna"))

person("afanasij_feofilaktovich",
       mention("r1:Журавкино/627-298-30/1794/marriage/1/groom", "afanasij_feofilaktovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/15/member3", "afanasij_feofilaktovich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member3", "afanasij_feofilaktovich"),
       mention("r1:Журавкино/12-1-688/1816/household/3а/member1", "afanasij_feofilaktovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/6/witness2", "afanasij_feofilaktovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3/member1", "afanasij_filippovich"),
       name=Name(aliases=["Филиппович"]))

person("andrian_feofilaktovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/15/member2", "adrian_feofilaktovich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member2", "adrian_feofilaktovich"),
       mention("r1:Журавкино/57-6-80/1813/death/m11/deceased", "adrian_feofilaktovich"),
       mention("r1:Журавкино/12-1-688/1816/household/2а/member1", "adrian_feofilaktovich"),
       implied("r1:Журавкино/12-1-1378/1834/household/2", "head", "petr_adrianovich"),
       name=Name(given="Андриан", aliases=["Адриан"]))

person("anisja_emeljanovna_2",
       mention("r1:Журавкино/12-1-229/1795/household/29/member13", "anisja_emeljanovna"),
       mention("r1:Журавкино/57-6-76/1811/marriage/2/bride", "anisja_emeljanovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f17/godmother", "anisja_emeljanovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f17/deceased", "anisja_emeljanovna"))

person("evdokija_gordeevna",
       mention("r1:Журавкино/57-6-124/1827/birth/f31/child", "evdokija_gordeevna"),
       mention("r1:Журавкино/57-1-400/1828/death/f6/deceased", "evdokija_gordeevna"))

person("evdokija_kondratevna",
       mention("r1:Журавкино/57-6-148/1832/birth/f15/child", "evdokija_kondratevna"),
       mention("r1:Журавкино/57-6-153/1833/death/f24/deceased", "evdokija_kondratevna"))

# ai: Умер в 1807 году между маем и декабрём: графа дат на этом листе заклеена при реставрации.
person("feofilakt_moiseevich",
       mention("r1:Журавкино/57-6-63а/1807/death/m9/deceased", "feofilakt_moiseevich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/15/member1", "feofilakt_moiseevich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member1", "feofilakt_moiseevich"),
       fixed=[Death(Date(1807, 5, 8, range='between', end_year=1807, end_month=12, end_day=3))])

person("gordej_ignatievich",
       mention("r1:Журавкино/12-1-229/1795/household/17/member18", "kornilij_ignatievich"),
       mention("r1:Журавкино/57-6-76/1811/death/m6/relative1", "gordej_ignatievich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m12/father", "gordej_ignatievich"),
       mention("r1:Журавкино/57-1-393/1814/birth/f4/father", "kornilij_ignatievich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f7/father", "kornilij_ignatievich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/2/groom", "gordej_ignatievich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m14/father", "gordej_ignatievich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m4/godfather", "gordej_ignatievich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f2/father", "kornilij_ignatievich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m5/godfather", "kornilij_ignatievich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m11/father", "kornilij_ignatievich"),
       mention("r1:Журавкино/57-1-397/1823/death/m4/relative1", "kornilij_ignatievich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f31/father", "gordej_ignatievich"),
       mention("r1:Журавкино/57-6-124/1827/death/m10/relative1", "gordej_ignatievich"),
       mention("r1:Журавкино/57-1-400/1828/death/f6/relative1", "gordej_ignatievich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m28/godfather", "gordej_ignatievich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f12/godfather", "gordej_ignatievich"),
       mention("r1:Журавкино/57-6-153/1833/death/m20/deceased", "gordej_ignatievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member2", "kornilij_ignatievich"),
       mention("r1:Журавкино/57-1-404/1835/death/f20/relative1", "gordej_ignatievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member19", "gordej_ignatievich"),
       name=Name(aliases=["Корнилий"]))

person("grigorij_petrovich_2",
       mention("r1:Журавкино/57-6-76/1811/birth/m18/child", "grigorij_petrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member7", "grigorij_petrovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/95/member2", "grigorij_petrovich"))

person("ilja_ignatievich",
       mention("r1:Журавкино/57-6-118/1826/birth/m25/child", "ilja_ignatievich"),
       mention("r1:Журавкино/57-6-124/1827/death/m7/deceased", "ilja_ignatievich"))

person("ilja_petrovich",
       mention("r1:Журавкино/57-6-114/1824/birth/m22/child", "ilja_petrovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m23/deceased", "ilja_petrovich"))

person("justina_fedorovna",
       mention("r1:Журавкино/350-2-1074/1762/household/17/member5", "justina_fedorovna"),
       mention("r1:Журавкино/12-1-229/1795/household/21/member5", "justina_fedorovna"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f2/godmother", "justina_fedorovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f15/deceased", "justina_fedorovna"))

person("marija_nikitichna",
       mention("r1:Журавкино/57-6-124/1827/birth/f15/child", "marija_nikitichna"),
       mention("r1:Журавкино/57-1-400/1828/death/f11/deceased", "marija_nikitichna"))

person("marina_aleksandrovna",
       mention("r1:Журавкино/57-1-396/1819/birth/m12~b/mother", "marina_aleksandrovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f20/deceased", "marina_aleksandrovna"))

person("nikita_avdeevich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/14/member4", "nikita_avdeevich"),
       mention("r1:Журавкино/57-6-79а/1812/marriage/1/groom", "nikita_avdeevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/9/member3", "nikita_avdeevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m26/godfather", "nikita_avdeevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m10/father", "nikita_avdeevich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f24/father", "nikita_avdeevich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/3/witness2", "nikita_avdeevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m11/father", "nikita_avdeevich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/4/witness2", "nikita_avdeevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m43/godfather", "nikita_avdeevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f11/father", "nikita_avdeevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f20/father", "nikita_avdeevich"),
       mention("r1:Журавкино/57-6-153/1833/death/f36/relative1", "nikita_avdeevich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/8/member2", "nikita_avdeevich"))

person("praskovja_nikitichna",
       mention("r1:Журавкино/57-6-148/1832/birth/f20/child", "praskovja_nikitichna"),
       mention("r1:Журавкино/57-6-153/1833/death/f36/deceased", "praskovja_nikitichna"))

person("prohor_ivanovich",
       mention("r1:Журавкино/12-1-229/1795/household/23/member37", "prokopij_ivanovich"),
       mention("r1:Журавкино/57-6-76/1811/marriage/2/groom", "prohor_ivanovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f13/father", "prohor_ivanovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m1/father", "prohor_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f7/father", "prohor_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f16/father", "prohor_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m39/father", "prohor_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/12/member4", "prokopij_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/12/member1", "prokopij_ivanovich"),
       name=Name(aliases=["Прокопий"]))

person("prokopij_kondratevich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m11/child", "prokopij_kondratevich"),
       mention("r1:Журавкино/57-6-153/1833/death/m18/deceased", "prokopij_kondratevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/14/member4", "prokopij_kondratevich"))

person("rodion_petrovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m14/child", "rodion_petrovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m12/deceased", "rodion_petrovich"))

person("tatjana_kapitonovna",
       mention("r1:Журавкино/57-6-52/1805/marriage/5/bride", "tatjana_kapitonovna"),
       mention("r1:Журавкино/57-6-63/1806/birth/f12/godmother", "tatjana_kapitonovna"),
       mention("r1:Журавкино/57-6-63/1806/birth/f15/godmother", "tatjana_kapitonovna"),
       mention("r1:Журавкино/57-6-65/1808/birth/f3/godmother", "tatjana_kapitonovna"),
       mention("r1:Журавкино/57-6-68/1809/birth/f1/godmother", "tatjana_kapitonovna"),
       mention("r1:Журавкино/57-1-391/1810/birth/f23/godmother", "tatjana_kapitonovna"),
       mention("r1:Журавкино/57-1-393/1814/birth/f9/mother", "tatjana_kapitonovna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/5/witness4", "tatjana_kapitonovna"),
       mention("r1:Журавкино/57-6-118/1826/marriage/1/witness4", "tatjana_kapitonovna"),
       mention("r1:Журавкино/57-6-153/1833/death/f41/deceased", "tatjana_kapitonovna"))

person("tatjana_spiridonovna",
       mention("r1:Журавкино/627-298-30/1794/marriage/1/bride", "tatjana_spiridonovna"),
       mention("r1:Журавкино/12-1-688/1816/household/3а/member4", "tatjana"),
       mention("r1:Журавкино/57-6-153/1833/death/f26/deceased", "tatjana_spiridonovna"))

person("petr_alekseevich_5",
       mention("r1:Журавкино/57-1-396/1819/birth/m23/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m14/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-1-402/1831/death/m12/relative1", "petr_alekseevich"))

person("efim_aleksandrovich",
       mention("r1:Журавкино/57-6-52/1805/birth/m5/godfather", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m20/godfather", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/f6/father", "efim_aleksandrovich"),
       mention("r1:Журавкино/12-1-443/1811/household/5/member1", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m3/father", "efim_aleksandrovich"),
       mention("r1:Журавкино/12-1-511/1815/household/4/member1", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m5/father", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-90/1816/death/f7/relative1", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f10/father", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-100/1820/death/f12/relative1", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f19/father", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f7/father", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f14/relative1", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-124/1827/death/f14/relative1", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m38/godfather", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f1/relative1", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m13/relative1", "efim_aleksandrovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f23/relative1", "efim_aleksandrovich"))

person("efim_rodionovich",
       mention("r1:Журавкино/57-6-45/1803/birth/m15/godfather", "efim_rodionovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/10/member4", "efim_rodionovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m4/father", "efim_rodionovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m7/father", "efim_rodionovich"),
       mention("r1:Журавкино/57-1-394/1815/death/m7/relative1", "efim_rodionovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/5/witness2", "efim_rodionovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/6/member1", "efim_rodionovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f5/father", "efim_rodionovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f5/father", "efim_rodionovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/13/witness2", "efim_rodionovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f9/godfather", "efim_rodionovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/4/member1", "efim_rodionovich"))

person("evdokija_efimovna",
       mention("r1:Журавкино/57-6-68/1809/birth/f6/child", "evdokija_efimovna"),
       mention("r1:Журавкино/12-1-511/1815/household/4/member5", "evdokija_efimovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f14/godmother", "evdokija_efimovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f1/godmother", "evdokija_efimovna"))

person("fedor_onisimovich",
       mention("r1:Журавкино/57-6-90/1816/birth/m13/child", "fedor_onisimovich"),
       mention("r1:Журавкино/57-1-395/1817/death/m5/deceased", "fedor_onisimovich"))

person("fevronija_artemievna",
       mention("r1:Журавкино/57-6-52/1805/birth/f2/godmother", "fevronija_artemievna"),
       mention("r1:Журавкино/57-6-65/1808/birth/f10/godmother", "fevronija_artemievna"),
       mention("r1:Журавкино/57-6-76/1811/birth/f4/godmother", "fevronija_artemievna"))

person("fevronija_semenovna",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member8", "fevronija"),
       mention("r1:Журавкино/57-6-96/1818/birth/f20/godmother", "fevronija_semenovna"),
       mention("r1:Журавкино/57-1-397/1823/birth/f11/godmother", "fevronija_semenovna"),
       mention("r1:Журавкино/57-6-114/1824/birth/f19/godmother", "fevronija_semenovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f51/godmother", "fevronija_semenovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f18/godmother", "fevronija_semenovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m31/godmother", "fevronija_semenovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/8/witness4", "fevronija_semenovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m29/godmother", "fevronija_semenovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member10", "fevronija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m3/godmother", "fevronija_semenovna"))

person("foka_ivanovich_4",
       mention("r1:Журавкино/57-6-63/1806/birth/f17/father", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/f5/father", "foka_ivanovich"))

person("foka_ivanovich_5",
       mention("r1:Журавкино/1049-10-90/1799/birth/m2/godfather", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m5/godfather", "foka_ivanovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m8/godfather", "foka_ivanovich"))

person("foka_ivanovich_6",
       mention("r1:Журавкино/57-6-36/1801/birth/f5/father", "foka_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f15/father", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f11/father", "foka_ivanovich"))

person("foka_ivanovich_7",
       mention("r1:Журавкино/57-6-65/1808/birth/m3/godfather", "foka_ivanovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m4/godfather", "foka_ivanovich"))

person("georgij_onisimovich",
       mention("r1:Журавкино/57-6-65/1808/birth/m9/child", "georgij_onisimovich"),
       mention("r1:Журавкино/57-6-68/1809/death/m2/deceased", "georgij_onisimovich"))

person("glikerija_ivanovna_3",
       mention("r1:Журавкино/57-6-36/1801/birth/f5/godmother", "glikerija_ivanovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f15/godmother", "glikerija_ivanovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f11/godmother", "glikerija_ivanovna"))

person("grigorij_ivanovich_4",
       mention("r1:Журавкино/57-6-68/1809/birth/m7/godfather", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m23/godfather", "grigorij_ivanovich"))

person("grigorij_timofeevich",
       mention("r1:Авдалово/281-1-31/1793/marriage/1/groom", "grigorij_timofeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member9", "grigorij_timofeevich"),
       mention("r1:Журавкино/1049-10-90/1799/birth/m2/father", "grigorij_timofeevich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m11/father", "grigorij_timofeevich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/f5/father", "grigorij_timofeevich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m5/father", "grigorij_timofeevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/f3/father", "grigorij_timofeevich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m8/father", "grigorij_timofeevich"),
       mention("r1:Журавкино/57-1-396/1819/death/m5/deceased", "grigorij_timofeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member1", "grigorij_timofeevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member22", "grigorij_timofeevich"))

# ai: С 1815 года священник в селе Троицком Шацкого уезда.
person("ilja_minaevich",
       mention("r1:Журавкино/57-6-76/1811/birth/m3/godfather", "ilja_minaevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f8/father", "ilja_minaevich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m5/godfather", "ilja_minaevich"),
       fixed=[Birth(Date(1797)), Death(after=1815), Residence("Троицкое"), Occupation("Священник")])

person("irina_ivanovna_4",
       mention("r1:Журавкино/57-6-76/1811/birth/f5/godmother", "irina_ivanovna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f6/godmother", "irina_ivanovna"))

person("ivan_efimovich_2",
       mention("r1:Журавкино/57-1-393/1814/birth/m7/child", "ivan_efimovich"),
       mention("r1:Журавкино/57-1-394/1815/death/m7/deceased", "ivan_efimovich"))

person("ivan_eliseevich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m7/godfather", "ivan_eliseevich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m4/godfather", "ivan_eliseevich"))

person("ivan_ivanovich_2",
       mention("r1:Журавкино/57-6-76/1811/birth/f5/father", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f6/father", "ivan_ivanovich"))

person("jakov_fedorovich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m7/father", "jakov_fedorovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m4/father", "jakov_fedorovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m7/godfather", "jakov_fedorovich"),
       mention("r1:Журавкино/57-1-391/1810/death/m7/deceased", "jakov_fedorovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m9/godfather", "jakov_fedorovich"))

# ai: Родился около 1755 года: в ревизии 1795 года ему 40 лет. Возраст «45» в записи о смерти 1811
# ai: года занижен: в 1795-м у него были сыновья 12 и 11 лет.
person("julian_longinovich",
       mention("r1:Журавкино/57-6-40а/1802/birth/m10/godfather", "julian_longinovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m8/godfather", "julian_longinovich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/6/member2", "julian_longinovich"),
       mention("r1:Журавкино/57-6-76/1811/death/m1/deceased", "julian_longinovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member12", "julian_longinovich"),
       implied("r1:Авдалово/12-1-1384;part-2/1834/household/6", "head", "egor_julianovich"))

person("konstantin_ivanovich",
       mention("r1:Журавкино/12-1-229/1795/household/11/member15", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-45/1803/marriage/1/groom", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m12/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m3/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m4/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m21/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m24/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f2/father", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m12/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m10/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m13/father", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m6/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m15/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m1/godfather", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f19/father", "konstantin_ivanovich"),
       mention("r1:Журавкино/57-1-396/1819/death/m12/deceased", "konstantin_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/9/member8", "konstantin_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/9/member9", "konstantin_ivanovich"))

person("marija_moiseevna",
       mention("r1:Журавкино/57-1-395/1817/birth/f5/child", "marija_moiseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member6", "marija_moiseevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/35/member13", "marija_moiseevna"))

person("mitrofan_alekseevich",
       mention("r1:Журавкино/57-6-52/1805/birth/f15/father", "mitrofan_alekseevich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member4", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m4/godfather", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m5/father", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/f2/father", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m7/godfather", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m9/father", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-1-394/1815/marriage/4/witness3", "mitrofan_alekseevich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member11", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/10/witness3", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m5/father", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m5/father", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m4/godfather", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m8/father", "mitrofan_alekseevich"),
       mention("r1:Журавкино/57-1-397/1823/death/m3/deceased", "mitrofan_alekseevich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member12", "mitrofan_alekseevich"))

person("pavel_ivanovich",
       mention("r1:Журавкино/57-6-148/1832/birth/m30/child", "pavel_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member11", "pavel_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member4", "pavel_ivanovich"))

person("praskovja_aleksandrovna",
       mention("r1:Журавкино/57-6-52/1805/birth/f11/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f15/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-6-68/1809/birth/f6/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-1-396/1819/birth/f21/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f19/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f23/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-6-114/1824/birth/f7/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f12/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f50/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f36/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f9/godmother", "praskovja_aleksandrovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m4/godmother", "praskovja_aleksandrovna"))

person("savelij_nikiforovich_3",
       mention("r1:Журавкино/57-1-391/1810/birth/m8/godfather", "savelij_nikiforovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m16/godfather", "savelij_nikiforovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m22/godfather", "savelij_nikiforovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m16/godfather", "savelij_nikiforovich"))

person("semen_efimovich",
       mention("r1:Журавкино/12-1-443/1811/household/5/member2", "semen_efimovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m3/child", "semen_efimovich"),
       mention("r1:Журавкино/12-1-511/1815/household/4/member3", "semen_efimovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m13/godfather", "semen_efimovich"))

person("trofim_vasilevich",
       mention("r1:Журавкино/57-6-63а/1807/birth/m8/child", "trofim_vasilevich"),
       mention("r1:Журавкино/57-6-65/1808/death/m9/deceased", "trofim_vasilevich"))

# ai: Родилась около 1772–1775 года: 23 года в ревизии 1795-го и 48 в записи о смерти 1823-го.
# ai: Возраст «18» в ревизии 1782 года — описка: отцу тогда было 29.
person("varvara_avraamovna",
       mention("r1:Журавкино/12-1-229/1795/household/17/member17", "varvara_avraamovna"),
       mention("r1:Журавкино/12-1-229/1795/household/49/member6", "varvara_avraamovna"),
       mention("r1:Журавкино/57-1-397/1823/death/f4/deceased", "varvara_avraamovna"))

person("varvara_ivanovna_4",
       mention("r1:Журавкино/57-6-63/1806/birth/f17/godmother", "varvara_ivanovna"),
       mention("r1:Журавкино/57-6-80/1813/birth/f5/godmother", "varvara_ivanovna"))

person("vasilij_grigorevich",
       mention("r1:Журавкино/57-6-40а/1802/birth/m10/father", "vasilij_grigorevich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m8/father", "vasilij_grigorevich"),
       mention("r1:Журавкино/57-6-65/1808/death/m9/relative1", "vasilij_grigorevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m16/father", "vasilij_grigorevich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member5", "vasilij_grigorevich"),
       mention("r1:Журавкино/57-6-76/1811/death/m3/relative1", "vasilij_grigorevich"),
       mention("r1:Журавкино/57-1-393/1814/birth/f10/father", "vasilij_grigorevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member11", "vasilij_grigorevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f7/father", "vasilij_grigorevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/2/member1", "vasilij_grigorevich"),
       mention("r1:Журавкино/57-6-168/1836/death/m21/deceased", "vasilij_grigorevich"))

person("agafja_kirillovna_2",
       mention("r1:Журавкино/57-6-65/1808/marriage/5/bride", "agafja_kirillovna"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member10", "agafja"),
       mention("r1:Журавкино/57-1-402/1831/birth/m31/mother", "agafja_kirillovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m29/mother", "agafja_kirillovna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/6/member7", "agafja"))

person("akilina_kuzminichna",
       mention("r1:Журавкино/57-1-400/1828/birth/f30/child", "akilina_kuzminichna"),
       mention("r1:Журавкино/57-1-402/1831/death/f8/deceased", "akilina_kuzminichna"))

person("aleksej_andreevich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/2/member4", "aleksej_andreevich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m2/father", "aleksej_andreevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/3/member6", "aleksej_andreevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m20/father", "aleksej_andreevich"),
       mention("r1:Журавкино/57-1-396/1819/death/m6/relative1", "aleksej_aleksandrovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m8/godfather", "aleksej_andreevich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f24/father", "aleksej_andreevich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m17/father", "aleksej_andreevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f7/father", "aleksej_andreevich"),
       mention("r1:Журавкино/57-6-124/1827/death/f4/relative1", "aleksej_andreevich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/3/witness2", "aleksej_andreevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m53/father", "aleksej_andreevich"),
       mention("r1:Журавкино/57-6-134/1830/death/m3/deceased", "aleksej_andreevich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/3/member1", "aleksej_andreevich"),
       name=Name(aliases=["Александрович"]))

person("anastasija_andreevna",
       mention("r1:Журавкино/57-6-102/1821/birth/f26/child", "anastasija_andreevna"),
       mention("r1:Журавкино/57-6-114/1824/death/f7/deceased", "anastasija_andreevna"))

person("anastasija_andreevna_2",
       mention("r1:Журавкино/57-6-52/1805/birth/f13/godmother", "anastasija_andreevna"),
       mention("r1:Журавкино/57-6-65/1808/birth/f1/godmother", "anastasija_andreevna"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f1/godmother", "anastasija_andreevna"),
       mention("r1:Журавкино/57-1-393/1814/birth/f1/godmother", "anastasija_andreevna"))

person("andrej_semenovich",
       mention("r1:Журавкино/57-6-80/1813/birth/m14/godfather", "andrej_semenovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m10/godfather", "andrej_semenovich"))

person("andrej_semenovich_2",
       mention("r1:Журавкино/57-6-79а/1812/birth/m11/godfather", "andrej_semenovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m1/godfather", "andrej_semenovich"))

person("darja_dementievna",
       mention("r1:Авдалово/627-255-24/1778/birth/f3/child", "darja_dementievna"),
       mention("r1:Журавкино/57-1-391/1810/birth/f17/godmother", "darja_dementievna"),
       mention("r1:Журавкино/57-6-80/1813/birth/f2/godmother", "darja_dementievna"),
       mention("r1:Журавкино/57-1-393/1814/birth/f10/godmother", "darja_dementievna"),
       mention("r1:Журавкино/57-6-96/1818/birth/f7/godmother", "darja_dementievna"),
       mention("r1:Журавкино/57-1-396/1819/birth/f3/godmother", "darja_dementievna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/3/witness4", "darja_dementievna"),
       mention("r1:Журавкино/57-1-400/1828/marriage/3/witness4", "darja_dementievna"),
       mention("r1:Журавкино/57-1-402/1831/marriage/3/witness4", "darja_dementievna"))

person("dementij_ivanovich",
       mention("r1:Авдалово/627-255-15/1773/birth/m12/child", "dementij_ivanovich"),
       mention("r1:Журавкино/1049-10-90/1800/birth/m4/father", "dementij_ivanovich"),
       mention("r1:Журавкино/57-6-65/1808/death/m8/relative1", "dementij_ivanovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m17/godfather", "dementij_ivanovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/3/member2", "dementij_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m9/father", "dementij_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/4/member6", "dementij_ivanovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m13/father", "dementij_ivanovich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/5/witness2", "dementij_ivanovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/8/member1", "dementij_ivanovich"))

person("efim_vasilevich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m18/godfather", "efim_vasilevich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m8/father", "efim_vasilevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f19/godfather", "efim_vasilevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/13/member5", "efim_vasilevich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m2/father", "efim_vasilevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/2/member4", "efim_vasilevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m14/father", "efim_vasilevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m8/father", "efim_vasilevich"),
       mention("r1:Журавкино/57-6-114/1824/death/m12/relative1", "efim_vasilevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m22/godfather", "efim_vasilevich"),
       mention("r1:Журавкино/57-6-134/1830/death/m1/deceased", "efim_vasilevich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/2/member2", "efim_vasilevich"))

# ai: Крепостной Кугушевых из Авдалова: так в ревизиях 1811, 1816 и 1834 годов; фамилия Енгалычевой
# ai: в метриках 1807 и 1819 годов — ошибка. Умер 31.10.1832 (мужская № 12); в венчании 1842 года (№
# ai: 10) назван отцом жениха Антропия, хотя его уже не было в живых.
person("egor_uljanovich",
       mention("r1:Журавкино/57-6-63а/1807/birth/m3/godfather", "egor_julianovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m13/godfather", "egor_julianovich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/6/member4", "egor_julianovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m17/father", "egor_julianovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member1", "egor_julianovich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/1/witness2", "georgij_julianovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m6/father", "egor_julianovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m6/father", "egor_julianovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m12/deceased", "egor_julianovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/6/member1", "egor_julianovich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/10/relative1", "egor_julianovich"),
       name=Name(aliases=["Георгий", "Ульянович"]))

person("evdokija_alekseevna",
       mention("r1:Журавкино/57-6-80/1813/birth/f7/godmother", "evdokija_alekseevna"),
       mention("r1:Журавкино/57-6-105/1822/birth/f6/godmother", "evdokija_alekseevna"))

person("evdokija_antonovna",
       mention("r1:Журавкино/57-6-80/1813/birth/f11/godmother", "evdokija_antonovna"),
       mention("r1:Журавкино/57-1-394/1815/birth/f6/godmother", "evdokija_antonovna"))

person("evdokija_fedorovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f10/child", "evdokija_fedorovna"),
       mention("r1:Журавкино/57-1-400/1828/death/f13/deceased", "evdokija_fedorovna"))

person("fedor_aleksandrovich",
       mention("r1:Журавкино/57-6-63/1807/marriage/1/groom", "fedor_aleksandrovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member11", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f11/father", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m12/godfather", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m5/father", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m11/godfather", "fedor_aleksandrovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member12", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m12/father", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f6/godfather", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f14/father", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m4/godfather", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m6/godfather", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f10/father", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-1-400/1828/death/f13/relative1", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f39/father", "fedor_aleksandrovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/2/member2", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/4/witness2", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f9/relative1", "fedor_aleksandrovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/3/witness1", "fedor_aleksandrovich"))

person("grigorij_ivanovich_5",
       mention("r1:Журавкино/57-6-79а/1812/birth/m4/godfather", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m37/godfather", "grigorij_ivanovich"))

person("grigorij_zaharovich",
       mention("r1:Журавкино/57-6-65/1808/marriage/4/groom", "grigorij_zaharovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member12", "grigorij_zaharovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m19/father", "grigorij_zaharovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m1/father", "grigorij_zaharovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/7/witness3", "grigorij_zaharovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member3", "grigorij_zaharovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f6/father", "grigorij_zaharovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f32/father", "grigorij_zaharovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/14/witness2", "grigorij_zaharovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m12/father", "grigorij_zaharovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/2/member3", "grigorij_zaharovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m3/godfather", "grigorij_zaharovich"))

person("irina_jakovlevna_2",
       mention("r1:Журавкино/57-6-96/1818/birth/f5/child", "irina_jakovlevna"),
       mention("r1:Журавкино/57-1-396/1819/death/f14/deceased", "irina_jakovlevna"))

person("ivan_efimovich_3",
       mention("r1:Журавкино/57-6-96/1818/birth/m3/godfather", "ivan_efimovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m15/godfather", "ivan_efimovich"))

person("ivan_ivanovich_3",
       mention("r1:Журавкино/57-6-96/1818/birth/m16/father", "ivan_ivanovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m3/father", "ivan_ivanovich"))

person("ivan_ivanovich_4",
       mention("r1:Журавкино/57-6-80/1813/birth/m16/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m2/godfather", "ivan_ivanovich"))

person("ivan_ivanovich_5",
       mention("r1:Журавкино/57-6-79а/1812/birth/m18/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m19/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m12/godfather", "ivan_ivanovich"))

person("ivan_ivanovich_6",
       mention("r1:Журавкино/57-6-96/1818/birth/m16/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m3/godfather", "ivan_ivanovich"))

person("ivan_semenovich_5",
       mention("r1:Журавкино/57-6-79а/1812/birth/m6/godfather", "ivan_semenovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m8/godfather", "ivan_semenovich"))

person("ivan_stepanovich",
       mention("r1:Журавкино/57-6-96/1818/birth/m3/child", "ivan_stepanovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m8/deceased", "ivan_stepanovich"))

person("natalja_terentievna",
       mention("r1:Журавкино/57-1-394/1815/birth/f4/godmother", "natalja_terentevna"),
       mention("r1:Журавкино/57-1-395/1817/birth/f16/godmother", "natalja_terentevna"),
       mention("r1:Журавкино/57-6-100/1820/birth/f6/godmother", "natalja_terentevna"))

person("nikon_efimovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m8/child", "nikon_efimovich"),
       mention("r1:Журавкино/57-6-114/1824/death/m12/deceased", "nikon_efimovich"))

person("pelageja_grigorevna_2",
       mention("r1:Журавкино/57-6-131/1829/birth/f40/child", "pelageja_grigorevna"),
       mention("r1:Журавкино/57-1-402/1831/death/f1/deceased", "pelageja_grigorevna"))

person("petr_grigorevich_2",
       mention("r1:Журавкино/57-6-79а/1812/birth/m15/godfather", "petr_grigorevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m12/godfather", "petr_grigorevich"))

person("praskovja_alekseevna",
       mention("r1:Журавкино/57-6-90/1816/birth/f3/godmother", "praskovja_alekseevna"),
       mention("r1:Журавкино/57-1-395/1817/birth/f5/godmother", "praskovja_alekseevna"))

person("praskovja_ivanovna_2",
       mention("r1:Журавкино/57-1-393/1814/birth/f7/godmother", "praskovja_ivanovna"),
       mention("r1:Журавкино/57-6-90/1816/birth/f12/godmother", "praskovja_ivanovna"))

person("praskovja_trofimovna",
       mention("r1:Журавкино/57-1-394/1815/birth/f1/godmother", "praskovja_trofimovna"),
       mention("r1:Журавкино/57-1-396/1819/birth/f16/godmother", "praskovja_trofimovna"),
       mention("r1:Журавкино/57-6-100/1820/birth/f10/godmother", "praskovja_trofimovna"))

person("prohor_stepanovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m28/child", "prohor_stepanovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m6/deceased", "prohor_stepanovich"))

person("savelij_ivanovich_3",
       mention("r1:Журавкино/57-6-90/1816/birth/m4/godfather", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m1/godfather", "savelij_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m3/godfather", "savelij_ivanovich"))

person("savelij_ivanovich_4",
       mention("r1:Журавкино/57-6-96/1818/birth/m11/godfather", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m11/godfather", "savelij_ivanovich"))

person("savva_grigorevich",
       mention("r1:Журавкино/57-6-90/1816/birth/m18/child", "savva_grigorevich"),
       mention("r1:Журавкино/57-1-395/1817/death/m2/deceased", "savvatij_grigorevich"))

person("trofim_maksimovich",
       mention("r1:Журавкино/1049-10-90/1800/birth/m4/godfather", "trofim_maksimovich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member11", "trofim_maksimovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m9/godfather", "trofim_maksimovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/2/member1", "trofim_maksimovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m13/godfather", "trofim_maksimovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m32/godfather", "trofim_maksimovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/3/member1", "trofim_maksimovich"))

person("trofim_martinovich",
       mention("r1:Журавкино/12-1-229/1795/household/56/member5", "trofim_mironovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m6/father", "trofim_martinovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f3/father", "trofim_martinovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f15/father", "trofim_martinovich"),
       mention("r1:Журавкино/57-6-65/1808/death/f8/relative1", "trofim_martinovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m6/father", "trofim_martinovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m8/father", "trofim_martinovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m8/relative1", "trofim_martinovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/83/member1", "trofim_mironovich"),
       name=Name(aliases=["Миронович"]))

person("vasilij_alekseevich",
       mention("r1:Журавкино/1049-10-90/1800/birth/m9/father", "vasilij_alekseevich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f1/father", "vasilij_alekseevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m10/godfather", "vasilij_alekseevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/6/member2", "vasilij_grigorevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m1/father", "vasilij_alekseevich"),
       mention("r1:Журавкино/57-6-80/1813/death/m9/deceased", "vasilij_alekseevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/5/member10", "vasilij_grigorevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member17", "vasilij_grigorevich"),
       name=Name(aliases=["Григорьевич"]))

person("vasilij_stepanovich",
       mention("r1:Журавкино/12-1-229/1795/household/4/member19", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-6-40а/1801/marriage/1/groom", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f12/father", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f11/father", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f7/father", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m8/father", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m24/godfather", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m5/relative1", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f9/father", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m12/godfather", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m23/godfather", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/2/witness1", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f14/godfather", "vasilij_stepanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f8/godfather", "vasilij_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/53/member1", "vasilij_stepanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/60/member1", "vasilij_stepanovich"),
       fixed=[Birth(Date(1783, circa=True))])

person("andrej_semenovich_3",
       mention("r1:Журавкино/57-6-102/1821/birth/f26/father", "andrej_semenovich"),
       mention("r1:Журавкино/57-6-114/1824/death/f7/relative1", "andrej_semenovich"))

person("terentij_ivanovich",
       mention("r1:Журавкино/57-6-80/1813/birth/m12/child", "terentij_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m9/deceased", "terentij_ivanovich"))

person("agafja_alekseevna",
       mention("r1:Журавкино/57-6-124/1827/birth/f7/child", "agafja_alekseevna"),
       mention("r1:Журавкино/57-6-124/1827/death/f4/deceased", "agafja_alekseevna"))

person("agafja_gavriilovna_2",
       mention("r1:Журавкино/57-6-102/1821/birth/f4/godmother", "agafja_gavriilovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f23/godmother", "agafja_gavriilovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m40/godmother", "agafja_gavriilovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f7/godmother", "agafja_gavriilovna"))

person("akilina_lvovna",
       mention("r1:Журавкино/57-6-131/1829/birth/f23/child", "akilina_lvovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member13", "akilina_lvovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member11", "akilina_lvovna"))

person("anastasija_vasilevna_2",
       mention("r1:Журавкино/57-6-102/1821/birth/f20/godmother", "anastasija_vasilevna"),
       mention("r1:Журавкино/57-1-397/1823/birth/f16/godmother", "anastasija_vasilevna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f28/godmother", "anastasija_vasilevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m39/godmother", "anastasija_vasilevna"))

person("darja_ivanovna_2",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member9", "darja"),
       mention("r1:Журавкино/57-6-102/1821/birth/f15/godmother", "darja_ivanovna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f26/godmother", "darja_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f4/mother", "darja_ivanovna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member11", "darja"))

person("ekaterina_andreevna",
       mention("r1:Журавкино/57-6-96/1818/birth/m25/mother", "ekaterina_andreevna"),
       mention("r1:Журавкино/57-6-100/1820/birth/f14/godmother", "ekaterina_andreevna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f10/godmother", "ekaterina_andreevna"))

person("ekaterina_andreevna_2",
       mention("r1:Журавкино/57-6-102/1821/birth/f14/godmother", "ekaterina_andreevna"),
       mention("r1:Журавкино/57-6-114/1824/birth/f6/godmother", "ekaterina_andreevna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f39/godmother", "ekaterina_andreevna"))

person("evdokija_stepanovna_2",
       mention("r1:Журавкино/57-1-397/1823/birth/f13/godmother", "evdokija_stepanovna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f7/godmother", "evdokija_stepanovna"))

person("fedor_zaharovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member14", "fedor_zaharovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member8", "fedor_zaharovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m11/father", "fedor_zaharovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m18/father", "fedor_zaharovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m43/father", "fedor_zaharovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m43/father", "fedor_zaharovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/3/member1", "fedor_zaharovich"))

person("grigorij_ivanovich_6",
       mention("r1:Журавкино/57-1-396/1819/birth/m2/godfather", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m15/godfather", "grigorij_ivanovich"))

person("grigorij_vasilevich",
       mention("r1:Журавкино/57-6-124/1827/birth/m1/child", "grigorij_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/79/member9", "grigorij_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/89/member5", "grigorij_vasilevich"))

person("hariton_iakimovich",
       mention("r1:Журавкино/57-1-397/1823/birth/m15/child", "hariton_iakimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member7", "hristofor_iakimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member2", "hariton_iakimovich"),
       name=Name(aliases=["Христофор"]),
       reject=[Reject(Birth(Date(1823, 9, 26)))])

person("ivan_efimovich_4",
       mention("r1:Журавкино/57-6-102/1821/birth/m7/godfather", "ivan_efimovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m8/godfather", "ivan_efimovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m45/godfather", "ivan_efimovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f24/godfather", "ivan_efimovich"))

person("ivan_ivanovich_7",
       mention("r1:Журавкино/57-6-100/1820/birth/m8/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m6/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m36/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m16/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m33/godfather", "ivan_ivanovich"))

person("ivan_ivanovich_9",
       mention("r1:Журавкино/57-1-396/1819/birth/m12/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m12/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m36/godfather", "ivan_ivanovich"))

person("ivan_semenovich_6",
       mention("r1:Журавкино/57-6-100/1820/birth/m13/godfather", "ivan_semenovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m14/godfather", "ivan_semenovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m51/godfather", "ivan_semenovich"))

person("marfa_vasilevna_2",
       mention("r1:Журавкино/57-1-402/1831/birth/f22/child", "marfa_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/79/member7", "marfa_vasilevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/89/member8", "marfa_vasilevna"))

person("marija_maksimovna",
       mention("r1:Журавкино/57-1-396/1819/birth/f2/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f12/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f24/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-114/1824/birth/f24/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f14/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f7/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f30/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f6/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f11/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f20/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m27/godmother", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f20/godmother", "marija_maksimovna"))

person("marija_minaevna",
       mention("r1:Журавкино/57-1-396/1819/birth/f19/godmother", "marija_minaevna"),
       mention("r1:Журавкино/57-6-114/1824/birth/f20/godmother", "marija_minaevna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f38/godmother", "marija_minaevna"),
       mention("r1:Журавкино/57-1-400/1828/marriage/7/witness4", "marija_minaevna"),
       mention("r1:Журавкино/57-1-400/1828/marriage/8/witness4", "marija_minaevna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/14/witness4", "marija_minaevna"))

person("marina_matveevna",
       mention("r1:Журавкино/57-1-397/1823/birth/f10/child", "marina_matveevna"),
       mention("r1:Журавкино/57-6-118/1826/death/f4/deceased", "marina_matveevna"))

person("pelageja_ivanovna_2",
       mention("r1:Журавкино/57-1-397/1823/birth/f19/godmother", "pelageja_ivanovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f27/godmother", "pelageja_ivanovna"),
       fixed=[Residence("Авдалово")])

person("petr_lvovich",
       mention("r1:Журавкино/57-6-118/1826/birth/m22/child", "petr_lvovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member10", "petr_lvovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member2", "petr_lvovich"),
       fixed=[Birth(Date(1826, 6, 10))])

person("semen_emeljanovich",
       mention("r1:Журавкино/12-1-688/1816/household/9/member1", "semen_emeljanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m2/father", "semen_emeljanovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f19/father", "semen_emeljanovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f38/father", "semen_emeljanovich"))

person("timofej_tihonovich",
       mention("r1:Журавкино/350-2-1074/1762/household/3/member3", "timofej_tihonovich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m12/father", "timofej_tihonovich"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member2", "timofej_tihonovich"),
       implied("r1:Журавкино/12-1-1385/1834/household/22", "head", "grigorij_timofeevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member21", "timofej"))

person("vassa_vasilevna",
       mention("r1:Журавкино/57-6-131/1829/birth/f30/child", "vassa_vasilevna"),
       mention("r1:Журавкино/57-6-134/1830/death/f7/deceased", "vassa_vasilevna"))

person("agafja_egorovna_3",
       mention("r1:Журавкино/57-6-118/1826/birth/f23/godmother", "agafja_egorovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f33/godmother", "agafja_egorovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/m45/godmother", "agafja_egorovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f24/godmother", "agafja_egorovna"))

person("fedor_rodionovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m8/child", "fedor_rodionovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member4", "fedor_rodionovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member2", "fedor_rodionovich"))

person("glikerija_ivanovna_4",
       mention("r1:Журавкино/57-6-114/1824/birth/m30/godmother", "glikerija_ivanovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f13/godmother", "glikerija_ivanovna"))

person("iona_savelievich",
       mention("r1:Журавкино/57-6-124/1827/birth/m48/child", "iona_savelevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m4/deceased", "iona_savelevich"))

person("ivan_ivanovich_10",
       mention("r1:Журавкино/57-6-114/1824/birth/m21/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m1/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f22/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m9/godfather", "ivan_ivanovich"))

person("ivan_rodionovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m47/child", "ivan_rodionovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m7/deceased", "ivan_rodionovich"))

person("matrona_maksimovna",
       mention("r1:Журавкино/57-6-134/1830/birth/f18/child", "matrona_maksimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member16", "matrona_maksimovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/49/member9", "matrona_maksimovna"))

person("natalja_nikitichna",
       mention("r1:Журавкино/57-6-114/1824/birth/f4/godmother", "natalja_nikitichna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m13/godmother", "natalja_nikitichna"))

person("savva_savelievich",
       mention("r1:Журавкино/12-1-229/1795/household/37/member10", "savva_savelevich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/10/groom", "savelij_savelevich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f33/father", "savva_savelevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m48/father", "savelij_savelevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m4/relative1", "savelij_savelevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f19/father", "savva_savelevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/33/member2", "savva_savelevich"),
       name=Name(given="Савелий", aliases=["Савва"]))

person("artemij_konstantinovich",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member12", "artemij_konstantinovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/2/member3", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m44/godfather", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m52/godfather", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f29/father", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f31/godfather", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m2/godfather", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f49/godfather", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f1/godfather", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/7/witness1", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f6/father", "artemij_konstantinovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/3/member4", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/3/witness2", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-168/1836/death/f14/relative1", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f3/father", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f10/godfather", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/1/witness2", "artemij_konstantinovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/3/witness2", "artemij_konstantinovich"))

person("darja_kirillovna_2",
       mention("r1:Журавкино/57-6-134/1830/birth/f13/godmother", "darja_kirillovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f24/godmother", "darja_kirillovna"))

person("fedot_isaakievich",
       mention("r1:Журавкино/57-6-134/1830/birth/m19/child", "fedot_isaakievich"),
       mention("r1:Журавкино/57-1-402/1831/death/m19/deceased", "fedot_isaakievich"))

person("feodosija_fedotovna",
       mention("r1:Журавкино/57-6-134/1830/birth/m35/godmother", "feodosija_fedotovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m33/godmother", "feodosija_fedotovna"))

person("grigorij_matveevich",
       mention("r1:Журавкино/57-6-148/1832/birth/m34/child", "grigorij_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/24/member9", "grigorij_matveevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member5", "grigorij_matveevich"),
       fixed=[Birth(Date(1832, 11, 17))])

person("iona_adrianovich",
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member7", "iona_adrianovich"),
       mention("r1:Журавкино/12-1-688/1816/household/2а/member5", "iona_adrianovich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/1/groom", "iona_adrianovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f8/father", "iona_adrianovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m22/father", "iona_adrianovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2/member3", "iona_adrianovich"))

person("matrona_emeljanovna",
       mention("r1:Журавкино/57-6-134/1830/marriage/1/bride", "matrona_emeljanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m22/mother", "matrona_emeljanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/2/member6", "matrona"))

person("natalja_ivanovna_2",
       mention("r1:Журавкино/57-6-134/1830/birth/f15/godmother", "natalja_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m35/godmother", "natalja_ivanovna"))

person("semen_adrianovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/15/member4", "semen_adrianovich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member4", "semen_adrianovich"),
       mention("r1:Журавкино/57-1-393/1814/death/m6/relative1", "semen_adrianovich"),
       mention("r1:Журавкино/12-1-688/1816/household/2а/member2", "semen_adrianovich"))

person("afanasija_jakovlevna",
       mention("r1:Авдалово/627-255-3/1764/birth/f6/child", "afanasija_jakovlevna"),
       mention("r1:Журавкино/12-1-229/1795/household/40/member5", "afanasija_jakovlevna"),
       mention("r1:Журавкино/12-1-229/1795/household/58/member3", "afanasija_jakovlevna"))

person("agafja_egorovna_4",
       mention("r1:Журавкино/57-1-400/1828/birth/f14/godmother", "agafja_egorovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/m40/godmother", "agafja_egorovna"))

person("agap_dmitrievich",
       mention("r1:Журавкино/57-6-118/1826/birth/m11/child", "agapit_dmitrievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member17", "agapit_dmitrievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member4", "agapit_dmitrievich"),
       name=Name(given="Агап", aliases=["Агапит"]),
       known=[Known(Name(surname="Ермилкин"))])

person("agrippina_pavlovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f4/godmother", "agrippina_pavlovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m10/godmother", "agrippina_pavlovna"))

person("anastasija_vasilevna_3",
       mention("r1:Журавкино/57-6-131/1829/birth/f35/godmother", "anastasija_vasilevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m33/godmother", "anastasija_vasilevna"))

person("efrem_naumovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m4/child", "efrem_naumovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member7", "efrem_naumovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m22/deceased", "efrem_naumovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/71/member5", "efrem_naumovich"))

person("fedor_dmitrievich",
       mention("r1:Журавкино/57-6-148/1832/birth/m11/child", "fedor_dmitrievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member18", "fedor_dmitrievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member5", "fedor_dmitrievich"),
       reject=[Reject(Birth(Date(1832, 4, 20)))])

person("fedor_rodionovich_2",
       mention("r1:Журавкино/57-6-68/1809/death/m6/relative1", "fedor_rodionovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/10/member5", "fedor_rodionovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m7/father", "fedor_rodionovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m10/relative1", "fedor_rodionovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/6/member4", "fedor_rodionovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f3/father", "fedor_rodionovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f18/father", "fedor_rodionovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m27/father", "fedor_rodionovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m10/father", "fedor_rodionovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m5/relative1", "fedor_rodionovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/5/member1", "fedor_rodionovich"))

person("feodosija_sergeevna_2",
       mention("r1:Журавкино/57-1-400/1828/birth/f6/godmother", "feodosija_sergeevna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f34/godmother", "feodosija_sergeevna"))

person("foka_ivanovich_9",
       mention("r1:Журавкино/57-6-134/1830/birth/m2/godfather", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f1/godfather", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f12/godfather", "foka_ivanovich"))

person("ivan_alekseevich",
       mention("r1:Журавкино/57-6-131/1829/birth/m32/godfather", "ivan_alekseevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m15/godfather", "ivan_alekseevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m37/godfather", "ivan_alekseevich"))

person("mitrofan_fedorovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m27/child", "mitrofan_fedorovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m5/deceased", "mitrofan_fedorovich"))

person("natalja_naumovna",
       mention("r1:Журавкино/57-6-131/1829/birth/f34/child", "natalja_naumovna"),
       mention("r1:Журавкино/57-6-134/1830/death/f12/deceased", "natalja_naumovna"))

person("nikita_ivanovich",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member9", "nikita_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/4/member8", "nikita_ivanovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f24/father", "nikita_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f37/father", "nikita_ivanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m1/godfather", "nikita_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m25/father", "nikita_ivanovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/6/member1", "nikita_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m19/father", "nikita_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m14/relative1", "nikita_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m6/relative1", "nikita_ivanovich"))

person("pelageja_nikiforovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f29/godmother", "pelageja_nikiforovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/m46/godmother", "pelageja_nikiforovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m11/godmother", "pelageja_nikiforovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member14", "pelageja_nikiforovna"))

person("petr_naumovich",
       mention("r1:Журавкино/57-6-114/1824/birth/m35/child", "petr_naumovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m14/deceased", "petr_naumovich"))

person("semen_fedorovich_2",
       mention("r1:Журавкино/57-6-68/1809/birth/m3/child", "semen_fedorovich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/2/member7", "semen_fedorovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member7", "semen"),
       mention("r1:Журавкино/57-1-400/1828/birth/f49/father", "semen_fedorovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f32/father", "semen_fedorovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m37/godfather", "semen_fedorovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member9", "semen_fedorovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2г/member1", "semen_fedorovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f2/father", "semen_fedorovich"),
       mention("r1:Журавкино/57-1-404/1835/death/f19/relative1", "semen_fedorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f9/father", "semen_fedorovich"),
       mention("r1:Журавкино/57-6-181/1838/death/f2/relative1", "semen_fedorovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f40/father", "semen_fedorovich"))

person("agafja_egorovna_5",
       mention("r1:Журавкино/57-6-124/1827/birth/f43/godmother", "agafja_egorovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/m12/godmother", "agafja_egorovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m3/godmother", "agafja_egorovna"))

person("akilina_jakovlevna",
       mention("r1:Журавкино/57-6-131/1829/birth/f30/godmother", "akilina_jakovlevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f22/godmother", "akilina_jakovlevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/79/member3", "akilina_jakovlevna"))

person("aleksandr_mihajlovich",
       mention("r1:Журавкино/57-1-400/1828/marriage/7/groom", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/8/witness2", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m15/godfather", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m18/godfather", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f38/father", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m3/godfather", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f8/relative1", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2в/member1", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f26/father", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m2/relative1", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f18/relative1", "aleksandr_mihajlovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f19/relative1", "aleksandr_mihajlovich"))

person("andrej_evtropievich",
       mention("r1:Журавкино/57-6-134/1830/birth/m39/child", "andrej_evtropievich"),
       mention("r1:Журавкино/57-6-134/1830/death/m21/deceased", "andrej_evtropievich"))

person("evtropij_jakovlevich",
       mention("r1:Журавкино/57-1-395/1817/marriage/4/groom", "evtropij_jakovlevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m3/father", "evtropij_jakovlevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f17~нояб/father", "evtropij_jakovlevich"),
       mention("r1:Журавкино/57-6-118/1826/death/m12/relative1", "evtropij_jakovlevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f41/father", "evtropij_jakovlevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m39/father", "evtropij_jakovlevich"),
       mention("r1:Журавкино/57-6-134/1830/death/m21/relative1", "evtropij_jakovlevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m7/father", "evtropij_jakovlevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/54/member3", "evtropij_iosifovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f19/father", "evtropij_jakovlevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m35/father", "evtropij_jakovlevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/61/member2", "evtropij_jakovlevich"),
       name=Name(aliases=["Антропий", "Иосифович"]),
       known=[Known(Name(surname="Яшкин"))])

person("fedor_ermolaevich",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member5", "fedor_ermolaevich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member3", "fedor_ermolaevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m27/father", "fedor_ermolaevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m8/father", "fedor_ermolaevich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member5", "fedor_ermolaevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f4/father", "fedor_ermilovich"),
       fixed=[Name(aliases=["Ермилович"])])

person("irina_feofilaktovna",
       mention("r1:Журавкино/57-6-118/1826/birth/f15/godmother", "irina_feofilaktovna"),
       mention("r1:Журавкино/57-6-124/1827/birth/f53/godmother", "irina_feofilaktovna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f45/godmother", "irina_feofilaktovna"))

person("irina_vasilevna",
       mention("r1:Журавкино/57-6-124/1827/birth/f42/godmother", "irina_vasilevna"),
       mention("r1:Журавкино/57-6-134/1830/birth/m19/godmother", "irina_vasilevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m17/godmother", "irina_vasilevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f25/godmother", "irina_vasilevna"))

person("kliment_evtropievich",
       mention("r1:Журавкино/57-6-100/1820/birth/m3/child", "kliment_evtropievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/54/member5", "kliment_evtropievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/61/member3", "kliment_evtropievich"),
       reject=[Reject(Birth(Date(1820, 1, 20)))],
       known=[Known(Name(surname="Яшкин"))])

person("maksim_matveevich",
       mention("r1:Журавкино/57-6-131/1829/birth/m17/child", "maksim_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/24/member8", "maksim_matveevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member4", "maksim_matveevich"))

person("marija_makarovna",
       mention("r1:Журавкино/1049-10-90/1800/birth/f3/child", "marija_makarovna"),
       mention("r1:Журавкино/57-1-395/1817/marriage/4/bride", "marija_makarovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m7/mother", "marija_makarovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/54/member4", "marija"),
       mention("r1:Журавкино/57-1-404/1835/birth/f19/mother", "marija_makarovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m35/mother", "marija_makarovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/61/member5", "marija_makarovna"))

person("matrona_ivanovna",
       mention("r1:Журавкино/57-6-131/1829/birth/f29/godmother", "matrona_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f6/godmother", "matrona_ivanovna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member15", "matrona"),
       mention("r1:Журавкино/57-6-172/1837/birth/f3/godmother", "matrona_ivanovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f10/mother", "matrona_ivanovna"))

person("nadezhda_aleksandrovna",
       mention("r1:Журавкино/57-6-131/1829/birth/f38/child", "nadezhda_aleksandrovna"),
       mention("r1:Журавкино/57-6-148/1832/death/f8/deceased", "nadezhda_aleksandrovna"))

person("semen_terentievich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/5/member6", "semen_terentevich"),
       mention("r1:Журавкино/57-6-76/1811/marriage/7/groom", "semen_terentevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member3", "semen_terentevich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m21/father", "semen_terentevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f51/father", "semen_terentevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f18/father", "semen_terentevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/10/member2", "semen_terentevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m3/father", "semen_terentevich"),
       mention("r1:Журавкино/57-6-168/1836/death/f12/relative1", "semen_terentevich"),
       mention("r1:Журавкино/57-6-172/1837/death/f16/relative1", "semen_terentevich"),
       mention("r1:Журавкино/57-6-172/1837/death/m22/relative1", "semen_terentevich"))

person("stepanida_ivanovna_2",
       mention("r1:Журавкино/57-1-396/1819/birth/f22/child", "stepanida_ivanovna"),
       mention("r1:Журавкино/57-6-100/1820/death/f13/deceased", "stepanida_ivanovna"),
       fixed=[Name(aliases=["Стефанида"])])

person("tatjana_ivanovna",
       mention("r1:Журавкино/57-6-90/1816/birth/f1/child", "tatjana_ivanovna"),
       mention("r1:Журавкино/57-6-96/1818/death/f1/deceased", "tatjana_ivanovna"))

person("vasilij_evtropievich",
       mention("r1:Журавкино/57-6-148/1832/birth/m7/child", "vasilij_evtropievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/54/member6", "vasilij_evtropievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/61/member4", "vasilij_evtropievich"))

person("andrej_grigorevich_2",
       mention("r1:Журавкино/57-6-118/1826/birth/m43/godfather", "andrej_grigorevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f13/godfather", "andrej_grigorevich"))

person("ivan_antonovich",
       mention("r1:Журавкино/57-6-134/1830/birth/m29/godfather", "ivan_antonovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m6/godfather", "ivan_antonovich"))

person("praskovja_ivanovna_4",
       mention("r1:Журавкино/57-6-124/1827/birth/f46/child", "praskovja_ivanovna"),
       mention("r1:Журавкино/57-1-400/1828/death/f15/deceased", "praskovja_ivanovna"))

person("praskovja_petrovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f21/godmother", "praskovja_petrovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f53/godmother", "praskovja_petrovna"))

person("tatjana_filippovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f4/child", "tatjana_filippovna"),
       mention("r1:Журавкино/57-6-131/1829/death/f11/deceased", "tatjana_filippovna"))

person("ivan_ivanovich_12",
       mention("r1:Журавкино/57-6-124/1827/birth/f46/father", "ivan_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/death/f15/relative1", "ivan_ivanovich"))

person("vasilij_tarasovich",
       mention("r1:Журавкино/57-6-90/1816/marriage/1/groom", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m15/father", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m15/relative1", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-6-102/1821/death/m11/relative1", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m30/father", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/12/witness1", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f42/father", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f7/relative1", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/15/witness2", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/18/witness2", "vasilij_tarasovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/7/member1", "vasilij_tarasovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f23/father", "vasilij_tarasovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/7/member1", "vasilij_tarasovich"),
       known=[Known(Name(surname="Косолапов"))])

person("dmitrij_artemievich",
       mention("r1:Журавкино/350-2-1071/1745/household/29/member1", "dmitrij_artemievich"),
       mention("r1:Журавкино/350-2-1074/1762/household/29/member1", "dmitrij_artemievich"),
       mention("r1:Журавкино/12-1-229/1795/household/28/member1", "dmitrij_artemievich"))

person("ekaterina_eliseevna",
       mention("r1:Журавкино/57-6-90/1816/marriage/1/bride", "ekaterina_eliseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/7/member2", "ekaterina"),
       mention("r1:Журавкино/57-1-404/1835/birth/f23/mother", "ekaterina_eliseevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/7/member4", "ekaterina_eliseevna"))

person("ivan_vasilevich_2",
       mention("r1:Журавкино/57-1-396/1819/birth/m15/child", "ivan_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/death/m15/deceased", "ivan_vasilevich"))

person("nestor_tarasovich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m21/child", "nestor_tarasovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/7/member4", "nestor_tarasovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/7/member3", "nestor_tarasovich"))

person("praskovja_vasilevna",
       mention("r1:Журавкино/57-6-131/1829/birth/f42/child", "praskovja_vasilevna"),
       mention("r1:Журавкино/57-6-148/1832/death/f7/deceased", "praskovja_vasilevna"))

person("juliana_alekseevna",
       mention("r1:Авдалово/627-255-18/1774/marriage/2/bride", "juliana_alekseevna"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member17", "juliana_alekseevna"))

person("afanasij_ivanovich",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member5", "afanasij_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/5/member3", "afanasij_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f45/father", "afanasij_ivanovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/4/member4", "afanasij_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/death/f10/relative1", "afanasij_ivanovich"))

person("afanasij_mitrofanovich",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member6", "afanasij_mitrofanovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m5/child", "afanasij_mitrofanovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member13", "afanasij_mitrofanovich"))

person("aleksandr_avvakumovich",
       mention("r1:Авдалово/627-255-18/1774/marriage/2/groom", "aleksandr_avvakumovich"),
       mention("r1:Авдалово/627-298-12/1782/birth/f17/father", "aleksandr_avvakumovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m18/godfather", "aleksandr_avvakumovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member8", "aleksandr_avvakumovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member1", "aleksandr_avvakumovich"),
       mention("r1:Журавкино/57-6-105/1822/death/m5/deceased", "aleksandr_avvakumovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/2/member1", "aleksandr_avvakumovich"))

person("aleksej_lavrentievich",
       mention("r1:Авдалово/627-298-12/1782/birth/m9/father", "aleksej_lavrentievich"),
       mention("r1:Журавкино/57-6-36/1801/death/m2/deceased", "aleksej_lavrentievich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member1", "aleksej_lavrentievich"),
       implied("r1:Авдалово/12-1-687;part-4/1816/household/1", "head", "ermolaj_alekseevich"),
       implied("r1:Авдалово/12-1-1386/1834/household/1", "head", "ermolaj_alekseevich"))

person("dmitrij_mihajlovich",
       mention("r1:Журавкино/57-6-40а/1802/birth/m12/child", "dmitrij_mihajlovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/1/member6", "dmitrij_mihajlovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1б/member1", "dmitrij_mihajlovich"))

person("efrosinija_antonovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f43/child", "efrosinija_antonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member12", "efrosinija_antonovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/17/member7", "efrosinija_antonovna"))

person("ermil_alekseevich",
       mention("r1:Журавкино/57-6-40а/1802/birth/f1/father", "ermil_alekseevich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m12/father", "ermil_alekseevich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m11/godfather", "ermolaj_alekseevich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m6/godfather", "ermil_alekseevich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member2", "ermolaj_alekseevich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member1", "ermolaj_alekseevich"),
       mention("r1:Журавкино/57-1-395/1817/death/f10/relative1", "ermolaj_alekseevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f1/father", "ermolaj_alekseevich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/1/witness1", "ermolaj_alekseevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f7/father", "ermolaj_alekseevich"),
       mention("r1:Журавкино/57-6-100/1820/death/f9/relative1", "ermolaj_alekseevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m16/deceased", "ermolaj_alekseevich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member1", "ermolaj_alekseevich"),
       name=Name(given="Ермолай", aliases=["Ермил"]))

person("feodul_mihajlovich",
       mention("r1:Журавкино/57-6-63а/1807/birth/m6/child", "feodul_mihajlovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/1/member7", "feodul_mihajlovich"))

person("iakim_nestorovich",
       mention("r1:Авдалово/627-255-18/1774/birth/f8/father", "iakim_nestorovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/m10/father", "iakim_nestorovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member1", "iakim_nestorovich"))

person("ivan_iakimovich_3",
       mention("r1:Журавкино/57-1-389а/1804/birth/m23/father", "ivan_iakimovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m21/godfather", "ivan_iakimovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member3", "ivan_iakimovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/4/member1", "ivan_iakimovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/5/member1", "ivan_iakimovich"),
       implied("r1:Авдалово/12-1-1386/1834/household/6", "head", "nikita_ivanovich"))

person("konstantin_iakimovich",
       mention("r1:Авдалово/627-255-24/1778/birth/m10/child", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/f1/father", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m4/father", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f2/father", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m13/godfather", "konstantin_iakimovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member4", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m9/godfather", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m15/father", "konstantin_iakimovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/2/member1", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/10/witness2", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m7/father", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f21/father", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f4/father", "konstantin_iakimovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m31/godfather", "konstantin_iakimovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/3/member1", "konstantin_iakimovich"))

person("mihail_semenovich_2",
       mention("r1:Журавкино/57-6-40а/1802/birth/m12/father", "mihail_semenovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m12/godfather", "mihail_semenovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m6/father", "mihail_semenovich"),
       mention("r1:Журавкино/57-6-68/1809/death/m5/deceased", "mihail_semenovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/1/member3", "mihail_semenovich"))

person("petr_antonovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m3/child", "petr_antonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member10", "petr_antonovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m1/deceased", "petr_antonovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/17/member5", "petr_antonovich"))

person("petr_antonovich_2",
       mention("r1:Журавкино/57-1-391/1810/birth/m13/child", "petr_antonovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member15", "petr_antonovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m7/deceased", "petr_antonovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member8", "petr_antonovich"))

person("tatjana_ermolaevna",
       mention("r1:Журавкино/57-6-96/1818/birth/f1/child", "tatjana_ermolaevna"),
       mention("r1:Журавкино/57-6-100/1820/death/f9/deceased", "tatjana_ermolaevna"))

person("vasilij_antonovich",
       mention("r1:Журавкино/57-6-134/1830/birth/m12/child", "vasilij_antonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member9", "vasilij_antonovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/17/member4", "vasilij_antonovich"),
       reject=[Reject(Birth(Date(1830, 3, 8)))])

person("anna_jakovlevna",
       mention("r1:Журавкино/57-6-63а/1807/birth/f3/child", "anna_jakovlevna"),
       mention("r1:Журавкино/57-6-65/1808/death/f4/deceased", "anna_jakovlevna"))

person("feofilakt_pavlovich",
       mention("r1:Журавкино/57-6-63а/1807/birth/m3/child", "feofilakt_pavlovich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member9", "feofilakt_pavlovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member7", "feofilakt_pavlovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member5", "feofilakt_pavlovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f19/father", "feofilakt_pavlovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m30/father", "feofilakt_pavlovich"))

person("grigorij_vasilevich_3",
       mention("r1:Авдалово/627-255-18/1774/birth/f4/father", "grigorij_vasilevich"),
       mention("r1:Авдалово/627-255-24/1778/birth/f1/father", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-6-65/1808/death/m1/deceased", "grigorij_vasilevich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member1", "grigorij_vasilevich"),
       implied("r1:Авдалово/12-1-687;part-1/1816/household/1", "head", "pavel_grigorevich"),
       implied("r1:Авдалово/12-1-1384;part-2/1834/household/2", "head", "vasilij_grigorevich"))

person("ignatij_uljanovich",
       mention("r1:Журавкино/57-6-68/1809/birth/m13/father", "ignatij_julianovich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/6/member5", "ignatij_julianovich"),
       mention("r1:Журавкино/57-6-79а/1812/death/m1/deceased", "ignatij_julianovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member7", "ignatij_julianovich"),
       name=Name(aliases=["Ульянович"]))

person("ivan_jakovlevich_2",
       mention("r1:Журавкино/57-1-389а/1804/birth/m18/child", "ivan_jakovlevich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member10", "ivan_jakovlevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member17", "ivan_jakovlevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/2/member3", "ivan_jakovlevich"))

person("jakov_grigorevich",
       mention("r1:Журавкино/57-6-36/1801/marriage/8/groom", "jakov_grigorevich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m18/father", "jakov_grigorevich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f3/father", "jakov_grigorevich"),
       mention("r1:Журавкино/57-6-65/1808/death/f4/relative1", "jakov_grigorevich"),
       mention("r1:Журавкино/57-6-68/1809/birth/f3/father", "jakov_grigorevich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member6", "jakov_grigorevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member15", "jakov_grigorevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/2/member5", "jakov_grigorevich"))

person("maksim_ignatievich",
       mention("r1:Журавкино/57-6-68/1809/birth/m13/child", "maksim_ignatievich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/6/member7", "maksim_ignatievich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member8", "maksim_ignatievich"))

# ai: Родился около 1748 года: в записи о смерти 1808 года ему 60 лет, дети рождались в 1766 и 1774
# ai: годах. «29» лет в ревизии 1811 года — описка.
person("maksim_vasilevich",
       mention("r1:Авдалово/627-255-6/1766/birth/m5/father", "maksim_vasilevich"),
       mention("r1:Авдалово/627-255-18/1774/birth/f3/father", "maksim_vasilevich"),
       mention("r1:Журавкино/57-6-65/1808/death/m14/deceased", "maksim_vasilevich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member2", "maksim_vasilevich"))

person("pavel_grigorevich_3",
       mention("r1:Авдалово/627-255-24/1778/marriage/1/groom", "pavel_grigorevich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member3", "pavel_grigorevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member1", "pavel_grigorevich"),
       mention("r1:Журавкино/57-1-397/1823/death/m7/deceased", "pavel_grigorevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member1", "pavel_grigorevich"))

person("pavel_pavlovich",
       mention("r1:Журавкино/57-6-63а/1807/birth/m3/father", "pavel_pavlovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m6/godfather", "pavel_pavlovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m16/godfather", "pavel_pavlovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f17/father", "pavel_pavlovich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member7", "pavel_pavlovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/f12/father", "pavel_pavlovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member3", "pavel_pavlovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m6/father", "pavel_pavlovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m1/father", "pavel_pavlovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m3/godfather", "pavel_pavlovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m9/father", "pavel_pavlovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member3", "pavel_pavlovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m38/godfather", "pavel_pavlovich"))

person("aleksej_ivanovich",
       mention("r1:Журавкино/57-6-63/1807/marriage/3/groom", "aleksej_ivanovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member8", "aleksej_ivanovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m8/father", "aleksej_ivanovich"))

person("andrej_aleksandrovich",
       mention("r1:Авдалово/627-255-2/1760/birth/m4/child", "andrej_aleksandrovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m9/father", "andrej_aleksandrovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m17/godfather", "andrej_aleksandrovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/2/member1", "andrej_aleksandrovich"),
       mention("r1:Журавкино/57-6-80/1813/death/m8/deceased", "andrej_aleksandrovich"),
       implied("r1:Авдалово/12-1-687;part-2/1816/household/3", "head", "ivan_andreevich"))

person("antip_ivanovich",
       mention("r1:Журавкино/57-6-65/1808/birth/m14~b/godfather", "antip_ivanovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member7", "antip_ivanovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m7/godfather", "antip_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/1/witness2", "antip_ivanovich"))

person("anton_alekseevich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member11", "anton_alekseevich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m8/child", "anton_alekseevich"))

person("arefij_aleksandrovich",
       mention("r1:Журавкино/57-1-391/1810/birth/f19/father", "arefij_aleksandrovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/2/member2", "arefij_aleksandrovich"),
       mention("r1:Журавкино/57-6-80/1813/death/m10/deceased", "arefij_aleksandrovich"))

person("artemij_davidovich",
       mention("r1:Журавкино/57-6-63/1806/birth/m12/child", "artemij_davidovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/4/member8", "artemij_davidovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/4/member7", "artemij_davidovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m5/godfather", "artemij_davidovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f13/godfather", "artemij_davidovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/4/member2", "artemij_davidovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f13/godfather", "artemij_davidovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f5/father", "artemij_davidovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m14/godfather", "artemij_davidovich"),
       mention("r1:Журавкино/57-6-181/1838/death/f5/relative1", "artemij_davidovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m26/godfather", "artemij_davidovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/f30/godfather", "artemij_davidovich"))

person("avdej_trofimovich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m19/godfather", "avdej_trofimovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/14/member2", "avdej_trofimovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/9/member1", "avdej_trofimovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m18/deceased", "avdej_trofimovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/8/member1", "avdej_trofimovich"))

person("boris_eremeevich",
       mention("r1:Авдалово/281-1-31/1793/birth/m7/child", "boris_eremeevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/7/member4", "boris_eremeevich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m8/godfather", "boris_eremeevich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/5/witness3", "boris_eremeevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/5/member3", "boris_eremeevich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/7/member2", "boris_eremeevich"))

person("david_ivanovich",
       mention("r1:Журавкино/57-6-45/1803/birth/m17/father", "david_ivanovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m12/father", "david_ivanovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m4~апр/father", "david_ivanovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/4/member3", "david_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/4/member8", "david_ivanovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/4/member6", "david_ivanovich"))

person("dementij_egorovich",
       mention("r1:Авдалово/3-1-14;part-1/1745/household/4/member3", "dementij_egorovich"),
       mention("r1:Авдалово/627-255-18/1774/birth/f2/father", "dementij_egorovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/f3/father", "dementij_egorovich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m16/father", "dementij_egorovich"),
       mention("r1:Журавкино/57-6-52/1805/death/m4/deceased", "dementij_egorovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/9/member1", "dementij_egorovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/7/member8", "dementij"),
       implied("r1:Авдалово/12-1-1384;part-1/1834/household/13", "head", "sisoj_dementievich"))

person("demid_egorovich",
       mention("r1:Журавкино/57-6-68/1809/birth/m4~апр/godfather", "demid_egorovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/16/member2", "demid_egorovich"),
       mention("r1:Журавкино/57-1-394/1815/marriage/4/witness1", "demid_egorovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/9/member4", "demid_egorovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m6/godfather", "demid_egorovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m26/father", "demid_egorovich"),
       mention("r1:Журавкино/57-6-102/1821/death/m9/relative1", "demid_egorovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/15/member2", "demid_egorovich"))

person("dmitrij_nikiforovich_2",
       mention("r1:Журавкино/57-6-65/1808/birth/m14~b/child", "dmitrij_nikiforovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/8/member11", "dmitrij_nikiforovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/8/member6", "dmitrij_nikiforovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/14/groom", "dmitrij_nikiforovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/2/member5", "dmitrij_nikiforovich"))

person("egor_jakovlevich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m20/godfather", "egor_jakovlevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/16/member1", "egor_jakovlevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/9/member1", "egor_jakovlevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m7/deceased", "egor_jakovlevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/15/member1", "egor_jakovlevich"))

person("eremej_mihajlovich",
       mention("r1:Авдалово/281-1-31/1793/birth/m7/father", "eremej_mihajlovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m3/father", "eremej_mihajlovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/7/member1", "eremej_mihajlovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m2/godfather", "eremej_mihajlovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/5/member1", "eremej_mihajlovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/9/witness1", "eremej_mihajlovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/7/member1", "eremej_mihajlovich"))

person("evlampij_karpovich",
       mention("r1:Журавкино/57-6-65/1808/marriage/7/groom", "evlampij_karpovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/12/member3", "evlampij_karpovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m2/father", "evlampij_karpovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m7/father", "evlampij_karpovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/7/member4", "evlampij_karpovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f13/father", "evlampij_karpovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f5/father", "evlampij_karpovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m2/deceased", "evlampij_karpovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/6/member2", "evlampij_karpovich"))

person("fedor_trofimovich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m20/father", "fedor_trofimovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member5", "fedor_trofimovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member13", "fedor_trofimovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m3/godfather", "fedor_trofimovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m15/father", "fedor_trofimovich"),
       mention("r1:Журавкино/57-6-96/1818/death/m8/relative1", "fedor_trofimovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m7/godfather", "fedor_trofimovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/4/member1", "fedor_trofimovich"))

person("filipp_davidovich",
       mention("r1:Журавкино/57-6-45/1803/birth/m17/child", "filipp_davidovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/4/member7", "filipp_davidovich"))

person("filipp_jakovlevich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/12/member8", "filipp_jakovlevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/7/member12", "filipp_jakovlevich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/13/groom", "filipp_jakovlevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f13/father", "filipp_jakovlevich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member9", "filipp_jakovlevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f13/father", "filipp_jakovlevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m14/father", "filipp_jakovlevich"))

person("grigorij_sergeevich",
       mention("r1:Авдалово/627-255-24/1778/birth/f12/father", "grigorij_sergeevich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m19/godfather", "grigorij_sergeevich"),
       mention("r1:Журавкино/57-6-65/1808/death/m2/deceased", "grigorij_sergeevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/6/member1", "grigorij_sergeevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/5/member11", "grigorij"),
       implied("r1:Авдалово/12-1-1384;part-1/1834/household/9", "head", "grigorij_grigorevich"))

person("grigorij_trofimovich",
       mention("r1:Журавкино/57-6-52/1805/birth/f16/father", "grigorij_trofimovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member6", "grigorij_trofimovich"),
       mention("r1:Журавкино/57-1-393/1814/death/m2/deceased", "grigorij_trofimovich"))

person("ignatij_trofimovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/11/member2", "ignatij_trofimovich"),
       mention("r1:Журавкино/57-6-76/1811/death/m2/deceased", "ignatij_trofimovich"))

person("iov_terentievich",
       mention("r1:Авдалово/627-255-24/1778/birth/m9/child", "iov_terentevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/5/member4", "julij_terentevich"),
       name=Name(given="Юлий"))

person("ivan_borisovich",
       mention("r1:Журавкино/1049-10-90/1800/death/m4/deceased", "ivan_borisovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/10/member1", "ivan_borisovich"))

person("jakov_feofilaktovich",
       mention("r1:Журавкино/57-6-45/1803/marriage/3/groom", "jakov_feofilaktovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/1/member3", "jakov_feofilaktovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m10/father", "jakov_feofilaktovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/3/member8", "jakov_feofilaktovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f23/father", "jakov_feofilaktovich"),
       mention("r1:Журавкино/57-6-100/1820/death/f8/relative1", "jakov_feofilaktovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m20/godfather", "jakov_feofilaktovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m5/father", "jakov_feofilaktovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/14/witness1", "jakov_feofilaktovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m2/godfather", "jakov_feofilaktovich"),
       mention("r1:Журавкино/57-6-131/1829/death/m3/relative1", "jakov_filippovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/6/member1", "jakov_feofilaktovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m6/godfather", "jakov_feofilaktovich"),
       name=Name(aliases=["Филиппович"]))

person("karp_aleksandrovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/12/member1", "karp_aleksandrovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/7/member1", "karp_aleksandrovich"),
       mention("r1:Журавкино/57-6-114/1824/death/m4/deceased", "karp_aleksandrovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/6/member1", "karp_aleksandrovich"))

person("kliment_petrovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/8/member8", "kliment_petrovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/8/member1", "kliment_petrovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/10/witness1", "kliment_petrovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/1/witness1", "kliment_petrovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/2/witness1", "kliment_petrovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/2/member1", "kliment_petrovich"),
       fixed=[Birth(Date(1759, circa=True))])

person("marija_demidovna",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/9/member7", "marija_demidovna"),
       mention("r1:Журавкино/57-6-124/1827/marriage/13/bride", "marija_demidovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f13/mother", "marija_demidovna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member10", "marija"),
       mention("r1:Журавкино/57-1-404/1835/birth/f13/mother", "marija_demidovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m14/mother", "marija_demidovna"))

person("mihail_eremeevich",
       mention("r1:Журавкино/57-6-36/1801/death/m3/deceased", "mihail_eremeevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/7/member3", "mihail_eremeevich"))

person("nikifor_klimentovich",
       mention("r1:Журавкино/57-6-65/1808/birth/m14~b/father", "nikifor_klimentovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/8/member9", "nikifor_klimentovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/8/member3", "nikifor_klimentovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m20/father", "nikifor_klimentovich"),
       mention("r1:Журавкино/57-6-118/1826/death/f15/relative1", "nikifor_klimentovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f30/father", "nikifor_klimentovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/2/member2", "nikifor_klimentovich"))

person("onufrij_ivanovich",
       mention("r1:Авдалово/627-255-6/1766/birth/m2/child", "onufrij_ivanovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m10/godfather", "onufrij_ivanovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/f7/father", "onufrij_ivanovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m11/father", "onufrij_ivanovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/4/member2", "onufrij_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/4/member1", "onufrij_ivanovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/4/member1", "onufrij_ivanovich"))

person("perfil_terentievich",
       mention("r1:Авдалово/627-298-17/1784/birth/m4/child", "parfenij_terentevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/5/member5", "perfil_terentevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m20/father", "perfil_terentevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member14", "perfil_terentevich"),
       implied("r1:Авдалово/12-1-1384;part-1/1834/household/11", "head", "savelij_perfilovich"),
       name=Name(given="Перфил"))

person("petr_zaharovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member16", "petr_zaharovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member11", "petr_zaharovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/2/groom", "petr_zaharovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m22/godfather", "petr_zaharovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/3/member8", "petr_zaharovich"))

person("prokopij_feofilaktovich",
       mention("r1:Журавкино/57-6-36/1801/birth/f7/father", "prokopij_feofilaktovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m8/godfather", "prokopij_feofilaktovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m3/godfather", "prokopij_filippovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m6/father", "prokopij_filippovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m15/godfather", "prokopij_feofilaktovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m17/father", "prokopij_feofilaktovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f3/father", "prokopij_feofilaktovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/1/member2", "prokopij_feofilaktovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m10/godfather", "prokopij_feofilaktovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/4/witness2", "prokopij_feofilaktovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/3/member1", "prokopij_feofilaktovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/9/witness2", "prokopij_feofilaktovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m3/deceased", "prokopij_feofilaktovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/5/member1", "prokopij_feofilaktovich"),
       name=Name(aliases=["Филиппович"]))

person("rodion_ivanovich",
       mention("r1:Журавкино/57-6-65/1808/death/m12/deceased", "rodion_ivanovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/10/member2", "rodion_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/6/member9", "rodion_ivanovich"))

person("stepan_demidovich",
       mention("r1:Журавкино/57-6-96/1818/birth/m26/child", "stepan_demidovich"),
       mention("r1:Журавкино/57-6-102/1821/death/m9/deceased", "stepan_demidovich"))

person("terentij_vasilevich",
       mention("r1:Авдалово/627-255-15/1773/birth/f14/father", "terentij_vasilevich"),
       mention("r1:Авдалово/627-255-24/1778/birth/m9/father", "terentij_vasilevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m4/father", "terentij_vasilevich"),
       mention("r1:Журавкино/627-298-30/1794/birth/f9/father", "terentij_vasilevich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m2/godfather", "terentij_vasilevich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m6/godfather", "terentij_vasilevich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m17/godfather", "terentij_vasilevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/5/member2", "terentij_vasilevich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/4/witness1", "terentij_vasilevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member1", "terentij_vasilevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/10/member1", "terentij_vasilevich"),
       fixed=[Birth(Date(1755, circa=True))])

# ai: Родился около 1742 года: в ревизии 1795 года ему 53. «80» лет в записи о смерти 1803 года
# ai: (мужская № 5) — преувеличение.
person("trofim_aleksandrovich",
       mention("r1:Журавкино/57-6-45/1803/death/m5/deceased", "trofim_aleksandrovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/14/member1", "trofim_aleksandrovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/10/member12", "trofim_aleksandrovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/9/member7", "trofim_aleksandrovich"))

person("trofim_andreevich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member1", "trofim_andreevich"),
       mention("r1:Журавкино/57-6-80/1813/death/m4/deceased", "trofim_andreevich"),
       implied("r1:Авдалово/12-1-687;part-3/1816/household/2", "head", "zahar_trofimovich"))

person("trofim_efimovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/10/member8", "trofim_efimovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m4/child", "trofim_efimovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/6/member2", "trofim_efimovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/3/groom", "trofim_efimovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/4/member4", "trofim_efimovich"))

person("vasilij_aleksandrovich",
       mention("r1:Авдалово/3-1-14;part-2/1745/household/4/member2", "vasilij_aleksandrovich"),
       mention("r1:Авдалово/627-255-2/1760/birth/m3/father", "vasilij_aleksandrovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m9/godfather", "vasilij_aleksandrovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/5/member1", "vasilij_aleksandrovich"),
       mention("r1:Журавкино/57-6-76/1811/death/m8/deceased", "vasilij_aleksandrovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member16", "vasilij"),
       fixed=[Birth(Date(1721, 12, circa=True))])

person("vasilij_nikitich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/13/member2", "vasilij_nikitich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/2/member1", "vasilij_nikitich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m14/godfather", "vasilij_nikitich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/6/witness2", "vasilij_nikitich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/2/member1", "vasilij_nikitich"))

person("vasilij_prokopievich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m6/child", "vasilij_prokopievich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/1/member5", "vasilij_prokopievich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/3/member5", "vasilij_prokopievich"),
       mention("r1:Журавкино/57-1-400/1828/death/m9/deceased", "vasilij_prokopievich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/5/member4", "vasilij_prokopievich"))

person("zahar_trofimovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member3", "zahar_trofimovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member1", "zahar_trofimovich"),
       mention("r1:Журавкино/57-1-397/1823/death/m8/deceased", "zahar_trofimovich"),
       implied("r1:Авдалово/12-1-1384;part-1/1834/household/3", "head", "fedor_zaharovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/2/member1", "zahar_trofimovich"))

person("zinovij_fedorovich",
       mention("r1:Журавкино/57-1-395/1817/birth/m15/child", "zinovij_fedorovich"),
       mention("r1:Журавкино/57-6-96/1818/death/m8/deceased", "zinovij_fedorovich"))

person("aleksandr_antonovich",
       mention("r1:Авдалово/3-1-14;part-2/1745/household/2/member2", "aleksandr_antonovich"),
       mention("r1:Авдалово/627-255-2/1760/birth/m4/father", "aleksandr_antonovich"),
       implied("r1:Авдалово/12-1-436;Авдалово/1811/household/2", "head", "andrej_aleksandrovich"))

person("ivan_antonovich_2",
       mention("r1:Авдалово/3-1-14;part-2/1745/household/2/member4", "ivan_antonovich"),
       mention("r1:Авдалово/627-255-6/1766/birth/m1/father", "ivan_antonovich"),
       mention("r1:Авдалово/627-255-15/1773/birth/m12/father", "ivan_antonovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/f2/father", "ivan_antonovich"),
       implied("r1:Авдалово/12-1-436;Авдалово/1811/household/3", "head", "efim_ivanovich"),
       implied("r1:Авдалово/12-1-687;part-3/1816/household/4", "head", "efim_ivanovich"))

person("ivan_vasilevich_3",
       mention("r1:Авдалово/3-1-14;part-2/1745/household/3/member2", "ivan_vasilevich"),
       mention("r1:Авдалово/627-255-6/1766/birth/m2/father", "ivan_vasilevich"),
       mention("r1:Авдалово/627-255-10/1769/birth/f1/father", "ivan_vasilevich"),
       implied("r1:Авдалово/12-1-436;Авдалово/1811/household/4", "head", "efim_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/4/member9", "ivan"),
       implied("r1:Авдалово/12-1-1378;Авдалово/1834/household/4", "head", "onufrij_ivanovich"))

person("nikifor_vasilevich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/13/member6", "nikifor_vasilevich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/2/witness1", "nikifor_vasilevich"))

person("savelij_perfilovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/5/member7", "savelij_perfilevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member5", "savelij_perfilovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f3/father", "savelij_perfilovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/11/member1", "savelij_perfilovich"),
       reject=[Reject(Name(patronymic="Перфильевич"))])

# ai: Священник, глава двора в ревизии 1815 года, 55 лет. «Бывший священник Александр Прохоров»
# ai: назван в 1842 году (женская № 20) в записи о смерти вдовы Ирины Александровны, 79 лет: она
# ai: записана в том же дворе.
person("aleksandr_prohorovich",
       mention("r1:Журавкино/57-6-36/1801/birth/m11/godfather", "aleksandr_prohorovich"),
       mention("r1:Журавкино/12-1-443/1811/household/2/member1", "aleksandr_prohorovich"),
       mention("r1:Журавкино/12-1-443/1811/household/5/member3", "aleksandr_prohorovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m16/godfather", "aleksandr_prohorovich"),
       mention("r1:Журавкино/12-1-511/1815/household/1/member1", "aleksandr_prohorovich"),
       mention("r1:Журавкино/57-1-409/1842/death/f20/relative1", "aleksandr_prohorovich"))

# ai: Умер младенцем в 1807 году между маем и декабрём: графа дат на этом листе заклеена при
# ai: реставрации.
person("aleksandr_prohorovich_2",
       mention("r1:Журавкино/57-6-63/1806/birth/m20/child", "aleksandr_prohorovich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m8/deceased", "aleksandr_prohorovich"),
       fixed=[Death(Date(1807, 5, 8, range='between', end_year=1807, end_month=12, end_day=3))])

person("dmitrij_semenovich",
       mention("r1:Журавкино/12-1-443/1811/household/3/member1", "dmitrij_semenovich"),
       mention("r1:Журавкино/12-1-511/1815/household/6/member1", "dmitrij_semenovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/11/witness1", "dmitrij_semenovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f11/relative1", "dmitrij_semenovich"))

person("ivan_alekseevich_2",
       mention("r1:Авдалово/627-298-12/1782/birth/m9/godfather", "ivan_alekseevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/f17/relative1", "ivan_alekseevich"),
       mention("r1:Журавкино/12-1-443/1811/household/8/member1", "ivan_alekseevich"))

person("prohor_nikolaevich",
       mention("r1:Журавкино/57-6-52/1805/birth/m5/father", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m20/father", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m8/relative1", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m8/father", "prohor_nikolaevich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/9/member5", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m9/father", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-1-393/1814/death/f6/relative1", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-1-393/1814/death/m9/relative1", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-1-394/1815/death/m2/relative1", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f14/father", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m11/godfather", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-6-100/1820/death/f16/relative1", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m5/father", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/2/witness2", "prohor_nikolaevich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f20/father", "prohor_nikolaevich"))

person("aleksej_aleksandrovich",
       mention("r1:Журавкино/12-1-443/1811/household/2/member3", "aleksej_aleksandrovich"),
       mention("r1:Журавкино/12-1-511/1815/household/1/member2", "aleksej_aleksandrovich"))

person("anastasija_prohorovna",
       mention("r1:Журавкино/57-6-68/1809/birth/f8/godmother", "anastasija_prohorovna"),
       mention("r1:Журавкино/12-1-511/1815/household/5/member2", "anastasija_prohorovna"),
       mention("r1:Журавкино/57-6-100/1820/death/f3/deceased", "anastasija_prohorovna"))

person("anisja_efimovna",
       mention("r1:Журавкино/12-1-511/1815/household/4/member6", "anisja_efimovna"),
       mention("r1:Журавкино/57-6-90/1816/death/f7/deceased", "anisja_efimovna"))

person("elena_ivanovna_2",
       mention("r1:Журавкино/12-1-511/1815/household/4/member2", "elena_ivanovna"),
       mention("r1:Журавкино/57-6-124/1827/death/f14/deceased", "elena_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m14/godmother", "elena_ivanovna"))

person("ilja_minich",
       mention("r1:Журавкино/12-1-443/1811/household/4/member1", "ilja_minaevich"),
       mention("r1:Журавкино/12-1-511/1815/household/2/member1", "ilja_minaevich"))

person("ivan_efimovich_5",
       mention("r1:Журавкино/12-1-511/1815/household/4/member4", "ivan_efimovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m5/child", "ivan_efimovich"))

person("ivan_savvatievich",
       mention("r1:Журавкино/12-1-443/1811/household/6/member2", "ivan_savvatievich"),
       mention("r1:Журавкино/12-1-511/1815/household/5/member3", "ivan_savvatievich"))

person("mihail_savvatievich",
       mention("r1:Журавкино/12-1-443/1811/household/6/member4", "mihail_savvatievich"),
       mention("r1:Журавкино/12-1-511/1815/household/5/member5", "mihail_savvatievich"))

# ai: Пономарь, глава двора в ревизиях 1811 и 1815 годов, жена Анастасия Прохорова. В рождении 1816
# ai: года (женская № 1) восприемница — его дочь Прасковья, «дочь пономаря».
person("savvatij_ivanovich",
       mention("r1:Журавкино/12-1-443/1811/household/6/member1", "savvatij_ivanovich"),
       mention("r1:Журавкино/12-1-511/1815/household/5/member1", "savvatij_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f1/relative1", "savvatij_ivanovich"))

person("praskovja_savvatievna",
       mention("r1:Журавкино/12-1-511/1815/household/5/member6", "praskovja_savvatievna"),
       mention("r1:Журавкино/57-6-90/1816/birth/f1/godmother", "praskovja_savvatievna"))

person("fedor_titovich",
       mention("r1:Журавкино/57-6-63/1806/birth/f11/father", "fedor_titovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m3/father", "fedor_titovich"),
       mention("r1:Журавкино/57-1-391/1810/death/m2/deceased", "fedor_titovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/14/member3", "fedor_kitaevich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/2/member3", "fedor_kitaevich"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member11", "fedor_kitaevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member13", "fedor_kitaevich"),
       name=Name(aliases=["Китаев", "Китаевич"]))

person("ekaterina_kallinikovna",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/13/member3", "kallinikovna"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/1/member5", "kallinikovna"),
       mention("r1:Журавкино/12-1-688/1816/household/5/member5", "ekaterina_kallinikovna"))

person("agap_ivanovich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/4/member2", "agapit_ivanovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1/member2", "agapit_ivanovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m4/father", "agapit_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m52/father", "agapit_ivanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1и/member1", "agapit_ivanovich"))

person("aleksej_feofilaktovich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/2/member1", "aleksej_feofilaktovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1б/member1", "aleksej_feofilaktovich"))

person("aleksej_gavriilovich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/3/member2", "aleksej_gavriilovich"),
       mention("r1:Журавкино/12-1-688/1816/household/4/member1", "aleksej_gavriilovich"))

person("anton_vasilevich",
       mention("r1:Журавкино/57-6-148/1832/birth/m21/child", "anton_vasilevich"),
       mention("r1:Журавкино/57-6-148/1832/death/m6/deceased", "anton_vasilevich"))

person("dmitrij_grigorevich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/1/member1", "dmitrij_grigorevich"),
       mention("r1:Журавкино/12-1-434;part-1/1811/household/2/member2", "dmitrij_grigorevich"),
       mention("r1:Журавкино/12-1-688/1816/household/2/member1", "dmitrij_grigorevich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/4/witness2", "dmitrij_grigorevich"),
       mention("r1:Журавкино/57-6-102/1821/marriage/1/witness2", "dmitrij_grigorevich"),
       mention("r1:Журавкино/57-6-102/1821/marriage/6/witness2", "dmitrij_grigorevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1д/member1", "dmitrij_grigorevich"))

# ai: Родилась около 1763 года: в записи о смерти 1823 года ей 60 лет. «70» лет в ревизии 1816 года
# ai: — ошибка: тогда сына Ивана она родила бы в пятьдесят пять лет.
person("efimija_savelievna",
       mention("r1:Журавкино/12-1-688/1816/household/8/member4", "efimija_savelevna"),
       mention("r1:Журавкино/57-1-397/1823/death/f5/deceased", "efimija_savelevna"))

person("evgraf_ivanovich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/4/member3", "evgraf_ivanovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1/member5", "evgraf_ivanovich"))

person("fedor_borisovich",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member2", "fedor_borisovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m11/father", "fedor_borisovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m13/relative1", "fedor_borisovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m5/deceased", "fedor_borisovich"))

person("gavriil_mihajlovich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/3/member1", "gavriil_mihajlovich"),
       implied("r1:Журавкино/12-1-688/1816/household/4", "head", "aleksej_gavriilovich"))

person("ivan_dmitrievich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/1/member2", "ivan_dmitrievich"),
       mention("r1:Журавкино/12-1-688/1816/household/2/member2", "ivan_dmitrievich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m12/godfather", "ivan_dmitrievich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/1/groom", "ivan_dmitrievich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m21/father", "ivan_dmitrievich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1д/member2", "ivan_dmitrievich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4б/member1", "ivan_dmitrievich"))

person("ivan_fedorovich_2",
       mention("r1:Журавкино/57-6-90/1816/birth/m11/child", "ivan_fedorovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m13/deceased", "ivan_fedorovich"))

person("ivan_kitaevich",
       mention("r1:Журавкино/12-1-435;part-2/1811/household/2/member4", "ivan_kitaevich"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member6", "ivan_kitaevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member8", "ivan_kitaevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4в/member2", "ivan_kitaevich"))

# ai: Сын Китая Фёдорова, крестьянин Г. М. Слепцова, затем Г. Г. Слепцова: 9 лет в ревизии 1811 года
# ai: (двор 3), 32 года в ревизии 1834-го. У Ивана, сына Китая Константинова, другой помещик и
# ai: другой возраст.
person("ivan_kitaevich_2",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/3/member3", "ivan_kitaevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/5а/member1", "ivan_kitaevich"))

person("ivan_petrovich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/4/member1", "ivan_petrovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1/member1", "ivan_petrovich"))

person("kallinik_jakovlevich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/13/member1", "kallinik_jakovlevich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/1/member1", "kallinik_jakovlevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m16/father", "kallinik_jakovlevich"),
       mention("r1:Журавкино/57-1-393/1814/death/m1/deceased", "kallinik_jakovlevich"),
       mention("r1:Журавкино/12-1-688/1816/household/5/member1", "kallinik_jakovlevich"))

person("kitaj_konstantinovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/14/member1", "kitaj_konstantinovich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/2/member1", "kitaj_konstantinovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member1", "kitaj_konstantinovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member1", "kitaj_konstantinovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4в/member1", "kitaj_konstantinovich"))

person("marka_afanasievich",
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member9", "mark_afanasievich"),
       mention("r1:Журавкино/12-1-688/1816/household/3а/member2", "mark_afanasievich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3/member2", "markej_afanasievich"),
       name=Name(given="Марка"))

person("nikifor_minaevich",
       mention("r1:Журавкино/12-1-688/1816/household/8/member1", "nikifor_minaevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m41/godfather", "nikifor_minaevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1л/member1", "nikifor_minaevich"))

person("nikita_agapitovich",
       mention("r1:Журавкино/12-1-688/1816/household/1/member4", "nikita_agapitovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m6/godfather", "nikita_agapitovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1и/member2", "nikita_agapitovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m13/godfather", "nikita_agapitovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m1/godfather", "nikita_agapitovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m3/godfather", "nikita_agapitovich"))

person("nikita_iosifovich",
       mention("r1:Журавкино/57-1-394/1815/birth/m14/child", "nikita_iosifovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member5", "nikita_iosifovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member6", "nikita_iosifovich"))

person("nikolaj_gavriilovich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/3/member3", "nikolaj_gavriilovich"),
       mention("r1:Журавкино/12-1-688/1816/household/4/member2", "nikolaj_gavriilovich"))

person("petr_adrianovich",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/15/member5", "petr_adrianovich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member5", "petr_adrianovich"),
       mention("r1:Журавкино/12-1-688/1816/household/2а/member3", "petr_adrianovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2/member1", "petr_adrianovich"))

person("petr_adrianovich_2",
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member8", "petr_adrianovich"),
       mention("r1:Журавкино/12-1-688/1816/household/2а/member6", "petr_adrianovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/5в/member1", "petr_adrianovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2/member5", "petr_adrianovich"))

person("petr_agapovich",
       mention("r1:Журавкино/12-1-435;part-1/1811/household/4/member4", "petr_agapitovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1/member3", "petr_agapitovich"))

person("prohor_afanasievich",
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member10", "prohor_afanasievich"),
       mention("r1:Журавкино/12-1-688/1816/household/3а/member3", "prohor_afanasievich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3/member3", "prohor_afanasievich"))

person("sidor_daniilovich",
       mention("r1:Журавкино/57-6-45/1803/birth/m3/godfather", "isidor_daniilovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f17/father", "isidor_daniilovich"),
       mention("r1:Журавкино/12-1-434;part-1/1811/household/1/member2", "isidor_daniilovich"),
       mention("r1:Журавкино/12-1-688/1816/household/3/member1", "isidor_daniilovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m24/godfather", "isidor_daniilovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m11/father", "isidor_daniilovich"))

person("ustin_adrianovich",
       mention("r1:Журавкино/12-1-435;part-2/1811/household/3/member6", "justin_adrianovich"),
       mention("r1:Журавкино/12-1-688/1816/household/2а/member4", "justin_adrianovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m16/relative1", "justin_adrianovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f18/father", "justin_adrianovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f18/father", "justin_adrianovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2/member2", "justin_adrianovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1б/member1", "justin_adrianovich"),
       name=Name(aliases=["Устин"]))

person("vlas_isaievich",
       mention("r1:Журавкино/12-1-688/1816/household/6/member2", "vlas_isaievich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m41/father", "vlas_isaievich"),
       mention("r1:Журавкино/12-1-1378/1834/household/5/member2", "vlas_isaievich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m12/godfather", "vlas_isaievich"))

person("boris_petrovich",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member1", "boris_petrovich"),
       mention("r1:Журавкино/57-6-134/1830/death/m16/deceased", "boris_petrovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/14/member4", "boris"))

person("denis_feoktistovich",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member5", "denis_feoktistovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m3/father", "denis_feoktistovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m52/godfather", "denis_feoktistovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/15/member1", "denis_feoktistovich"))

person("dmitrij_pavlovich_2",
       mention("r1:Журавкино/12-1-435;part-2/1811/household/4/member2", "dmitrij_pavlovich"),
       mention("r1:Журавкино/12-1-688/1816/household/4а/member2", "dmitrij_pavlovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2д/member2", "dmitrij_pavlovich"))

person("efim_mihajlovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/16/member5", "efim_mihajlovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m7/godfather", "efim_mihajlovich"))

person("egor_grigorevich",
       mention("r1:Журавкино/57-6-45/1803/birth/m18/father", "egor_grigorevich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m4/godfather", "egor_grigorevich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m11/father", "egor_grigorevich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/4/member1", "egor_grigorevich"))

person("egor_grigorevich_2",
       mention("r1:Журавкино/57-6-118/1826/marriage/8/groom", "egor_grigorevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f26/father", "egor_grigorevich"),
       mention("r1:Журавкино/57-6-153/1833/death/m8/deceased", "egor_grigorevich"))

person("evdokija_denisovna",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member12", "evdokija_denisovna"),
       mention("r1:Журавкино/57-1-395/1817/marriage/6/bride", "evdokija_denisovna"))

person("filipp_isaievich",
       mention("r1:Журавкино/12-1-688/1816/household/6/member1", "filipp_isaievich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/6/witness2", "filipp_isaievich"),
       mention("r1:Журавкино/12-1-1378/1834/household/5/member1", "filipp_isaievich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m18/godfather", "filipp_isaievich"))

person("irina_ivanovna_5",
       mention("r1:Журавкино/12-1-511/1815/household/6/member2", "irina_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/death/f11/deceased", "irina_ivanovna"))

person("petr_fedorovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m32/child", "petr_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/33/member4", "petr_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/36/member1", "petr_fedorovich"))

person("vladimir_egorovich",
       mention("r1:Журавкино/57-6-65/1808/death/m13/deceased", "vladimir_egorovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/16/member4", "vladimir_egorovich"))

person("ivan_vasilevich_4",
       mention("r1:Журавкино/57-6-36/1801/birth/m3/godfather", "ivan_vasilevich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m5/father", "ivan_vasilevich"))

person("akilina_onufrievna",
       mention("r1:Журавкино/57-6-63/1806/birth/f7/child", "akilina_onufrievna"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/4/member6", "akilina_onufrievna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/4/member4", "akilina_onufrievna"))

person("antip_fedorovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m10/child", "antip_fedorovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/5/member3", "antip_fedorovich"))

person("efrosinija_ivanovna",
       mention("r1:Журавкино/57-1-395/1817/birth/f11/child", "efrosinija_ivanovna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/3/member6", "efrosinija_ivanovna"))

person("evdokija_ilinichna",
       mention("r1:Журавкино/57-6-118/1826/birth/f28/child", "evdokija_ilinichna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member9", "evdokija_ilinichna"))

person("grigorij_timofeevich_2",
       mention("r1:Журавкино/57-6-131/1829/birth/m46/child", "grigorij_timofeevich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/6/member4", "grigorij_timofeevich"))

person("ignatij_nikitich",
       mention("r1:Журавкино/57-1-400/1828/birth/m11/child", "ignatij_nikitich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/8/member5", "ignatij_nikitich"))

person("ksenija_fedorovna",
       mention("r1:Журавкино/57-1-396/1819/birth/f3/child", "ksenija_fedorovna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/5/member4", "ksenija_fedorovna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/9/bride", "ksenija_fedorovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m41/mother", "ksenija_fedorovna"))

person("lev_ivanovich",
       mention("r1:Журавкино/57-1-394/1815/birth/m11/child", "lev_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/3/member5", "lev_ivanovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/3/member2", "lev_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m17/godfather", "lev_ivanovich"))

person("marfa_ivanovna_2",
       mention("r1:Журавкино/57-1-400/1828/marriage/2/bride", "marfa_ivanovna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/6/member9", "marfa"))

person("matrona_evlampievna",
       mention("r1:Журавкино/57-1-395/1817/birth/f13/child", "matrona_evlampievna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/6/member8", "matrona_evlampievna"))

person("mihail_ilich",
       mention("r1:Журавкино/57-6-131/1829/birth/m22/child", "mihail_ilich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member3", "mihail_ilich"))

person("praskovja_efimovna",
       mention("r1:Журавкино/57-6-65/1808/marriage/7/bride", "praskovja_efimovna"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/7/member5", "praskovja"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/6/member7", "praskovja"))

person("prokopij_fedorovich",
       mention("r1:Журавкино/57-6-80/1813/birth/m7/child", "prokopij_fedorovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/6/member6", "prokopij_fedorovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/5/member2", "prokopij_fedorovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m12/godfather", "prokopij_fedorovich"))

person("anisija_ivanovna",
       mention("r1:Журавкино/12-1-1378/1834/household/6/member3", "anisja_ivanovna"),
       name=Name(given="Анисия", aliases=["Анисья"]))

person("evdokija_efimovna_2",
       mention("r1:Журавкино/12-1-1378/1834/household/6/member4", "evdokija_efimovna"))

person("marfa_grigorevna",
       mention("r1:Журавкино/12-1-1378/1834/household/6в/member5", "marfa_grigorevna"))

person("evdokija_ivanovna_4",
       mention("r1:Журавкино/57-6-63/1807/marriage/2/bride", "ivanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/7а/member4", "evdokija"))

person("afanasija_mihajlovna",
       mention("r1:Журавкино/57-1-400/1828/marriage/7/bride", "afanasija_mihajlovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/2в/member3", "afanasija_mihajlovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f26/mother", "afanasija_mihajlovna"))

person("agafja_",
       mention("r1:Журавкино/12-1-688/1816/household/1/member6", "agafja"),
       mention("r1:Журавкино/12-1-1378/1834/household/1и/member6", "agafja"))

person("aleksej_alekseevich",
       mention("r1:Журавкино/57-6-148/1832/birth/m6/child", "aleksej_alekseevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/7а/member3", "aleksej_alekseevich"))

person("anastasija_ermolaevna",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member7", "anastasija"),
       mention("r1:Журавкино/12-1-1378/1834/household/14/member2", "anastasija_ermolaevna"))

person("anastasija__2",
       mention("r1:Журавкино/12-1-688/1816/household/6/member5", "anastasija"),
       mention("r1:Журавкино/12-1-1378/1834/household/5/member6", "anastasija"))

person("andrej_emeljanovich",
       mention("r1:Журавкино/57-6-80/1813/birth/f1/father", "andrej_emeljanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/4/member10", "andrej_emeljanovich"))

person("avraam_dmitrievich",
       mention("r1:Журавкино/57-6-148/1832/birth/m23/child", "avraam_dmitrievich"),
       mention("r1:Журавкино/12-1-1378/1834/household/6в/member2", "avraam_dmitrievich"))

person("dmitrij_ivanovich",
       mention("r1:Журавкино/57-1-395/1817/birth/m9/child", "dmitrij_ivanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3а/member2", "dmitrij_ivanovich"))

person("domna_ivanovna",
       mention("r1:Журавкино/57-6-105/1822/birth/f5/godmother", "domna_ivanovna"),
       mention("r1:Журавкино/57-1-397/1823/marriage/1/bride", "domna_sergeevna"),
       mention("r1:Журавкино/57-1-402/1831/marriage/2/witness4", "domna_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m3/godmother", "domna_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m21/mother", "domna_ivanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/4б/member4", "domna_ivanovna"),
       name=Name(aliases=["Сергеевна"]),
       fixed=[Residence("Авдалово")])

# ai: Жена Устина; в ревизии 1816 года ей 20 лет. «32» года в ревизии 1834-го — описка писаря.
person("ekaterina_fedotovna",
       mention("r1:Журавкино/12-1-688/1816/household/2а/member8", "ekaterina"),
       mention("r1:Журавкино/12-1-1378/1834/household/1б/member3", "ekaterina_fedotovna"))

person("evdokija_avraamovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f14/child", "evdokija_avraamovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1е/member3", "evdokija_avraamovna"),
       mention("r1:Журавкино/57-6-168/1836/death/f17/deceased", "evdokija_avraamovna"))

person("evdokija_ivanovna_3",
       mention("r1:Журавкино/57-6-102/1821/birth/f17/child", "evdokija_ivanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/3а/member6", "evdokija_ivanovna"))

person("evdokija_savelievna_2",
       mention("r1:Журавкино/57-6-134/1830/birth/f21/child", "evdokija_savelevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/7б/member6", "evdokija_savelevna"))

person("feodosija_sergeevna_3",
       mention("r1:Журавкино/57-6-114/1824/marriage/2/bride", "feodosija_sergeevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/8а/member5", "feodosija"))

person("feofan_iosifovich",
       mention("r1:Журавкино/57-6-114/1824/birth/m12/child", "feofan_iosifovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member7", "feofan_iosifovich"))

person("filipp_antonovich",
       mention("r1:Журавкино/57-6-134/1830/birth/m4/child", "filipp_antonovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2а/member2", "filipp_antonovich"))

person("gerasim_agapitovich",
       mention("r1:Журавкино/57-1-397/1823/birth/m4/child", "gerasim_agapitovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1и/member4", "gerasim_agapitovich"))

person("grigorij_andreevich",
       mention("r1:Журавкино/57-6-105/1822/birth/m25/child", "grigorij_andreevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1к/member2", "grigorij_andreevich"))

person("grigorij_ivanovich_9",
       mention("r1:Журавкино/57-6-131/1829/birth/m47/child", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m22/deceased", "grigorij_ivanovich"))

person("head_of_family_10_rs",
       mention("r1:Журавкино/12-1-688/1816/household/6/member7", "isaija"),
       implied("r1:Журавкино/12-1-1378/1834/household/5", "head", "filipp_isaievich"))

person("ivan_agapitovich",
       mention("r1:Журавкино/350-2-1074/1762/household/36/member7", "ivan_agapitovich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m11/father", "ivan_agapitovich"),
       mention("r1:Журавкино/12-1-229/1795/household/38/member2", "ivan_agapitovich"))

person("ivan_iakimovich",
       mention("r1:Журавкино/350-2-1074/1762/household/13/member6", "ivan_iakimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/11/member3", "ivan_iakimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/9/member1", "ivan_iakimovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/9", "head", "foka_ivanovich"))

person("ivan_matveevich_4",
       mention("r1:Журавкино/57-1-402/1831/birth/m21/child", "ivan_matveevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4/member3", "ivan_matveevich"))

person("ivan_mitrofanovich_2",
       mention("r1:Журавкино/57-6-148/1832/birth/m14/child", "ivan_mitrofanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1г/member2", "ivan_mitrofanovich"))

person("ivan_nikitich",
       mention("r1:Журавкино/57-6-153/1833/birth/m25/child", "ivan_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member13", "ivan_nikitich"),
       mention("r1:Журавкино/12-1-1767/1850/household/62/member5", "ivan_nikitich"))

person("ksenija_ionichna",
       mention("r1:Журавкино/57-6-105/1822/birth/f2/child", "ksenija_ionovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/2д/member6", "ksenija_ionovna"))

person("kuzma_andreevich",
       mention("r1:Журавкино/57-6-118/1826/birth/m34/child", "kuzma_andreevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1к/member3", "kuzma_andreevich"))

person("ljubov_moiseevna",
       mention("r1:Журавкино/57-6-68/1809/birth/f8/child", "ljubov_moiseevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f32/mother", "ljubov_moiseevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/2г/member3", "ljubov"),
       mention("r1:Журавкино/57-1-404/1835/birth/f2/mother", "ljubov_moiseevna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f9/mother", "ljubov_moiseevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f40/mother", "ljubov_moiseevna"))

person("glikerija_stepanovna",
       mention("r1:Журавкино/57-1-397/1823/birth/f19~дек/child", "glikerija_stepanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1ж/member3", "glikerija_stepanovna"))

person("luka_vlasovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m41/child", "luka_vlasovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/5/member3", "lukjan_vlasovich"),
       name=Name(given="Лукьян"))

person("lukjan_markovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m42/child", "lukjan_markovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/7/member2", "lukjan_markovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m20/deceased", "lukjan_markovich"))

person("marfa_markovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f35/child", "marfa_markovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/7/member4", "marfa_markovna"))

person("marija__2",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member11", "marija"),
       mention("r1:Журавкино/12-1-1378/1834/household/15/member3", "marija"))

person("marina_",
       mention("r1:Журавкино/12-1-688/1816/household/6/member6", "marina"),
       mention("r1:Журавкино/12-1-1378/1834/household/5/member7", "marina"))

person("matrona_ionichna",
       mention("r1:Журавкино/12-1-688/1816/household/4а/member3", "matrona_ionichna"),
       mention("r1:Журавкино/12-1-1378/1834/household/2д/member5", "matrona"))

person("matrona_kuzminichna",
       mention("r1:Журавкино/57-1-402/1831/birth/f8/child", "matrona_kuzminichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/68/member7", "matrona_kuzminichna"),
       mention("r1:Журавкино/12-1-1767/1850/household/78/member8", "matrona_kuzminichna"))

person("matrona_naumovna",
       mention("r1:Журавкино/57-6-45/1803/marriage/1/bride", "matrona_naumovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/9/member8", "matrona_naumovna"))

person("mihail_agapitovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m52/child", "mihail_agapitovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1и/member5", "mihail_agapitovich"))

person("mihail_potapovich",
       mention("r1:Журавкино/12-1-434;part-1/1811/household/8/member1", "mihail_potapovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1в/member1", "mihail_potapovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m16/deceased", "mihail_potapovich"))

person("miron_ionich",
       mention("r1:Журавкино/57-6-148/1832/birth/m22/child", "miron_ionovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2/member4", "miron_ionovich"))

person("moisej_antonovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m37/child", "moisej_antonovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/5/member5", "moisej_antonovich"))

person("moisej_filippovich",
       mention("r1:Журавкино/57-6-148/1832/birth/m24/child", "moisej_filippovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3в/member7", "moisej_filippovich"))

person("natalja_andreevna",
       mention("r1:Журавкино/57-6-148/1832/birth/f18/child", "natalja_andreevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1к/member9", "natalja_andreevna"))

person("naum_matveevich",
       mention("r1:Журавкино/57-6-153/1833/birth/m31/child", "naum_matveevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4/member4", "naum_matveevich"))

person("nikita_arhippovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m28/child", "nikita_arhippovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/4а/member2", "nikita_arhippovich"))

person("nikolaj_petrovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m51/child", "nikolaj_petrovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member4", "nikolaj_petrovich"))

person("olga_savelievna",
       mention("r1:Журавкино/57-6-96/1818/birth/f9/child", "olga_savelevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/7б/member3", "olga_savelevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m25/godmother", "olga_savelevna"),
       mention("r1:Журавкино/57-6-168/1836/marriage/6/bride", "olga_savelevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f46/mother", "olga_savelevna"))

person("onisim_ivanovich_2",
       mention("r1:Журавкино/57-6-153/1833/birth/m5/child", "onisim_ivanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3в/member5", "onisim_ivanovich"))

person("petr_ivanovich",
       mention("r1:Журавкино/57-6-100/1820/birth/m18/child", "petr_ivanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3в/member2", "petr_ivanovich"))

person("petr_romanovich_2",
       mention("r1:Журавкино/12-1-229/1795/household/15/member5", "petr_romanovich"),
       mention("r1:Журавкино/57-6-63/1806/marriage/7/groom", "petr_romanovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f11/father", "petr_romanovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m12/godfather", "petr_romanovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m14/godfather", "petr_romanovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/f9/father", "petr_romanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member12", "petr_romanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member18", "petr_romanovich"))

person("petr_spiridonovich",
       mention("r1:Журавкино/57-6-114/1824/marriage/2/groom", "petr_spiridonovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/8а/member1", "petr_spiridonovich"))

person("polikarp_ivanovich",
       mention("r1:Журавкино/57-6-148/1832/birth/m3/child", "polikarp_ivanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/3а/member4", "polikarp_ivanovich"))

person("praskovja_ivanovna_5",
       mention("r1:Журавкино/57-6-105/1822/birth/f16/child", "praskovja_ivanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/3в/member9", "praskovja_ivanovna"))

person("praskovja_kireevna",
       mention("r1:Журавкино/57-1-400/1828/marriage/8/bride", "praskovja_kirillovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/2а/member4", "praskovja_kirillovna"))

person("savva_savelievich_2",
       mention("r1:Журавкино/57-6-153/1833/birth/m2/child", "savva_savelevich"),
       mention("r1:Журавкино/12-1-1378/1834/household/7б/member2", "savelij_savelevich"),
       name=Name(given="Савелий", aliases=["Савва"]))

person("stepanida_justinovna",
       mention("r1:Журавкино/57-1-397/1823/birth/f18/child", "stepanida_justinovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1б/member4", "stepanida_justinovna"),
       name=Name(aliases=["Стефанида"]))

person("stepan_ivanovich",
       mention("r1:Авдалово/627-298-12/1782/birth/m11/child", "stepan_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/38/member5", "stepan_ivanovich"))

person("stepan_ivanovich_2",
       mention("r1:Журавкино/57-6-45/1803/birth/m5/father", "stepan_vasilevich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m1/father", "stepan_vasilevich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/10/member1", "stepan_ivanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/8/member1", "stepan_ivanovich"),
       name=Name(patronymic="Иванович", aliases=["Васильевич"]))

person("stepanida_romanovna",
       mention("r1:Журавкино/57-6-96/1818/birth/f9/godmother", "stepanida_romanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m3/mother", "stepanida_romanovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/3а/member5", "stepanida"),
       mention("r1:Журавкино/57-6-168/1836/birth/m6/mother", "stepanida_romanovna"),
       name=Name(aliases=["Стефанида"]))

person("tatjana_andreevna",
       mention("r1:Журавкино/57-6-80/1813/birth/f1/child", "tatjana_andreevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/4/member9", "tatjana_andreevna"))

person("vasilij_pavlovich_2",
       mention("r1:Журавкино/57-6-134/1830/birth/m1/child", "vasilij_pavlovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/11/member3", "vasilij_pavlovich"))

person("vassa_semenovna",
       mention("r1:Журавкино/57-1-402/1831/birth/f32/child", "vassa_semenovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/2г/member4", "vasilisa_semenovna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("vassa_vasilevna_2",
       mention("r1:Журавкино/57-6-153/1833/birth/f13/child", "vassa_vasilevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/3б/member4", "vasilisa_vasilevna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("ivan_matveevich_5",
       mention("r1:Журавкино/57-6-131/1829/birth/m47/father", "ivan_matveevich"),
       mention("r1:Журавкино/57-1-402/1831/death/m22/relative1", "ivan_matveevich"))

person("agafja_mihajlovna",
       mention("r1:Журавкино/57-1-391/1810/birth/m3/mother", "agafja_mihajlovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f54/mother", "agafja_mihajlovna"),
       mention("r1:Журавкино/57-6-131/1829/death/f2/relative1", "agafja_mihajlovna"))

person("andrej_maksimovich",
       mention("r1:Журавкино/627-298-30/1794/birth/m4~апр/father", "andrej_maksimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/45/member14", "andrej_maksimovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f5/father", "andrej_maksimovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m5/father", "andrej_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/20/member1", "andrej_maksimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/21/member1", "andrej_maksimovich"))

person("anna",
       mention("r1:Журавкино/57-1-400/1828/birth/f54/child", "anna"),
       mention("r1:Журавкино/57-6-131/1829/death/f2/deceased", "anna"))

person("anna_pavlovna",
       mention("r1:Журавкино/12-1-229/1795/household/24/member7", "anna_pavlovna"),
       mention("r1:Журавкино/627-298-32/1796/birth/m4/godmother", "anna_pavlovna"),
       mention("r1:Журавкино/57-6-134/1830/death/f8/deceased", "anna_pavlovna"),
       fixed=[Residence("Журавкино")])

person("egor_mihajlovich",
       mention("r1:Журавкино/57-1-391/1810/birth/m10/father", "egor_mihajlovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/7/member2", "egor_mihajlovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/5/member5", "egor_mihajlovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/7/member3", "egor_mihajlovich"))

person("evdokija_fedorovna_3",
       mention("r1:Журавкино/57-6-63/1806/birth/f11/child", "evdokija_fedorovna"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member10", "evdokija"))

person("fekla_savelievna",
       mention("r1:Журавкино/57-1-391/1810/marriage/7/bride", "fekla_savelevna"),
       mention("r1:Журавкино/57-6-90/1816/birth/f4/godmother", "fekla_savelevna"),
       mention("r1:Журавкино/57-6-105/1822/birth/f15/godmother", "fekla_savelevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member3", "fekla"),
       mention("r1:Журавкино/12-1-1767/1850/household/24/member15", "fekla_savelevna"))

person("feodosija_efimovna",
       mention("r1:Журавкино/57-6-114/1824/birth/f18/child", "feodosija_efimovna"),
       mention("r1:Журавкино/57-6-118/1826/death/f13/deceased", "feodosija_efimovna"))

person("feodosija_ivanovna",
       mention("r1:Журавкино/627-298-30/1794/birth/f6/child", "feodosija_ivanovna"),
       mention("r1:Журавкино/12-1-229/1795/household/17/member16", "feodosija_ivanovna"))

person("feofilakt_vasilevich",
       mention("r1:Журавкино/12-1-229/1795/household/48/member39", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-6-52/1805/marriage/3/groom", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m2/godfather", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m12/father", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m11/father", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m10/father", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-1-394/1815/death/f4/relative1", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m15/father", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/9/witness2", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m19/father", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/4/witness2", "feofilakt_vasilevich"),
       mention("r1:Журавкино/57-1-396/1819/death/m13/deceased", "feofilakt_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/15/member2", "feofilakt_vasilevich"),
       implied("r1:Журавкино/12-1-1767/1850/household/15", "head", "lukjan_feofilaktovich"))

person("gavriil_stepanovich",
       mention("r1:Журавкино/12-1-229/1795/household/48/member14", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m4/godfather", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-6-63/1806/marriage/5/groom", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f14/father", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m6/godfather", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m18/father", "gavriil_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member12", "gavriil_stepanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member18", "gavriil_stepanovich"))

person("ignatij_kondratevich",
       mention("r1:Журавкино/57-6-63а/1807/death/m3/relative1", "ignatij_kondratevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f4/father", "ignatij_kondratevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m13/godfather", "ignatij_kondratevich"),
       mention("r1:Журавкино/57-1-396/1819/death/m11/deceased", "ignatij_kondratevich"))

person("ignatij_timofeevich",
       mention("r1:Журавкино/12-1-229/1795/household/3/member13", "ignatij_timofeevich"),
       mention("r1:Журавкино/57-1-391/1810/marriage/3/groom", "ignatij_timofeevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m23/father", "ignatij_timofeevich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f6/father", "ignatij_timofeevich"))

person("ilarion_leontievich",
       mention("r1:Авдалово/627-298-12/1782/birth/m5/child", "ilarion_leontievich"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member7", "ilarion_leontievich"))

person("ivan_egorovich_3",
       mention("r1:Журавкино/57-1-391/1810/birth/m10/child", "ivan_egorovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/7/member6", "ivan_egorovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/5/member9", "ivan_egorovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/7/member5", "ivan_egorovich"))

person("ipatij_mihajlovich",
       mention("r1:Журавкино/57-1-394/1815/birth/m13/child", "ivan_mihajlovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m10/deceased", "ipatij_mihajlovich"),
       name=Name(given="Ипатий"))

person("ivan_nestorovich_2",
       mention("r1:Журавкино/57-6-114/1824/birth/m16/child", "ivan_nestorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member7", "ivan_nestorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member5", "ivan_nestorovich"),
       known=[Known(Name(surname="Кочетков"))])

person("juliana_rodionovna",
       mention("r1:Журавкино/57-1-391/1810/birth/f28/godmother", "juliana_rodionovna"),
       mention("r1:Журавкино/57-6-80/1813/birth/f8/godmother", "juliana_rodionovna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/5/member8", "juliana"),
       mention("r1:Журавкино/57-1-402/1831/birth/m10/godmother", "juliana_rodionovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member9", "juliana_rodionovna"))

person("konstantin_klimentovich",
       mention("r1:Журавкино/57-1-391/1810/birth/m9/child", "konstantin_klimentovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/7/groom", "konstantin_klimentovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m9/deceased", "konstantin_klimentovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member12", "konstantin_klimentovich"))

person("kuzma_moiseevich",
       mention("r1:Журавкино/57-1-391/1810/birth/m21/child", "kuzma_moiseevich"),
       mention("r1:Журавкино/57-6-90/1816/death/m4/deceased", "kuzma_moiseevich"))

person("leontij_kondratevich",
       mention("r1:Журавкино/350-2-1074/1762/household/44/member3", "leontij_kondratevich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m5/father", "leontij_kondratevich"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member1", "leontij_kondratevich"),
       mention("r1:Журавкино/57-6-96/1818/death/m15/deceased", "leontij_kondratevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member1", "leontij_kondratevich"))

person("martin_jakovlevich",
       mention("r1:Журавкино/57-1-391/1810/death/m1/deceased", "martin_jakovlevich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/9/member2", "martin_jakovlevich"))

person("matrona_ignatievna",
       mention("r1:Журавкино/57-6-65/1808/birth/f2/godmother", "matrona_ignatievna"),
       mention("r1:Журавкино/57-1-391/1810/birth/f9/godmother", "matrona_ignatievna"))

person("mihail_kuzmich",
       mention("r1:Журавкино/12-1-229/1795/household/23/member33", "mihail_kuzmich"),
       mention("r1:Журавкино/57-1-389а/1804/marriage/2/groom", "mihail_kuzmich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m15/godfather", "mihail_kuzmich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m6/godfather", "mihail_kuzmich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m13/father", "mihail_kuzmich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m22/father", "mihail_kuzmich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f9/father", "mihail_kuzmich"),
       mention("r1:Журавкино/57-6-100/1820/death/m10/relative1", "mihail_kuzmich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f3/father", "mihail_kuzmich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/3/witness1", "mihail_kuzmich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/4/witness2", "mihail_kuzmich"),
       mention("r1:Журавкино/12-1-1385/1834/household/46/member1", "mihail_kuzmich"))

person("nikita_andreevich",
       mention("r1:Журавкино/627-298-30/1794/birth/m4~апр/child", "nikita_andreevich"),
       mention("r1:Журавкино/12-1-229/1795/household/45/member18", "nikita_andreevich"))

person("nikolaj_ivanovich",
       mention("r1:Журавкино/57-6-96/1818/birth/m30/child", "nikolaj_ivanovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m15~нояб/deceased", "nikolaj_ivanovich"))

person("pelageja_moiseevna",
       mention("r1:Журавкино/350-2-1074/1762/household/38/member7", "pelageja_moiseevna"),
       mention("r1:Журавкино/12-1-229/1795/household/24/member8", "pelageja_moiseevna"),
       mention("r1:Журавкино/57-1-391/1810/death/f7/deceased", "pelageja_moiseevna"))

person("porfirij_onisimovich",
       mention("r1:Журавкино/57-1-391/1810/birth/m4/child", "porfirij_onisimovich"),
       mention("r1:Журавкино/57-6-134/1830/death/m7/deceased", "porfirij_onisimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member10", "porfirij_mihajlovich"),
       name=Name(aliases=["Михайлович"]))

person("praskovja_mihajlovna_2",
       mention("r1:Журавкино/57-6-63/1806/marriage/3/bride", "praskovja_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/52/member3", "praskovja"),
       mention("r1:Журавкино/12-1-1767/1850/household/59/member8", "praskovja_mihajlovna"))

person("praskovja_nestorovna",
       mention("r1:Журавкино/57-1-391/1809/birth/f2/mother", "praskovja_nestorovna"),
       mention("r1:Журавкино/57-6-79а/1812/death/f7/relative1", "praskovja_nestorovna"))

person("stepanida_isaievna",
       mention("r1:Журавкино/57-1-389а/1804/birth/f1/godmother", "stepanida_isaievna"),
       mention("r1:Журавкино/57-1-391/1810/death/f1/deceased", "stepanida_isaievna"))

person("stepanida_jakovlevna",
       mention("r1:Журавкино/57-1-391/1810/birth/f6/mother", "stepanida_jakovlevna"),
       mention("r1:Журавкино/57-1-393/1814/birth/f2/mother", "stepanida_jakovlevna"))

person("tatjana_ivanovna_2",
       mention("r1:Журавкино/57-6-134/1830/birth/f5/child", "tatjana_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/death/f6/deceased", "tatjana_ivanovna"))

person("tatjana_nestorovna",
       mention("r1:Журавкино/57-6-118/1826/birth/f6/child", "tatjana_nestorovna"),
       mention("r1:Журавкино/57-6-124/1827/death/f17/deceased", "tatjana_nestorovna"))

person("timofej_konstantinovich",
       mention("r1:Авдалово/281-1-31/1793/birth/f8/father", "timofej_konstantinovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f4/father", "timofej_konstantinovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f12/father", "timofej_konstantinovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m5/godfather", "timofej_konstantinovich"),
       mention("r1:Журавкино/57-6-68/1809/death/m9/relative1", "timofej_konstantinovich"),
       mention("r1:Журавкино/57-1-391/1809/birth/m1/father", "timofej_konstantinovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m5/godfather", "timofej_konstantinovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/11/witness2", "timofej_konstantinovich"))

person("efim_ivanovich",
       mention("r1:Журавкино/57-6-114/1824/birth/f18/father", "efim_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/death/f13/relative1", "efim_ivanovich"))

person("ivan_mihajlovich_2",
       mention("r1:Журавкино/57-6-96/1818/birth/m30/father", "ivan_mihajlovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m15~нояб/relative1", "ivan_mihajlovich"))

# ai: Возможно, это два человека: один крестьянин из Матвеевского Майдана, другой ясачный из
# ai: Журавкина. Ещё не проверено.
person("ivan_mihajlovich_3",
       mention("r1:Журавкино/57-6-80/1813/birth/f4/father", "ivan_mihajlovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f5/father", "ivan_mihajlovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f6/relative1", "ivan_mihajlovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m10/godfather", "ivan_mihajlovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m24/godfather", "ivan_mihajlovich"),
       fixed=[Residence("Матвеевский Майдан")])

person("sergej_perfilovich",
       mention("r1:Журавкино/57-1-391/1810/death/m9/deceased", "sergej_perfilovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f21/father", "sergej_perfilovich"))

person("emeljan_semenovich",
       mention("r1:Журавкино/350-2-1070/1719/household/2/member1", "emeljan_semenovich"),
       mention("r1:Журавкино/350-2-1070/1721/household/2/member1", "emeljan_semenovich"))

person("grigorij_rodionovich",
       mention("r1:Журавкино/350-2-1070/1721/household/10/member3", "grigorij_rodionovich"),
       mention("r1:Журавкино/350-2-1071/1745/household/38/member3", "grigorij_rodionovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/38/member3", "grigorij_rodionovich"))

person("shindjapa_kirdjaevich",
       mention("r1:Журавкино/350-2-1070/1719/household/2/member11", "shindjapa_kirdjaschevich"),
       implied("r1:Журавкино/350-2-1070/1721/household/3", "head", "nushtanza_shindjapin"))

person("ilja_rodionovich",
       mention("r1:Журавкино/350-2-1070/1721/household/10/member2", "ilja_rodionovich"),
       mention("r1:Журавкино/350-2-1071/1745/household/38/member2", "ilja_rodionovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/38/member2", "ilja_rodionovich"))

person("isaj",
       mention("r1:Журавкино/350-2-1070/1719/household/3/member12", "isaija"),
       implied("r1:Журавкино/350-2-1070/1721/household/5", "head", "sergej_isaievich"))

person("nushtanza_shindjapovich",
       mention("r1:Журавкино/350-2-1070/1719/household/2/member12", "nushtanza_shindjapovich"),
       mention("r1:Журавкино/350-2-1070/1721/household/3/member1", "nushtanza_shindjapin"),
       name=Name(aliases=["Шиндяпин"]))

# ai: Отец Кузьмы и Петра: в переписях 1717 года (57 лет) и 1719 года (70 лет) живёт во дворе
# ai: Кузьмы. В 1721 году сам не записан, виден только по отчеству сыновей, «Кузьмы Шумилина» и
# ai: «Петра Шулина».
person("shumila_zhdanovich",
       mention("r1:Журавкино/350-1-132/1717/household/1/member3", "shumila_zhdanovich"),
       mention("r1:Журавкино/350-2-1070/1719/household/1/member2", "shumila_zhdanovich"),
       implied("r1:Журавкино/350-2-1070/1721/household/1", "head", "kuzma_shumilovich"))

person("rodion_stepanovich",
       mention("r1:Журавкино/350-1-132/1717/household/6/member1", "rodion_stepanovich"),
       mention("r1:Журавкино/350-2-1070/1721/household/10/member1", "rodion_stepanovich"),
       mention("r1:Журавкино/350-2-1071/1745/household/38/member1", "rodion_stepanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/38/member1", "rodion_stepanovich"))

person("sergej_isaievich",
       mention("r1:Журавкино/350-2-1070/1719/household/3/member5", "sergej_isaievich"),
       mention("r1:Журавкино/350-2-1070/1721/household/5/member1", "sergej_isaievich"))

person("andrej_kirdjaevich",
       mention("r1:Журавкино/350-1-132/1717/household/2/member3", "andrej_kirdjaevich"),
       mention("r1:Журавкино/350-2-1070/1719/household/2/member8", "andrej_kirdjaschevich"),
       reject=[Reject(Name(patronymic="Кирдящевич"))])

person("feodosija_kondratevna",
       mention("r1:Журавкино/57-6-96/1818/birth/f8/child", "feodosija_kondratevna"),
       mention("r1:Журавкино/57-6-102/1821/death/f1/deceased", "feodosija_kondratevna"))

person("marfa_kondratevna",
       mention("r1:Журавкино/57-6-76/1811/birth/f7/child", "marfa_kondratevna"),
       mention("r1:Журавкино/57-6-80/1813/death/f4/deceased", "marfa_kondratevna"))

person("tihon_kuzmich",
       mention("r1:Журавкино/350-1-132/1717/household/1/member10", "tihon_kuzmich"),
       mention("r1:Журавкино/350-2-1070/1719/household/1/member4", "tihon_kuzmich"))

person("kazej_florovich",
       mention("r1:Журавкино/350-1-132/1717/household/1/member6", "kazej_florovich"),
       mention("r1:Журавкино/350-2-1070/1719/household/1/member11", "kazej_florovich"))

person("kirdjaj",
       mention("r1:Журавкино/350-1-132/1717/household/2/member8", "kirdjaj"),
       mention("r1:Журавкино/350-2-1070/1719/household/2/member15", "kirdjaj"))

# ai: «Козма Шумилин» в 1719 году; в 1721-м к тому же двору приписано: «у Кузмы Шумилина сын
# ai: Дмитрей».
person("kuzma_shumilovich",
       mention("r1:Журавкино/350-1-132/1717/household/1/member1", "kuzma_shumilovich"),
       mention("r1:Журавкино/350-2-1070/1719/household/1/member1", "kuzma_shumilovich"),
       mention("r1:Журавкино/350-2-1070/1721/household/1/member1", "kuzma_shumilovich"),
       name=Name(aliases=["Шумилин"]))

# ai: «Брат родной Петр» в переписи 1719 года и «Петр Шулин» с сыном Учаем в 1721-м.
person("petr_shumilovich",
       mention("r1:Журавкино/350-2-1070/1719/household/1/member5", "petr_shumilovich"),
       mention("r1:Журавкино/350-2-1070/1721/household/1/member6", "petr_shumilovich"))

person("potap_shishkin",
       mention("r1:Журавкино/350-1-132/1717/household/3/member1", "potap_shishkin"),
       mention("r1:Журавкино/350-2-1070/1719/household/3/member1", "potap_shishkin"))

person("zhdan",
       mention("r1:Журавкино/350-1-132/1717/household/1/member15", "zhdan"),
       mention("r1:Журавкино/350-2-1070/1719/household/1/member19", "zhdan"))

person("denis_ivanovich",
       mention("r1:Журавкино/3-1-16/1745/household/1/member7", "denis_ivanovich"),
       mention("r1:Авдалово/1049-12-4/1754/birth/m1/father", "denis_ivanovich"))

person("efim_ivanovich_2",
       mention("r1:Авдалово/627-255-6/1766/birth/m1/child", "efim_ivanovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/3/member1", "efim_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/4/member1", "efim_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m14/father", "efim_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m36/father", "efim_ivanovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/7/member1", "efim_ivanovich"))

person("nikolaj_makarovich",
       mention("r1:Журавкино/3-1-16/1745/household/7/member3", "nikolaj_makarovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/m17/father", "nikolaj_makarovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/9/member3", "nikolaj_makarovich"))

person("makar_dementievich",
       mention("r1:Журавкино/3-1-16/1745/household/7/member1", "makar_dementievich"),
       implied("r1:Журавкино/12-1-434;part-2/1811/household/9", "head", "jakov_makarovich"))

person("artemij_kuzmich",
       mention("r1:Журавкино/350-2-1071/1745/household/6/member2", "artemij_kuzmich"),
       mention("r1:Журавкино/350-2-1074/1762/household/6/member3", "artemij_kuzmich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m12/godfather", "artemij_kuzmich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m16/godfather", "artemij_kuzmich"),
       mention("r1:Журавкино/12-1-229/1795/household/7/member1", "artemij_kuzmich"),
       mention("r1:Журавкино/627-298-32/1796/death/m6/deceased", "artemij_kuzmich"))

person("ilja_artemievich",
       mention("r1:Авдалово/627-298-12/1782/marriage/2/groom", "ilja_artemievich"),
       mention("r1:Авдалово/281-1-31/1793/birth/m10/godfather", "ilja_artemievich"),
       mention("r1:Журавкино/12-1-229/1795/household/7/member3", "ilja_artemievich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m9/godfather", "ilja_artemievich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m12/father", "ilja_artemievich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/4/witness1", "ilja_artemievich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/3/witness2", "ilja_artemievich"),
       mention("r1:Журавкино/57-6-131/1829/death/m10/deceased", "ilja_artemievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member1", "ilja_artemievich"),
       implied("r1:Журавкино/12-1-1767/1850/household/44", "head", "ivan_ilich_chepaev"))

person("praskovja_artemievna",
       mention("r1:Журавкино/350-2-1074/1762/household/22/member13", "praskovja_artemievna"),
       mention("r1:Авдалово/627-298-12/1782/marriage/2/bride", "praskovja_artemievna"),
       mention("r1:Журавкино/12-1-229/1795/household/7/member5", "praskovja_artemievna"),
       mention("r1:Журавкино/57-6-118/1826/death/f1/deceased", "praskovja_artemievna"))

person("aleksej_andreevich_3",
       mention("r1:Журавкино/350-2-1071/1745/household/19/member2", "aleksej_andreevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/19/member2", "aleksej_andreevich"),
       mention("r1:Журавкино/12-1-229/1795/household/19/member1", "aleksej_andreevich"),
       mention("r1:Журавкино/57-6-52/1805/death/m12/deceased", "aleksej_andreevich"))

person("feodosija_mihajlovna",
       mention("r1:Журавкино/12-1-229/1795/household/19/member7", "feodosija_mihajlovna"),
       mention("r1:Журавкино/57-6-65/1808/birth/f11/godmother", "feodosija_mihajlovna"),
       mention("r1:Журавкино/57-1-391/1810/marriage/3/bride", "feodosija_mihajlovna"),
       mention("r1:Журавкино/57-1-391/1810/birth/f7/godmother", "feodosija_mihajlovna"),
       mention("r1:Журавкино/57-6-100/1820/marriage/2/witness4", "feodosija_mihajlovna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/7/witness4", "feodosija_mihajlovna"),
       mention("r1:Журавкино/57-6-124/1827/marriage/1/witness4", "feodosija_mihajlovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/9/witness4", "feodosija_mihajlovna"))

person("mihail_alekseevich",
       mention("r1:Журавкино/350-2-1074/1762/household/19/member4", "mihail_alekseevich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m11/godfather", "mihail_alekseevich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m5/godfather", "mihail_alekseevich"),
       mention("r1:Журавкино/12-1-229/1795/household/19/member2", "mihail_alekseevich"),
       mention("r1:Журавкино/57-6-131/1829/death/m2/deceased", "mihail_alekseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/38/member1", "mihail_alekseevich"))

person("savelij_nikiforovich_4",
       mention("r1:Журавкино/57-6-65/1808/birth/f2/father", "savelij_nikiforovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f9/father", "savelij_nikiforovich"))

person("evdokija_mihajlovna",
       mention("r1:Авдалово/627-255-15/1773/marriage/3/bride", "evdokija_mihajlovna"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member15", "evdokija_mihajlovna"),
       fixed=[Birth(place="Тихоновка")])

person("agrippina_ermolaevna",
       mention("r1:Журавкино/57-6-105/1822/marriage/12/bride", "agrippina_ermolaevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/29/member4", "agrippina"),
       mention("r1:Журавкино/57-1-404/1835/birth/f9/mother", "agrippina_ermolaevna"))

person("anastasija_vasilevna_4",
       mention("r1:Журавкино/57-1-404/1835/birth/f23/child", "anastasija_vasilevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/7/member6", "anastasija_vasilevna"))

person("anna_moiseevna",
       mention("r1:Журавкино/57-6-63а/1807/birth/f13/child", "anna_moiseevna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/16/bride", "anna_moiseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/54/member10", "anna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m5/mother", "anna_moiseevna"),
       mention("r1:Журавкино/57-1-404/1835/death/f11/deceased", "anna_moiseevna"))

person("darja_ivanovna_3",
       mention("r1:Журавкино/57-1-402/1831/birth/f7/child", "darja_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member13", "darja_ivanovna"),
       mention("r1:Журавкино/57-1-404/1835/death/f1/deceased", "darja_ivanovna"))

person("egor_agapitovich",
       mention("r1:Журавкино/12-1-1378/1834/household/1и/member3", "egor_agapitovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m20/deceased", "egor_agapitovich"))

person("evdokija_fedorovna_2",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member15", "evdokija_fedorovna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/3/bride", "evdokija_fedorovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f3/mother", "evdokija_fedorovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/4/member4", "evdokija"),
       mention("r1:Журавкино/57-6-168/1836/birth/f5/mother", "evdokija_fedorovna"))

person("evdokija_isaakievna",
       mention("r1:Журавкино/57-1-404/1835/birth/f4/child", "evdokija_isaakievna"),
       mention("r1:Журавкино/57-1-404/1835/death/f16/deceased", "evdokija_isaakievna"))

person("evdokija_petrovna",
       mention("r1:Журавкино/12-1-1378/1834/household/1/member11", "evdokija_petrovna"),
       mention("r1:Журавкино/57-1-404/1835/death/f6/deceased", "evdokija_petrovna"))

person("evdokija_semenovna",
       mention("r1:Журавкино/57-1-404/1835/birth/f2/child", "evdokija_semenovna"),
       mention("r1:Журавкино/57-1-404/1835/death/f19/deceased", "evdokija_semenovna"))

person("irina_mefodievna",
       mention("r1:Журавкино/57-1-404/1835/birth/f9/child", "irina_mefodievna"),
       mention("r1:Журавкино/57-1-404/1835/death/f18/deceased", "irina_mefodievna"))

person("jakov_aleksandrovich",
       mention("r1:Журавкино/1049-10-90/1800/birth/m8/father", "jakov_ivanovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m10/father", "jakov_aleksandrovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/12/member2", "jakov_aleksandrovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/7/member8", "jakov_aleksandrovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member1", "jakov_aleksandrovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m3/deceased", "jakov_aleksandrovich"),
       name=Name(patronymic="Александрович", aliases=["Иванович"]))

person("justina_grigorevna",
       mention("r1:Журавкино/57-6-148/1832/birth/f19/child", "justina_grigorevna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member16", "justina_grigorevna"),
       mention("r1:Журавкино/57-1-404/1835/death/f9/deceased", "justina_grigorevna"))

person("kirill_avraamovich",
       mention("r1:Авдалово/627-298-17/1784/marriage/1/groom", "kirill_avraamovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m21/father", "kirill_avraamovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m13/deceased", "kirill_avraamovich"))

person("kondratij_fedorovich",
       mention("r1:Журавкино/57-1-404/1835/birth/m5/child", "kondratij_fedorovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m9/deceased", "kondratij_fedorovich"))

person("leontij_naumovich",
       mention("r1:Журавкино/57-6-148/1832/birth/m16/child", "leontij_naumovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member8", "leontij_naumovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/71/member6", "leontij_naumovich"))

person("mefodij_andreevich",
       mention("r1:Журавкино/57-6-45/1803/birth/m7/child", "mefodij_andreevich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/12/groom", "mefodij_andreevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f11/father", "neofit_andreevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m20/father", "neofit_andreevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/29/member3", "nefed_andreevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f9/father", "mefodij_andreevich"),
       mention("r1:Журавкино/57-1-404/1835/death/f18/relative1", "mefodij_andreevich"),
       mention("r1:Журавкино/57-6-168/1836/death/m17/deceased", "mefodij_andreevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/32/member2", "nefed_andreevich"),
       name=Name(aliases=["Неофит", "Нефед"]))

person("neonilla_evtropievna",
       mention("r1:Журавкино/57-1-404/1835/birth/f19/child", "neonilla_evtropievna"),
       mention("r1:Журавкино/12-1-1767/1850/household/61/member6", "neonilla_evtropievna"))

person("neonilla_ivanovna_2",
       mention("r1:Журавкино/57-1-404/1835/birth/f20/child", "neonilla_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member12", "neonilla_ivanovna"))

person("nikita_konstantinovich",
       mention("r1:Журавкино/57-1-394/1815/birth/m15/child", "nikita_konstantinovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/2/member5", "nikita_konstantinovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/3/member9", "nikita_konstantinovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/9/groom", "nikita_konstantinovich"))

person("petr_demidovich",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/9/member6", "petr_demidovich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/4/groom", "petr_demidovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f22/father", "petr_demidovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/15/member5", "petr_demidovich"),
       mention("r1:Журавкино/57-1-404/1835/death/f2/relative1", "petr_demidovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m12/father", "petr_demidovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f1/godfather", "petr_demidovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m23/father", "petr_demidovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/f3/father", "petr_demidovich"))

person("praskovja_naumovna",
       mention("r1:Журавкино/57-1-404/1835/birth/f12/child", "praskovja_naumovna"),
       mention("r1:Журавкино/57-1-404/1835/death/f17/deceased", "praskovja_naumovna"))

person("praskovja_petrovna_2",
       mention("r1:Журавкино/57-1-404/1835/birth/f18/child", "praskovja_petrovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member13", "praskovja_petrovna"))

person("stepanida_jakovlevna_2",
       mention("r1:Авдалово/281-1-31/1793/marriage/2/bride", "stepanida_jakovlevna"),
       mention("r1:Журавкино/12-1-229/1795/household/24/member13", "stepanida_jakovlevna"),
       mention("r1:Журавкино/12-1-229/1795/household/6/member4", "stepanida_jakovlevna"))

# ai: Отчество пишут и «Игнатовна», и «Игнатиевна» (1802, 1818, 1822 и 1835 годы).
person("tatjana_ignatovna",
       mention("r1:Журавкино/57-6-36/1801/birth/f1/godmother", "tatjana_ignatievna"),
       mention("r1:Журавкино/57-6-40а/1802/birth/f1/godmother", "tatjana_ignatievna"),
       mention("r1:Журавкино/57-6-96/1818/birth/f1/godmother", "tatjana_ignatievna"),
       mention("r1:Журавкино/57-6-105/1822/birth/f4/godmother", "tatjana_ignatievna"),
       mention("r1:Журавкино/57-1-404/1835/death/f12/deceased", "tatjana_ignatievna"),
       name=Name(patronymic="Игнатьевна", aliases=["Игнатиевна"]))

person("tit_konstantinovich",
       mention("r1:Авдалово/627-298-12/1782/birth/m18/father", "tit_konstantinovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m2/godfather", "tit_konstantinovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/5/witness2", "tit_konstantinovich"),
       mention("r1:Журавкино/57-6-96/1818/marriage/3/witness1", "tit_konstantinovich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/3/witness1", "tit_konstantinovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/4/witness1", "tit_konstantinovich"),
       mention("r1:Журавкино/57-6-102/1821/marriage/1/witness1", "tit_konstantinovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/2/witness1", "tit_konstantinovich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/1/witness1", "tit_konstantinovich"),
       mention("r1:Журавкино/57-6-114/1824/marriage/2/witness1", "tit_konstantinovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m12/deceased", "tit_konstantinovich"))

person("trofim_ksenofontovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m28/child", "trofim_ksenofontovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/29/member10", "trofim_ksenofontovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m14/deceased", "trofim_ksenofontovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/32/member5", "trofim_ksenofontovich"))

person("zahar_semenovich",
       mention("r1:Журавкино/57-6-105/1822/marriage/3/groom", "zahar_semenovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m22/father", "zahar_semenovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f3/father", "zahar_semenovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f15/godfather", "zahar_semenovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/4/member3", "zahar_semenovich"),
       mention("r1:Журавкино/57-1-404/1835/death/f4/relative1", "zahar_semenovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f5/father", "zahar_semenovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m10/deceased", "zahar_semenovich"),
       mention("r1:Журавкино/57-6-168/1836/death/f8/relative1", "zahar_semenovich"),
       fixed=[Birth(place="Усть-Парцы")])

person("sergej_ivanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/41/member1", "sergej_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/41/member1", "sergej_ivanovich"),
       implied("r1:Журавкино/12-1-229/1795/household/45", "head", "moisej_sergeevich"))

# ai: Взята в жёны из села Зарубкина, из ясачных крестьян: так в ревизиях 1762 года (двор 3, 40 лет)
# ai: и 1795 года (двор 3, вдова, 72 года).
person("agrippina_moiseevna",
       mention("r1:Журавкино/350-2-1074/1762/household/3/member2", "agrippina_moiseevna"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member1", "agrippina_moiseevna"),
       mention("r1:Журавкино/57-6-36/1800/death/f1/deceased", "agrippina_moiseevna"),
       name=Name(aliases=["Аграфена"]))

person("akilina_efimovna",
       mention("r1:Журавкино/350-2-1074/1762/household/1/member4", "akilina_efimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/1/member2", "akilina_efimovna"))

person("aleksej_tihonovich",
       mention("r1:Журавкино/350-2-1074/1762/household/3/member6", "aleksej_tihonovich"),
       mention("r1:Авдалово/627-298-12/1782/birth/f1/father", "aleksej_tihonovich"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member5", "aleksej_tihonovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m21/godfather", "aleksej_tihonovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m14/godfather", "aleksej_tihonovich"),
       mention("r1:Журавкино/57-6-79а/1812/death/m7/deceased", "aleksej_tihonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member12", "aleksej"))

person("anton_moiseevich",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member10", "anton_moiseevich"),
       mention("r1:Авдалово/627-298-12/1782/marriage/4/groom", "anton_moiseevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m1/godfather", "anton_moiseevich"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member9", "anton_moiseevich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m2/godfather", "anton_moiseevich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m1/deceased", "anton_moiseevich"))

person("efimija_konstantinovna",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member14", "efimija_konstantinovna"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member21", "efimija_konstantinovna"))

person("elena_tihonovna",
       mention("r1:Журавкино/350-2-1074/1762/household/3/member7", "elena_tihonovna"),
       mention("r1:Авдалово/627-298-12/1782/birth/f1/godmother", "elena_tihonovna"),
       mention("r1:Журавкино/12-1-229/1795/household/11/member10", "elena_tihonovna"),
       mention("r1:Журавкино/57-1-395/1817/death/f7/deceased", "elena_tihonovna"))

person("elena_vasilevna",
       mention("r1:Журавкино/350-2-1074/1762/household/41/member8", "elena_vasilevna"),
       mention("r1:Журавкино/12-1-229/1795/household/45/member3", "elena_vasilevna"))

person("fedor_moiseevich",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member9", "fedor_moiseevich"),
       mention("r1:Авдалово/627-255-15/1773/birth/f8/father", "fedor_moiseevich"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member8", "fedor_moiseevich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m5/deceased", "fedor_moiseevich"))

person("iakim_kuzmich",
       mention("r1:Журавкино/350-2-1071/1745/household/1/member2", "iakim_kuzmich"),
       mention("r1:Журавкино/350-2-1074/1762/household/1/member3", "iakim_kuzmich"),
       mention("r1:Журавкино/12-1-229/1795/household/1/member1", "iakim_kuzmich"))

person("irina_tihonovna",
       mention("r1:Журавкино/350-2-1074/1762/household/3/member8", "irina_tihonovna"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member7", "irina_tihonovna"))

person("ivan_eliseevich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member16", "ivan_eliseevich"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member22", "ivan_eliseevich"))

person("ivan_iakimovich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/1/member3", "ivan_iakimovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/1/member5", "ivan_iakimovich"))

person("ksenija_alekseevna",
       mention("r1:Авдалово/627-298-12/1782/birth/f1/child", "ksenija_alekseevna"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member23", "ksenija_alekseevna"))

person("kuzma_sergeevich",
       mention("r1:Журавкино/350-2-1071/1745/household/1/member1", "kuzma_sergeevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/1/member1", "kuzma_sergeevich"))

person("marfa_antipovna",
       mention("r1:Авдалово/627-298-12/1782/marriage/4/bride", "marfa_antipovna"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member17", "marfa_antipovna"),
       fixed=[Birth(Date(1767), place="Вадовские Селищи")])

person("mihail_eliseevich",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member17", "mihail_eliseevich"),
       mention("r1:Авдалово/281-1-31/1793/death/m9/deceased", "mihail_eliseevich"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member23", "mihail_eliseevich"))

person("moisej_sergeevich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/41/member3", "moisej_sergeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/45/member1", "moisej_sergeevich"),
       mention("r1:Журавкино/57-6-68/1809/death/m15/deceased", "moisej_sergeevich"))

person("pelageja_andreevna",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member2", "pelageja_andreevna"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member2", "pelageja_andreevna"))

person("semen_tihonovich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/3/member5", "semen_tihonovich"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member4", "semen_tihonovich"))

person("tihon_ivanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/3/member1", "tihon_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/3/member1", "tihon_ivanovich"),
       fixed=[Death(Date(1765, range='between', end_year=1782))])

person("vasilij_sergeevich",
       mention("r1:Журавкино/350-2-1071/1745/household/2/member3", "vasilij_sergeevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/2/member4", "vasilij_sergeevich"))

person("afanasij_borisovich",
       mention("r1:Журавкино/350-2-1071/1745/household/4/member4", "afanasij_borisovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/4/member11", "afanasij_borisovich"))

person("agapit_rodionovich",
       mention("r1:Журавкино/350-2-1071/1745/household/36/member2", "agapit_rodionovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/36/member2", "agapit_rodionovich"))

person("boris_ivanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/4/member2", "boris_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/4/member2", "boris_ivanovich"))

person("darja_kuzminichna",
       mention("r1:Журавкино/350-2-1074/1762/household/14/member2", "darja_kuzminichna"),
       mention("r1:Журавкино/12-1-229/1795/household/14/member1", "darja_kuzminichna"),
       mention("r1:Журавкино/57-6-52/1805/death/f3/deceased", "darja_kuzminichna"))

person("dmitrij_leontievich",
       mention("r1:Журавкино/350-2-1074/1762/household/4/member5", "dmitrij_leontievich"),
       mention("r1:Авдалово/627-298-17/1784/death/m5/deceased", "dmitrij_leontievich"),
       mention("r1:Журавкино/12-1-229/1795/household/4/member3", "dmitrij_leontievich"))

person("fedor_borisovich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/4/member12", "fedor_borisovich"),
       mention("r1:Журавкино/12-1-229/1795/household/5/member1", "fedor_borisovich"))

person("feodora_petrovna",
       mention("r1:Журавкино/350-2-1074/1762/household/4/member9", "feodora_petrovna"),
       mention("r1:Журавкино/12-1-229/1795/household/4/member9", "feodora_petrovna"))

person("feofilakt_feofilaktovich",
       mention("r1:Журавкино/350-2-1071/1745/household/5/member1", "feofilakt_feofilaktovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/5/member1", "feofilakt_feofilaktovich"))

person("glikerija_ignatievna",
       mention("r1:Журавкино/350-2-1074/1762/household/7/member2", "glikerija_ignatievna"),
       mention("r1:Журавкино/12-1-229/1795/household/8/member2", "glikerija_ignatievna"))

person("iakim_kirillovich",
       mention("r1:Журавкино/350-2-1071/1745/household/13/member2", "iakim_kirillovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/13/member2", "iakim_kirillovich"),
       mention("r1:Журавкино/12-1-229/1795/household/11/member1", "iakim_kirillovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member17", "iakim_kirillovich"))

person("ilarion_stepanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/16/member2", "ilarion_stepanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/16/member2", "ilarion_stepanovich"))

person("ilja_ivanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/7/member1", "ilja_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/7/member1", "ilja_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/8/member1", "ilja_ivanovich"))

person("iosif_kuzmich",
       mention("r1:Журавкино/350-2-1071/1745/household/6/member3", "iosif_kuzmich"),
       mention("r1:Журавкино/350-2-1074/1762/household/6/member4", "iosif_kuzmich"))

person("irina_artemievna",
       mention("r1:Авдалово/627-298-17/1784/birth/f12/godmother", "irina_artemievna"),
       mention("r1:Журавкино/12-1-229/1795/household/11/member17", "irina_artemievna"))

person("isaija_semenovich",
       mention("r1:Журавкино/350-2-1071/1745/household/49/member2", "isaija_semenovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/49/member3", "isaija_semenovich"))

person("jakov_borisovich",
       mention("r1:Журавкино/350-2-1074/1762/household/4/member13", "jakov_borisovich"),
       mention("r1:Журавкино/12-1-229/1795/household/6/member1", "jakov_borisovich"))

person("kirill_ostapovich",
       mention("r1:Журавкино/350-2-1071/1745/household/13/member1", "kirill_ostapovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/13/member1", "kirill_ostapovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member19", "kirill_ostapovich"))

person("kuzma_ivanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/6/member1", "kuzma_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/6/member1", "kuzma_ivanovich"))

person("maksim_ilich",
       mention("r1:Журавкино/350-2-1071/1745/household/7/member2", "maksim_ilich"),
       mention("r1:Журавкино/350-2-1074/1762/household/7/member3", "maksim_ilich"))

person("nikon_rodionovich",
       mention("r1:Журавкино/350-2-1071/1745/household/36/member3", "nikon_rodionovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/36/member3", "nikon_rodionovich"),
       mention("r1:Журавкино/12-1-229/1795/household/37/member1", "nikon_rodionovich"))

person("onisim_iakimovich",
       mention("r1:Авдалово/627-298-17/1784/birth/f12/relative1", "onisim_iakimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/11/member4", "onisim_iakimovich"))

person("praskovja_dmitrievna",
       mention("r1:Журавкино/350-2-1074/1762/household/6/member5", "praskovja_dmitrievna"),
       mention("r1:Журавкино/12-1-229/1795/household/7/member2", "praskovja_dmitrievna"))

person("rodion_nikitich",
       mention("r1:Журавкино/350-2-1071/1745/household/36/member1", "rodion_nikitich"),
       mention("r1:Журавкино/350-2-1074/1762/household/36/member1", "rodion_nikitich"))

person("semen_andreevich",
       mention("r1:Журавкино/350-2-1070/1723/household/27/member2", "semen_andreevich"),
       mention("r1:Журавкино/350-2-1071/1745/household/49/member1", "semen_andreevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/49/member1", "semen_andreevich"))

person("stepan_julianovich",
       mention("r1:Журавкино/350-2-1071/1745/household/16/member1", "stepan_julianovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/16/member1", "stepan_julianovich"))

person("stepan_kirillovich",
       mention("r1:Журавкино/350-2-1071/1745/household/13/member3", "stepan_kirillovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/13/member3", "stepan_kirillovich"))

person("timofej_leontievich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/4/member3", "timofej_leontievich"),
       mention("r1:Журавкино/350-2-1074/1762/household/4/member4", "timofej_leontievich"))

person("juliana_vasilevna",
       mention("r1:Журавкино/350-2-1074/1762/household/4/member3", "juliana_vasilevna"),
       mention("r1:Журавкино/12-1-229/1795/household/4/member2", "juliana_vasilevna"))

person("elisej_ilich",
       mention("r1:Журавкино/350-2-1074/1762/household/7/member5", "elisej_ilich"),
       mention("r1:Журавкино/1049-10-90/1800/death/m3/deceased", "elisej_ilich"))

person("ivan",
       implied("r1:Журавкино/350-2-1071/1745/household/4", "head", "leontij_ivanovich"),
       implied("r1:Журавкино/350-2-1074/1762/household/4", "head", "leontij_ivanovich"))

person("agafja_nikolaevna",
       mention("r1:Журавкино/57-1-396/1819/birth/f5/child", "agafja_nikolaevna"),
       mention("r1:Журавкино/57-6-100/1820/death/f2/deceased", "agafja_nikolaevna"))

person("aleksej_fedorovich",
       mention("r1:Журавкино/350-2-1071/1745/household/9/member1", "aleksej_fedorovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/9/member1", "aleksej_fedorovich"))

person("artemij_fedorovich",
       mention("r1:Журавкино/350-2-1071/1745/household/11/member1", "artemij_fedorovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/11/member1", "artemij_fedorovich"))

person("boris_nikolaevich",
       mention("r1:Журавкино/350-2-1071/1745/household/10/member2", "boris_nikolaevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/10/member3", "boris_nikolaevich"),
       mention("r1:Журавкино/12-1-229/1795/household/9/member1", "boris_nikolaevich"))

person("darja_dementievna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/13/member9", "darja_dementievna"),
       mention("r1:Журавкино/12-1-229/1795/household/10/member2", "darja_dementievna"))

person("darja_jakovlevna",
       mention("r1:Журавкино/350-2-1074/1762/household/13/member12", "darja_jakovlevna"),
       mention("r1:Журавкино/12-1-229/1795/household/13/member1", "darja_jakovlevna"))

person("evdokija_iakimovna_2",
       mention("r1:Журавкино/12-1-229/1795/household/11/member6", "evdokija_iakimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member15", "evdokija_iakimovna"))

person("fekla_fedorovna",
       mention("r1:Журавкино/350-2-1074/1762/household/15/member2", "fekla_fedorovna"),
       mention("r1:Журавкино/12-1-229/1795/household/15/member2", "fekla_fedorovna"))

person("gavriil_efimovich",
       mention("r1:Журавкино/350-2-1071/1745/household/14/member1", "gavriil_efimovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/14/member1", "gavriil_efimovich"))

person("irina_vasilevna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/30/member12", "irina_vasilevna"),
       mention("r1:Журавкино/12-1-229/1795/household/29/member6", "irina_vasilevna"),
       fixed=[Residence("Журавкино")])

person("ivan_vasilevich_5",
       mention("r1:Журавкино/350-2-1071/1745/household/23/member2", "ivan_vasilevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/23/member2", "ivan_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member1", "ivan_vasilevich"))

person("jakov_vasilevich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/12/member2", "jakov_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/10/member3", "jakov_vasilevich"))

person("ksenija_stepanovna",
       mention("r1:Журавкино/57-1-393/1814/birth/f3/child", "ksenija_stepanovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f48/godmother", "ksenija_stepanovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f8/godmother", "ksenija_stepanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f10/godmother", "ksenija_stepanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/68/member3", "ksenija_stepanovna"),
       mention("r1:Журавкино/57-6-168/1836/marriage/10/bride", "ksenija_stepanovna"))

person("kuzma_vladimirovich",
       mention("r1:Журавкино/350-2-1071/1745/household/26/member1", "kuzma_vladimirovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/26/member1", "kuzma_vladimirovich"))

person("kuzma_vladimirovich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/8/member1", "kuzma_vladimirovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/8/member1", "kuzma_vladimirovich"))

person("marfa_vasilevna_3",
       mention("r1:Журавкино/350-2-1074/1762/household/30/member13", "marfa_vasilevna"),
       mention("r1:Журавкино/12-1-229/1795/household/26/member13", "marfa_vasilevna"),
       mention("r1:Журавкино/12-1-229/1795/household/29/member7", "marfa_vasilevna"))

person("melanija_nikolaevna",
       mention("r1:Журавкино/350-2-1074/1762/household/10/member4", "melanija_nikolaevna"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member27", "melanija_nikolaevna"),
       mention("r1:Журавкино/57-6-45/1803/death/f3/deceased", "melanija_nikolaevna"))

person("mihail_fedorovich",
       mention("r1:Журавкино/350-2-1071/1745/household/30/member1", "mihail_fedotovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/30/member1", "mihail_fedorovich"),
       mention("r1:Авдалово/627-255-15/1773/death/f2/relative1", "mihail_fedotovich"),
       mention("r1:Журавкино/12-1-229/1795/household/29/member1", "mihail_fedorovich"),
       name=Name(patronymic="Федорович", aliases=["Федотович"]))

person("nikita_emeljanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/15/member2", "nikita_emeljanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/15/member1", "nikita_emeljanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/15/member1", "nikita_emeljanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member19", "nikita_emeljanovich"))

person("nikita_vasilevich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/23/member3", "nikita_vasilevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/23/member3", "nikita_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member2", "nikita_vasilevich"))

person("nikolaj_mihajlovich",
       mention("r1:Журавкино/350-2-1071/1745/household/10/member1", "nikolaj_mihajlovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/10/member1", "nikolaj_mihajlovich"))

person("nikolaj_mihajlovich_2",
       mention("r1:Журавкино/57-1-396/1819/birth/f5/father", "nikolaj_mihajlovich"),
       mention("r1:Журавкино/57-6-100/1820/death/f2/relative1", "nikolaj_mihajlovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m4/father", "nikolaj_mihajlovich"))

person("praskovja_semenovna",
       mention("r1:Журавкино/350-2-1074/1762/household/30/member11", "praskovja_semenovna"),
       mention("r1:Журавкино/12-1-229/1795/household/29/member3", "praskovja_semenovna"))

person("sofja_vasilevna",
       mention("r1:Журавкино/350-2-1074/1762/household/12/member3", "sofja_vasilevna"),
       mention("r1:Журавкино/57-1-397/1823/death/f6/deceased", "sofja_vasilevna"))

person("vasilij_ivanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/12/member1", "vasilij_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/12/member1", "vasilij_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/10/member1", "vasilij_ivanovich"))

person("vasilij_ivanovich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/23/member1", "vasilij_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/23/member1", "vasilij_ivanovich"),
       implied("r1:Журавкино/12-1-229/1795/household/23", "head", "ivan_vasilevich"))

person("vasilij_mihajlovich",
       mention("r1:Журавкино/350-2-1074/1762/household/30/member4", "vasilij_mihajlovich"),
       mention("r1:Журавкино/12-1-229/1795/household/29/member2", "vasilij_mihajlovich"))

person("agafja_ivanovna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/16/member6", "agafja_ivanovna"),
       mention("r1:Журавкино/57-6-80/1813/death/f2/deceased", "agafja_ivanovna"))

person("efim_fedorovich",
       mention("r1:Журавкино/350-2-1074/1762/household/30/member10", "efim_fedorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/31/member2", "efim_fedorovich"))

person("fedor_fedorovich",
       mention("r1:Журавкино/350-2-1071/1745/household/17/member2", "fedor_fedorovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/17/member1", "fedor_fedorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/17/member1", "fedor_fedorovich"))

person("longin_emeljanovich",
       mention("r1:Журавкино/57-1-404/1835/birth/m24/child", "longin_emeljanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/13/member5", "longin_emeljanovich"))

person("matrona_grigorevna",
       mention("r1:Журавкино/350-2-1074/1762/household/30/member9", "matrona_grigorevna"),
       mention("r1:Журавкино/627-298-30/1794/death/f5/deceased", "matrona_grigorevna"),
       mention("r1:Журавкино/12-1-229/1795/household/31/member1", "matrona_grigorevna"))

person("nikolaj_fedorovich",
       mention("r1:Журавкино/350-2-1074/1762/household/17/member3", "nikolaj_fedorovich"),
       mention("r1:Авдалово/627-255-18/1774/marriage/4/groom", "nikolaj_ivanovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m20/godfather", "nikolaj_fedorovich"),
       mention("r1:Авдалово/281-1-31/1793/birth/m5/father", "nikolaj_fedorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/17/member3", "nikolaj_fedorovich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/2/witness1", "nikolaj_fedorovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m2/deceased", "nikolaj_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member1", "nikolaj_fedorovich"),
       reject=[Reject(Name(patronymic="Иванович"))])

person("stepan_stepanovich",
       mention("r1:Журавкино/350-2-1074/1762/household/16/member3", "stepan_stepanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/16/member1", "stepan_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/49/member4", "stepan_stepanovich"))

person("leontij_semenovich",
       mention("r1:Журавкино/350-2-1071/1745/household/22/member1", "meletij_semenovich"),
       mention("r1:Авдалово/1049-12-4/1754/birth/m6/father", "leontij_semenovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/22/member1", "leontij_semenovich"),
       implied("r1:Журавкино/12-1-229/1795/household/22", "head", "artemij_leontievich"))

person("agafja_petrovna",
       mention("r1:Журавкино/350-2-1074/1762/household/47/member2", "agafja_petrovna"),
       mention("r1:Журавкино/12-1-229/1795/household/50/member1", "agafja_petrovna"))

person("andrej_sergeevich",
       mention("r1:Журавкино/350-2-1071/1745/household/19/member1", "andrej_sergeevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/19/member1", "andrej_sergeevich"))

person("andrej_vasilevich_2",
       mention("r1:Авдалово/627-298-12/1782/birth/m13/child", "adrian_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/21/member11", "andrej_vasilevich"),
       name=Name(given="Андрей", aliases=["Андриан"]))

# ai: Отец назван «Мелентий» в ревизии 1745 года и «Леонтий» в ревизии 1762-го.
person("artemij_leontievich",
       mention("r1:Журавкино/350-2-1071/1745/household/22/member2", "artemij_meletievich"),
       mention("r1:Журавкино/350-2-1074/1762/household/22/member3", "artemij_leontievich"),
       mention("r1:Журавкино/12-1-229/1795/household/22/member1", "artemij_leontievich"),
       reject=[Reject(Name(patronymic="Мелетиевич"))])

person("darja_moiseevna",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member12", "darja_moiseevna"),
       mention("r1:Авдалово/627-255-18/1774/marriage/4/bride", "darja_moiseevna"),
       mention("r1:Журавкино/12-1-229/1795/household/17/member8", "darja_moiseevna"),
       mention("r1:Журавкино/57-6-114/1824/death/f5/deceased", "darja_moiseevna"))

person("efim_pavlovich",
       mention("r1:Журавкино/350-2-1074/1762/household/24/member3", "efim_pavlovich"),
       mention("r1:Журавкино/12-1-229/1795/household/24/member3", "efim_pavlovich"))

person("efimija_afanasievna",
       mention("r1:Журавкино/350-2-1074/1762/household/21/member2", "efimija_afanasievna"),
       mention("r1:Журавкино/12-1-229/1795/household/21/member2", "efimija_afanasievna"))

person("georgij_vasilevich",
       mention("r1:Журавкино/350-2-1074/1762/household/23/member4", "egor_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member3", "egor_vasilevich"),
       name=Name(given="Георгий", aliases=["Егор"]))

person("ekaterina_afanasievna",
       mention("r1:Журавкино/350-2-1074/1762/household/23/member8", "ekaterina_afanasievna"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member4", "ekaterina_afanasievna"))

person("ekaterina_vasilevna",
       mention("r1:Авдалово/1049-12-4/1754/birth/f7/child", "ekaterina_vasilevna"),
       mention("r1:Журавкино/350-2-1074/1762/household/20/member5", "ekaterina_vasilevna"))

person("evdokija_gerasimovna",
       mention("r1:Авдалово/627-255-15/1773/birth/f5/child", "evdokija_gerasimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/12/member2", "evdokija_gerasimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/22/member17", "evdokija_gerasimovna"))

person("evdokija_nikitichna",
       mention("r1:Журавкино/350-2-1074/1762/household/23/member11", "evdokija_nikitichna"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member18", "evdokija_nikitichna"))

person("fedor_egorovich",
       mention("r1:Журавкино/350-2-1071/1745/household/21/member1", "fedor_egorovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/21/member1", "fedor_egorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/21/member1", "fedor_egorovich"))

person("feodora_petrovna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/22/member10", "feodosija_petrovna"),
       mention("r1:Журавкино/12-1-229/1795/household/22/member3", "feodora_petrovna"),
       name=Name(given="Феодора", aliases=["Феодосия"]))

person("gerasim_leontievich",
       mention("r1:Журавкино/350-2-1074/1762/household/22/member4", "gerasim_leontievich"),
       mention("r1:Авдалово/627-255-15/1773/birth/f5/father", "gerasim_leontievich"),
       mention("r1:Журавкино/12-1-229/1795/household/22/member2", "gerasim_leontievich"))

person("gleb_vladimirovich",
       mention("r1:Журавкино/350-2-1071/1745/household/18/member1", "gleb_vladimirovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/18/member1", "gleb_vladimirovich"),
       mention("r1:Журавкино/12-1-229/1795/household/18/member1", "gleb_vladimirovich"))

person("ignatij_fedorovich",
       mention("r1:Журавкино/12-1-229/1795/household/17/member5", "ignatij_fedorovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m7/father", "ignatij_fedorovich"),
       mention("r1:Журавкино/57-1-397/1823/death/m5/deceased", "ignatij_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member1", "ignatij_fedorovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/29", "head", "lev_ignatievich"))

person("iosif_leontievich",
       mention("r1:Авдалово/1049-12-4/1754/birth/m6/child", "iosif_leontievich"),
       mention("r1:Журавкино/350-2-1074/1762/household/22/member5", "iosif_leontievich"))

person("ivan_pavlovich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/24/member4", "ivan_pavlovich"),
       mention("r1:Журавкино/12-1-229/1795/household/24/member4", "ivan_pavlovich"))

# ai: Жена Алексея Андреева, взята из Анаева: 20 лет в ревизии 1762 года. В ревизии 1795-го Алексей
# ai: уже вдов. «Ульяна Артемьева», умершая в 1811 году пятидесяти лет, — другая.
person("juliana_artemievna",
       mention("r1:Журавкино/350-2-1074/1762/household/19/member3", "juliana_artemievna"),
       known=[Known(Death(before=1795))])

person("kirill_pavlovich",
       mention("r1:Журавкино/350-2-1074/1762/household/24/member5", "kirill_pavlovich"),
       mention("r1:Журавкино/12-1-229/1795/household/24/member5", "kirill_pavlovich"))

person("kliment_artemievich",
       mention("r1:Журавкино/350-2-1074/1762/household/22/member11", "kliment_artemievich"),
       mention("r1:Авдалово/627-255-10/1769/marriage/1/groom", "kliment_artemievich"),
       mention("r1:Журавкино/12-1-229/1795/household/22/member4", "kliment_artemievich"))

person("kuzma_nikitich",
       mention("r1:Журавкино/350-2-1074/1762/household/23/member13", "kuzma_nikitich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member20", "kuzma_nikitich"))

person("maksim_vasilevich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/47/member4", "maksim_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/50/member2", "maksim_vasilevich"),
       mention("r1:Журавкино/57-6-52/1805/death/m2/deceased", "maksim_vasilevich"))

person("marfa_ivanovna_3",
       mention("r1:Журавкино/350-2-1074/1762/household/24/member2", "marfa_ivanovna"),
       mention("r1:Журавкино/12-1-229/1795/household/24/member2", "marfa_ivanovna"))

person("marija_fedorovna",
       mention("r1:Журавкино/350-2-1074/1762/household/21/member6", "marija_fedorovna"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member44", "marija_fedorovna"))

person("marina_semenovna",
       mention("r1:Журавкино/350-2-1074/1762/household/20/member3", "marina_semenovna"),
       mention("r1:Журавкино/12-1-229/1795/household/20/member3", "marina_semenovna"))

person("nikita_vasilevich_3",
       mention("r1:Журавкино/350-2-1074/1762/household/47/member5", "nikita_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/50/member3", "nikita_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/14/member1", "nikita_vasilevich"))

person("pavel_sergeevich",
       mention("r1:Журавкино/350-2-1071/1745/household/24/member2", "pavel_sergeevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/24/member1", "pavel_sergeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/24/member1", "pavel_sergeevich"))

person("praskovja_dorofeevna",
       mention("r1:Журавкино/350-2-1074/1762/household/18/member2", "praskovja_dorofeevna"),
       mention("r1:Журавкино/12-1-229/1795/household/18/member2", "praskovja_dorofeevna"))

person("vasilij_fedorovich",
       mention("r1:Журавкино/350-2-1074/1762/household/21/member5", "vasilij_fedorovich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m13/father", "vasilij_fedorovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m16/godfather", "vasilij_fedorovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/m21/godfather", "vasilij_fedorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/21/member4", "vasilij_fedorovich"))

person("zinovij_nikitich",
       mention("r1:Журавкино/350-2-1074/1762/household/23/member12", "zinovij_nikitich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member19", "zinovij_nikitich"))

person("trofim_konstantinovich",
       mention("r1:Журавкино/350-2-1071/1745/household/28/member2", "trofim_konstantinovich"),
       mention("r1:Авдалово/1049-12-4/1754/birth/m4/father", "trofim_konstantinovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/28/member2", "trofim_konstantinovich"),
       mention("r1:Авдалово/627-255-3/1764/birth/m4/father", "trofim_konstantinovich"),
       mention("r1:Журавкино/12-1-229/1795/household/27/member12", "trofim_konstantinovich"))

person("anton_ivanovich",
       mention("r1:Журавкино/350-2-1071/1745/household/25/member2", "anton_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/25/member3", "anton_ivanovich"))

person("efim_mihajlovich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/30/member2", "efim_mihajlovich"),
       mention("r1:Авдалово/627-255-2/1760/death/m1/deceased", "efim_mihajlovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/30/member3", "efim_mihajlovich"))

person("elena_vladimirovna",
       mention("r1:Журавкино/350-2-1074/1762/household/30/member2", "elena_vladimirovna"),
       mention("r1:Авдалово/627-255-15/1773/death/f2/deceased", "elena_vladimirovna"))

person("emeljan_dmitrievich",
       mention("r1:Журавкино/350-2-1074/1762/household/29/member4", "emeljan_dmitrievich"),
       mention("r1:Журавкино/12-1-229/1795/household/28/member3", "emeljan_dmitrievich"))

person("ermil_grigorevich",
       mention("r1:Журавкино/350-2-1074/1762/household/27/member4", "ermil_grigorevich"),
       mention("r1:Авдалово/627-255-15/1773/birth/m2/father", "ermil_grigorevich"),
       mention("r1:Журавкино/12-1-229/1795/household/26/member2", "ermil_grigorevich"))

person("fedot_efimovich",
       mention("r1:Журавкино/350-2-1074/1762/household/30/member7", "fedot_efimovich"),
       mention("r1:Авдалово/627-298-17/1784/birth/f15/relative1", "fedot_efimovich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m10/godfather", "fedot_efimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/30/member2", "fedot_efimovich"),
       mention("r1:Журавкино/57-6-63/1806/death/m6/deceased", "fedot_efimovich"))

person("feodosija_kuzminichna",
       mention("r1:Журавкино/350-2-1074/1762/household/26/member5", "feodosija_kuzminichna"),
       mention("r1:Авдалово/627-255-18/1774/marriage/3/bride", "feodosija_kuzminichna"))

person("feodosija_kuzminichna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/36/member5", "feodosija_kuzminichna"),
       mention("r1:Журавкино/12-1-229/1795/household/38/member1", "feodosija_kuzminichna"))

person("filipp_kuzmich",
       mention("r1:Журавкино/350-2-1074/1762/household/26/member4", "filipp_kuzmich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m4/godfather", "filipp_kuzmich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m21/godfather", "filipp_kuzmich"))

person("grigorij_petrovich_3",
       mention("r1:Журавкино/350-2-1071/1745/household/27/member2", "grigorij_petrovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/27/member2", "grigorij_petrovich"))

person("ivan_efimovich_6",
       mention("r1:Журавкино/350-2-1071/1745/household/25/member1", "ivan_efimovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/25/member1", "ivan_efimovich"))

person("ivan_grigorevich",
       mention("r1:Журавкино/350-2-1071/1745/household/38/member5", "ivan_grigorevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/38/member9", "ivan_grigorevich"))

person("ivan_grigorevich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/27/member6", "ivan_grigorevich"),
       mention("r1:Журавкино/12-1-229/1795/household/26/member3", "ivan_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member1", "ivan_grigorevich"))

person("ivan_grigorevich_3",
       mention("r1:Журавкино/350-2-1071/1745/household/38/member6", "ivan_grigorevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/38/member10", "ivan_grigorevich"))

person("konstantin_pavlovich",
       mention("r1:Журавкино/350-2-1071/1745/household/28/member1", "konstantin_pavlovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/28/member1", "konstantin_pavlovich"),
       implied("r1:Журавкино/12-1-229/1795/household/27", "head", "semen_konstantinovich"))

person("marfa_perfilova",
       mention("r1:Журавкино/350-2-1074/1762/household/30/member5", "marfa_perfilevna"),
       mention("r1:Журавкино/12-1-229/1795/household/30/member1", "marfa_perfilovna"),
       reject=[Reject(Name(patronymic="Перфиловна"))])

person("matrona_sergeevna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/29/member2", "matrona_sergeevna"),
       mention("r1:Журавкино/12-1-229/1795/household/28/member2", "matrona_sergeevna"))

person("petr_grigorevich_3",
       mention("r1:Журавкино/350-2-1074/1762/household/27/member8", "petr_grigorevich"),
       mention("r1:Журавкино/12-1-229/1795/household/26/member5", "petr_grigorevich"))

person("petr_vasilevich",
       mention("r1:Журавкино/350-2-1071/1745/household/27/member1", "petr_vasilevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/27/member1", "petr_vasilevich"))

person("praskovja_iakimovna",
       mention("r1:Авдалово/627-298-17/1784/birth/f15/godmother", "praskovja_iakimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/30/member3", "praskovja_iakimovna"))

person("praskovja_andreevna_3",
       mention("r1:Журавкино/350-2-1074/1762/household/27/member3", "praskovja_andreevna"),
       mention("r1:Журавкино/12-1-229/1795/household/26/member1", "praskovja_andreevna"))

person("praskovja_grigorevna",
       mention("r1:Журавкино/57-6-90/1816/birth/f16/child", "praskovja_grigorevna"),
       mention("r1:Журавкино/57-1-395/1817/death/f3/deceased", "praskovja_grigorevna"))

person("praskovja_konstantinovna",
       mention("r1:Журавкино/350-2-1074/1762/household/28/member8", "praskovja_konstantinovna"),
       mention("r1:Журавкино/12-1-229/1795/household/27/member3", "praskovja_konstantinovna"))

person("stepanida_dmitrievna",
       mention("r1:Журавкино/350-2-1074/1762/household/27/member11", "stepanida_dmitrievna"),
       mention("r1:Журавкино/12-1-229/1795/household/26/member6", "stepanida_dmitrievna"),
       fixed=[Birth(place="Крюковка")])

person("grigorij_ivanovich_10",
       mention("r1:Журавкино/57-6-90/1816/birth/f16/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/death/f3/relative1", "grigorij_ivanovich"))

person("avraam_zaharovich",
       mention("r1:Журавкино/350-2-1074/1762/household/37/member3", "avraam_zaharovich"),
       mention("r1:Журавкино/12-1-229/1795/household/40/member2", "avraam_zaharovich"),
       mention("r1:Журавкино/57-6-134/1830/death/m6/deceased", "avraam_zaharovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/65/member1", "avraam_zaharovich"))

person("agafja_artemievna",
       mention("r1:Журавкино/350-2-1074/1762/household/36/member9", "agafja_artemievna"),
       mention("r1:Журавкино/12-1-229/1795/household/37/member2", "agafja_artemievna"))

person("akilina_avraamovna",
       mention("r1:Журавкино/12-1-229/1795/household/40/member7", "akilina_avraamovna"),
       mention("r1:Журавкино/57-6-79а/1812/death/f4/deceased", "akilina_avraamovna"))

person("aleksej_makarovich",
       mention("r1:Журавкино/350-2-1071/1745/household/39/member1", "aleksej_makarovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/39/member1", "aleksej_makarovich"))

person("antip_konstantinovich",
       mention("r1:Журавкино/350-2-1071/1745/household/33/member2", "antip_konstantinovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/33/member2", "antip_konstantinovich"))

person("dorofej_maksimovich",
       mention("r1:Журавкино/350-2-1074/1762/household/35/member4", "dorofej_maksimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member2", "dorofej_maksimovich"))

person("elena_mihajlovna",
       mention("r1:Журавкино/350-2-1074/1762/household/60/member2", "elena_mihajlovna"),
       mention("r1:Журавкино/12-1-229/1795/household/58/member1", "elena_mihajlovna"))

person("fekla_fedotovna",
       mention("r1:Журавкино/350-2-1074/1762/household/35/member10", "fekla_fedotovna"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member7", "fekla_fedotovna"),
       fixed=[Residence("Журавкино")])

person("gordej_vladimirovich",
       mention("r1:Журавкино/350-2-1071/1745/household/34/member1", "gordej_vladimirovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/34/member1", "grigorij_vladimirovich"),
       mention("r1:Журавкино/12-1-229/1795/household/35/member1", "gordej_vladimirovich"),
       name=Name(given="Гордей", aliases=["Григорий"]))

person("grigorij_jakovlevich",
       mention("r1:Журавкино/350-2-1074/1762/household/60/member3", "grigorij_jakovlevich"),
       mention("r1:Авдалово/627-255-24/1778/birth/f7/father", "grigorij_jakovlevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/f15/father", "grigorij_jakovlevich"),
       mention("r1:Журавкино/12-1-229/1795/household/58/member2", "grigorij_jakovlevich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m9/godfather", "grigorij_jakovlevich"))

person("iov_grigorevich",
       mention("r1:Журавкино/350-2-1074/1762/household/38/member11", "iov_grigorevich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m2/deceased", "iov_grigorevich"))

person("irina_ivanovna_6",
       mention("r1:Журавкино/350-2-1074/1762/household/35/member9", "irina_ivanovna"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member4", "irina_ivanovna"))

person("ivan_zaharovich",
       mention("r1:Журавкино/350-2-1074/1762/household/37/member2", "ivan_zaharovich"),
       mention("r1:Журавкино/12-1-229/1795/household/40/member1", "ivan_zaharovich"))

person("jakov_savelievich",
       mention("r1:Журавкино/350-2-1074/1762/household/60/member1", "jakov_savelevich"),
       mention("r1:Авдалово/627-255-3/1764/birth/f6/father", "jakov_savelevich"))

person("konstantin_ivanovich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/33/member1", "konstantin_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/33/member1", "konstantin_ivanovich"))

person("kuzma_antipovich",
       mention("r1:Журавкино/350-2-1074/1762/household/33/member6", "kuzma_antipovich"),
       mention("r1:Журавкино/12-1-229/1795/household/34/member2", "kuzma"))

person("leontij_julianovich",
       mention("r1:Журавкино/350-2-1071/1745/household/32/member1", "leontij_julianovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/32/member1", "leontij_julianovich"))

# ai: Родилась около 1732–1733 года: 30 лет в ревизии 1762-го и 49 в ревизии 1782-го. «72» года в
# ai: записи о смерти 1782 года (женская № 2) — преувеличение.
person("marfa_lazarevna",
       mention("r1:Журавкино/350-2-1074/1762/household/40/member2", "marfa_lazarevna"),
       mention("r1:Авдалово/627-298-12/1782/death/f2/deceased", "marfa_lazarevna"),
       mention("r1:Журавкино/12-1-229/1795/household/44/member2", "marfa_lazarevna"))

person("matrona_pavlovna",
       mention("r1:Журавкино/350-2-1074/1762/household/38/member5", "matrona_pavlovna"),
       mention("r1:Журавкино/12-1-229/1795/household/41/member2", "matrona_pavlovna"))

person("moisej_ilich",
       mention("r1:Журавкино/350-2-1071/1745/household/38/member4", "moisej_ilich"),
       mention("r1:Журавкино/350-2-1074/1762/household/38/member4", "moisej_ilich"),
       mention("r1:Журавкино/12-1-229/1795/household/41/member1", "moisej_ilich"))

person("nikifor_kelgaevich",
       mention("r1:Журавкино/350-2-1071/1745/household/40/member2", "nikifor_kelgaevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/40/member1", "nikifor_kelgaevich"),
       mention("r1:Журавкино/12-1-229/1795/household/44/member1", "nikifor_kelgaevich"))

# ai: В ревизии 1834 года ошибочно «Николаевич»; в 1762, 1795 и 1829 годах — «Никонович».
person("savelij_nikonovich",
       mention("r1:Журавкино/350-2-1074/1762/household/36/member10", "savelij_nikonovich"),
       mention("r1:Журавкино/12-1-229/1795/household/37/member3", "savelij_nikonovich"),
       mention("r1:Журавкино/57-6-131/1829/death/m6/deceased", "savelij_nikonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/33/member1", "savelij_nikolaevich"),
       reject=[Reject(Name(patronymic="Николаевич"))])

person("stepan_alekseevich_2",
       mention("r1:Журавкино/350-2-1074/1762/household/39/member2", "stepan_alekseevich"),
       mention("r1:Журавкино/12-1-229/1795/household/43/member1", "stepan_alekseevich"))

person("stepan_tihonovich",
       mention("r1:Журавкино/350-2-1074/1762/household/31/member3", "stepan_tihonovich"),
       mention("r1:Журавкино/12-1-229/1795/household/32/member2", "stepan_tihonovich"))

person("stepanida_vasilevna",
       mention("r1:Журавкино/350-2-1074/1762/household/33/member4", "stepanida_vasilevna"),
       mention("r1:Журавкино/12-1-229/1795/household/34/member1", "stepanida_vasilevna"))

person("tatjana_nikonovna",
       mention("r1:Журавкино/350-2-1074/1762/household/36/member11", "tatjana_nikonovna"),
       mention("r1:Журавкино/12-1-229/1795/household/37/member5", "tatjana_nikonovna"))

person("tihon_pavlovich",
       mention("r1:Журавкино/350-2-1071/1745/household/31/member1", "tihon_pavlovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/31/member1", "tihon_pavlovich"),
       mention("r1:Журавкино/12-1-229/1795/household/32/member1", "tihon_pavlovich"))

person("zahar_pavlovich",
       mention("r1:Журавкино/350-2-1071/1745/household/37/member1", "zahar_pavlovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/37/member1", "zahar_pavlovich"),
       implied("r1:Журавкино/12-1-229/1795/household/40", "head", "ivan_zaharovich"))

person("agafja_gavriilovna_3",
       mention("r1:Журавкино/350-2-1074/1762/household/47/member7", "agafja_gavriilovna"),
       mention("r1:Журавкино/12-1-229/1795/household/51/member2", "agafja_gavriilovna"))

person("agafja_mihajlovna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/44/member7", "agafja_mihajlovna"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member4", "agafja_mihajlovna"))

person("agrippina_filippovna",
       mention("r1:Журавкино/57-6-65/1808/birth/f7/child", "agrippina_filippovna"),
       mention("r1:Журавкино/57-6-68/1809/death/f14~окт/deceased", "agrippina_filippovna"))

person("akilina_mihajlovna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/43/member4", "akilina_mihajlovna"),
       mention("r1:Журавкино/12-1-229/1795/household/47/member2", "akilina_mihajlovna"))

person("andrej_vasilevich_3",
       mention("r1:Журавкино/57-1-394/1815/birth/m16/child", "andrej_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member5", "andrej_vasilevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m25/father", "andrej_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/27/member2", "andrej_vasilevich"))

person("andrej_vasilevich_4",
       mention("r1:Журавкино/57-1-391/1810/birth/m16/child", "andrej_vasilevich"),
       mention("r1:Журавкино/57-6-76/1811/death/m3/deceased", "andrej_vasilevich"))

person("andrej_vasilevich_5",
       mention("r1:Журавкино/350-2-1074/1762/household/47/member3", "andrej_vasilevich"),
       mention("r1:Журавкино/12-1-229/1795/household/51/member1", "andrej_vasilevich"))

person("anton_ignatievich",
       mention("r1:Журавкино/350-2-1074/1762/household/50/member4", "anton_ignatievich"),
       mention("r1:Журавкино/12-1-229/1795/household/53/member2", "anton"))

person("avraam_egorovich",
       mention("r1:Авдалово/627-255-2/1760/birth/m2/child", "avraam_egorovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/43/member6", "avraam_egorovich"))

person("boris_matveevich",
       mention("r1:Журавкино/350-2-1070/1723/household/8/member1", "boris_matveevich"),
       mention("r1:Журавкино/350-2-1071/1745/household/45/member1", "boris_matveevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/45/member1", "boris_matveevich"))

person("egor_maksimovich",
       mention("r1:Журавкино/350-2-1071/1745/household/43/member2", "egor_maksimovich"),
       mention("r1:Авдалово/627-255-2/1760/birth/m2/father", "egor_maksimovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/43/member3", "egor_maksimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/47/member1", "egor_maksimovich"),
       name=Name(given="Георгий", aliases=["Егор"]))

person("ekaterina_denisovna",
       mention("r1:Журавкино/350-2-1074/1762/household/56/member2", "ekaterina_denisovna"),
       mention("r1:Журавкино/12-1-229/1795/household/54/member2", "ekaterina_denisovna"))

person("ekaterina_nikiforovna",
       mention("r1:Журавкино/350-2-1074/1762/household/40/member3", "ekaterina_nikiforovna"),
       mention("r1:Журавкино/12-1-229/1795/household/9/member2", "ekaterina_nikiforovna"))

person("evdokija_maksimovna_2",
       mention("r1:Журавкино/12-1-229/1795/household/50/member7", "evdokija_maksimovna"))

person("feodora_maksimovna",
       mention("r1:Журавкино/350-2-1074/1762/household/44/member8", "feodora_maksimovna"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member19", "feodora_maksimovna"),
       mention("r1:Журавкино/57-1-393/1814/death/f2/deceased", "feodora_maksimovna"))

# ai: В записи о рождении 1803 года (мужская № 6) отчество «Петрович», вероятно ошибка.
person("filipp_ignatievich",
       mention("r1:Журавкино/350-2-1074/1762/household/50/member5", "filipp_ignatievich"),
       mention("r1:Журавкино/12-1-229/1795/household/53/member3", "filipp"),
       mention("r1:Журавкино/57-6-45/1803/birth/m6/father", "filipp_petrovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/f7/father", "filipp_ignatievich"),
       mention("r1:Журавкино/57-6-68/1809/death/f14~окт/relative1", "filipp_ignatievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member1", "filipp_ignatievich"),
       implied("r1:Журавкино/12-1-1767/1850/household/54", "head", "iakim_filippovich"),
       reject=[Reject(Name(patronymic="Петрович"))])

person("grigorij_semenovich",
       mention("r1:Журавкино/57-6-118/1826/birth/m3/child", "grigorij_semenovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m11/deceased", "grigorij_semenovich"))

person("kondratij_makarovich",
       mention("r1:Журавкино/350-2-1071/1745/household/44/member1", "kondratij_makarovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/44/member1", "kondratij_makarovich"),
       implied("r1:Журавкино/12-1-229/1795/household/48", "head", "leontij_kondratevich"))

person("ignatij_savelievich",
       mention("r1:Журавкино/350-2-1071/1745/household/50/member2", "ignatij_savelevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/50/member2", "ignatij_savelevich"))

person("iosif_egorovich",
       mention("r1:Журавкино/350-2-1074/1762/household/43/member5", "iosif_egorovich"),
       mention("r1:Авдалово/281-1-31/1793/birth/m10/father", "iosif_egorovich"),
       mention("r1:Журавкино/12-1-229/1795/household/47/member3", "iosif_egorovich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m9/father", "iosif_egorovich"),
       mention("r1:Журавкино/1049-10-90/1800/death/m1/deceased", "iosif_egorovich"),
       implied("r1:Журавкино/12-1-1385/1834/household/55", "head", "platon_iosifovich"))

person("ivan_petrovich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/48/member2", "ivan_petrovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/48/member2", "ivan_petrovich"),
       mention("r1:Журавкино/12-1-229/1795/household/52/member1", "ivan_petrovich"))

person("ivan_petrovich_3",
       mention("r1:Журавкино/57-6-118/1826/marriage/6/groom", "ivan_petrovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m35/relative1", "ivan_petrovich"))

person("karp_gavriilovich",
       mention("r1:Журавкино/350-2-1074/1762/household/56/member3", "karp_gavriilovich"),
       mention("r1:Журавкино/12-1-229/1795/household/54/member3", "karp_gavriilovich"))

person("kirill_semenovich",
       mention("r1:Журавкино/57-6-134/1830/birth/m14/child", "kirill_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member16", "kirill_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/97/member9", "kirill_semenovich"),
       reject=[Reject(Birth(Date(1830, 3, 19)))])

person("lukjan_ivanovich",
       mention("r1:Журавкино/350-2-1074/1762/household/48/member4", "lukjan_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/52/member3", "lukjan_ivanovich"))

person("maksim_ivanovich_3",
       mention("r1:Журавкино/350-2-1071/1745/household/43/member1", "maksim_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/43/member1", "maksim_ivanovich"))

person("marija_vasilevna",
       mention("r1:Журавкино/350-2-1074/1762/household/46/member2", "marija_vasilevna"),
       mention("r1:Журавкино/12-1-229/1795/household/49/member2", "marija_vasilevna"))

person("petr_borisovich",
       mention("r1:Журавкино/350-2-1070/1723/household/26/member1", "petr_borisovich"),
       mention("r1:Журавкино/350-2-1071/1745/household/48/member1", "petr_borisovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/48/member1", "petr_borisovich"))

person("petr_fedorovich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/51/member1", "petr_fedorovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/51/member1", "petr_fedorovich"))

person("savelij_dementievich",
       mention("r1:Журавкино/350-2-1071/1745/household/50/member1", "savelij_dementievich"),
       mention("r1:Журавкино/350-2-1074/1762/household/50/member1", "savelij_dementievich"))

person("semen_ivanovich_5",
       mention("r1:Журавкино/350-2-1071/1745/household/46/member1", "semen_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/46/member1", "semen_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/49/member1", "semen_ivanovich"))

person("semen_sergeevich",
       mention("r1:Журавкино/350-2-1071/1745/household/41/member2", "semen_sergeevich"),
       mention("r1:Журавкино/350-2-1074/1762/household/41/member2", "semen_sergeevich"))

person("sila_petrovich",
       mention("r1:Журавкино/350-2-1071/1745/household/51/member2", "sila_petrovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/51/member3", "sila_petrovich"))

person("stepanida_mihajlovna",
       mention("r1:Журавкино/350-2-1074/1762/household/48/member3", "stepanida_mihajlovna"),
       mention("r1:Журавкино/12-1-229/1795/household/52/member2", "stepanida_mihajlovna"))

person("terentij_ivanovich_2",
       mention("r1:Журавкино/350-2-1071/1745/household/42/member1", "terentij_ivanovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/42/member1", "terentij_ivanovich"))

person("vasilij_feofilaktovich",
       mention("r1:Журавкино/350-2-1071/1745/household/47/member1", "vasilij_feofilaktovich"),
       mention("r1:Журавкино/350-2-1074/1762/household/47/member1", "vasilij_feofilaktovich"))

person("vasilij_kondratevich",
       mention("r1:Журавкино/350-2-1074/1762/household/44/member5", "vasilij_kondratevich"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member3", "vasilij_kondratevich"),
       mention("r1:Зарубкино/57-1-394/1815/marriage/3/witness5", "vasilij_kondratevich"),
       mention("r1:Журавкино/57-6-96/1818/death/m3/deceased", "vasilij_kondratevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/15/member1", "vasilij_kondratevich"))

person("vassa_semenovna_2",
       mention("r1:Журавкино/57-6-134/1830/birth/f27/child", "vassa_semenovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/32/member7", "vassa_semenovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/35/member7", "vassa_semenovna"))

person("agrippina_mihajlovna",
       mention("r1:Журавкино/350-2-1074/1762/household/58/member2", "agafja_mihajlovna"),
       mention("r1:Авдалово/627-298-17/1784/death/f1/deceased", "agrippina_alekseevna"),
       mention("r1:Журавкино/12-1-229/1795/household/56/member2", "agrippina_mihajlovna"),
       name=Name(patronymic="Михайловна", aliases=["Агафья", "Алексеевна"]))

person("fevronija_grigorevna",
       mention("r1:Журавкино/12-1-229/1795/household/58/member7", "fevronija_grigorevna"),
       mention("r1:Журавкино/1049-10-90/1800/birth/f2/godmother", "fevronija_grigorevna"))

person("irina_grigorevna",
       mention("r1:Авдалово/627-255-24/1778/birth/f7/child", "irina_grigorevna"),
       mention("r1:Журавкино/12-1-229/1795/household/58/member6", "irina_grigorevna"),
       mention("r1:Журавкино/1049-10-90/1800/marriage/2/bride", "irina_grigorevna"),
       mention("r1:Журавкино/57-6-45/1803/birth/f2/godmother", "irina_grigorevna"),
       mention("r1:Журавкино/57-6-168/1836/death/f7/deceased", "irina_grigorevna"))

person("ivan_martinovich",
       mention("r1:Авдалово/627-255-10/1769/birth/m3/child", "ivan_martinovich"),
       mention("r1:Журавкино/12-1-229/1795/household/56/member4", "ivan_mironovich"),
       name=Name(aliases=["Миронович"]))

person("matrona_afanasievna",
       mention("r1:Журавкино/350-2-1074/1762/household/62/member2", "matrona_afanasievna"),
       mention("r1:Журавкино/12-1-229/1795/household/60/member2", "matrona_afanasievna"))

person("martin_konstantinovich",
       mention("r1:Журавкино/350-2-1074/1762/household/58/member1", "martin_konstantinovich"),
       mention("r1:Авдалово/627-255-10/1769/birth/m3/father", "martin_konstantinovich"),
       mention("r1:Авдалово/627-298-17/1784/death/f1/relative1", "martin_konstantinovich"),
       mention("r1:Журавкино/12-1-229/1795/household/56/member1", "miron_konstantinovich"),
       name=Name(aliases=["Мирон"]))

person("praskovja_sergeevna_2",
       mention("r1:Журавкино/350-2-1074/1762/household/59/member2", "praskovja_sergeevna"),
       mention("r1:Журавкино/12-1-229/1795/household/57/member2", "praskovja_sergeevna"))

person("sergej_kuzmich",
       mention("r1:Журавкино/350-2-1074/1762/household/62/member1", "sergej_kuzmich"),
       mention("r1:Журавкино/12-1-229/1795/household/60/member1", "sergej_kuzmich"))

person("vasilij_maksimovich",
       mention("r1:Журавкино/350-2-1074/1762/household/59/member1", "vasilij_maksimovich"),
       mention("r1:Журавкино/12-1-229/1795/household/57/member1", "vasilij_maksimovich"))

person("baika_emeljanovich",
       mention("r1:Журавкино/350-2-1070/1719/household/2/member2", "baika_emeljanovich"),
       mention("r1:Журавкино/350-2-1070/1723/household/12/member1", "baika_emeljanovich"))

person("kelgaj_melentievich",
       mention("r1:Журавкино/350-2-1070/1723/household/3/member1", "kelgaj_meletievich"),
       mention("r1:Журавкино/350-2-1071/1745/household/40/member1", "kelgaj_meletievich"),
       name=Name(aliases=["Леонтиевич"]))

person("akilina_jakovlevna_2",
       mention("r1:Журавкино/57-6-131/1829/birth/f42/godmother", "akilina_jakovlevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f23/godmother", "akilina_jakovlevna"))

person("darja_fedotovna",
       mention("r1:Журавкино/12-1-229/1795/household/36/member9", "darja_fedotovna"),
       mention("r1:Журавкино/57-6-36/1801/marriage/6/bride", "darja_fedotovna"),
       mention("r1:Журавкино/57-1-389а/1804/birth/f6/godmother", "darja_fedotovna"),
       mention("r1:Журавкино/57-6-65/1808/birth/f18~дек/godmother", "darja_fedotovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member3", "darja"))

person("irina_ivanovna",
       mention("r1:Журавкино/57-1-402/1831/birth/f23/godmother", "irina_ivanovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f6/godmother", "irina_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m10/godmother", "irina_ivanovna"))

person("ivan_ivanovich_8",
       mention("r1:Журавкино/57-1-402/1831/birth/f23/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f6/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m10/godfather", "ivan_ivanovich"))

person("agafja_gavriilovna",
       mention("r1:Журавкино/57-6-153/1833/birth/m12/godmother", "agafja_gavriilovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m22/godmother", "agafja_gavriilovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m28/godmother", "agafja_gavriilovna"))

person("agafja_moiseevna",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member13", "agafja_moiseevna"),
       mention("r1:Журавкино/12-1-229/1795/household/26/member21", "agafja_moiseevna"),
       mention("r1:Журавкино/57-1-400/1828/death/f14/deceased", "agafja_moiseevna"))

person("agafja_moiseevna_2",
       mention("r1:Журавкино/57-6-90/1816/birth/f3/child", "agafja_moiseevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m30/godmother", "agafja_moiseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member5", "agafja_moiseevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f20/godmother", "agafja_moiseevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m37/godmother", "agafja_moiseevna"))

person("agafja_ilinichna",
       mention("r1:Журавкино/57-6-148/1832/birth/f18/godmother", "agafja_ilinichna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f24/godmother", "agafja_ilinichna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f41/godmother", "agafja_ilinichna"))

person("anastasija_ivanovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f12/godmother", "anastasija_ivanovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m27/godmother", "anastasija_ivanovna"))

person("praskovja_ivanovna_7",
       mention("r1:Журавкино/57-6-148/1832/birth/f5/godmother", "praskovja_ivanovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m4/godmother", "praskovja_ivanovna"))

person("elena_longinovna",
       mention("r1:Журавкино/57-6-168/1836/birth/f13/child", "elena_longinovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/72/member11", "elena_longinovna"))

person("isaakij_vasilevich",
       mention("r1:Журавкино/57-1-404/1835/birth/m7/child", "isaakij_vasilevich"),
       mention("r1:Журавкино/57-6-168/1836/death/m6/deceased", "isaakij_vasilevich"))

person("porfirij_rodionovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m43/child", "porfirij_rodionovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/3/member5", "parfen_rodionovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m9/deceased", "porfirij_rodionovich"),
       name=Name(aliases=["Парфен"]))

person("tatjana_ivanovna_3",
       mention("r1:Журавкино/57-6-124/1827/marriage/3/bride", "tatjana_ivanovna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/3/member4", "tatjana"),
       mention("r1:Журавкино/57-6-168/1836/birth/m1/mother", "tatjana_ivanovna"),
       fixed=[Residence("Журавкино")])

person("anton_egorovich_4",
       mention("r1:Журавкино/57-1-400/1828/birth/m5/child", "anton_egorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member7", "anton_egorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member3", "anton_egorovich"))

person("darja_zaharovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f3/child", "darja_zaharovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/4/member6", "darja_zaharovna"),
       mention("r1:Журавкино/57-6-168/1836/death/f8/deceased", "darja_zaharovna"))

person("fekla_grigorevna",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member7", "fekla_grigorevna"),
       mention("r1:Журавкино/57-6-131/1829/marriage/4/bride", "fekla_grigorevna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/15/member6", "fekla"),
       mention("r1:Журавкино/57-6-168/1836/birth/m12/mother", "fekla_grigorevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m36/godmother", "fekla_grigorevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f11/godmother", "fekla_grigorevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m23/mother", "fekla_grigorevna"),
       mention("r1:Журавкино/57-1-409/1842/birth/f3/mother", "fekla_grigorevna"))

person("jakov_maksimovich_2",
       mention("r1:Журавкино/57-6-168/1836/birth/m11/child", "jakov_maksimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/49/member7", "jakov_maksimovich"),
       reject=[Reject(Birth(Date(1836, 3, 3)))])

# ai: Сын Феоктиста Перфиловича Челамеева и Федосьи Никифоровой, родился 10.02.1836 (мужская № 7),
# ai: умер 23.08.1843 (мужская № 27), «6 лет». Его старшего брата тоже звали Львом: он родился в
# ai: феврале 1834 года.
person("lev_feoktistovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m7/child", "lev_feoktistovich"),
       mention("r1:Журавкино/57-6-245/1843/death/m27/deceased", "lev_feoktistovich_chelameev"))

# ai: Старший из двух Львов, сыновей Феоктиста Перфиловича Челамеева: «2 недели» в ревизии 1834 года (двор 21), 16 лет в
# ai: ревизии 1850 года (двор 22). В 1853 году (№ 9) венчан с Евдокией Михайловной из Каргашина.
person("lev_feoktistovich_chelameev",
       mention("r1:Журавкино/12-1-1385/1834/household/21/member10", "lev_feoktistovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member4", "lev_feoktistovich"))

person("marija_kuzminichna",
       mention("r1:Журавкино/57-1-402/1831/marriage/1/bride", "marija_kuzminichna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f3/mother", "marija_kuzminichna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f35/mother", "marija_kuzminichna"))

person("onisim_lukjanovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m5/child", "onisim_lukjanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/15/member3", "onisim_lukjanovich"))

person("prokopij_ivanovich_2",
       mention("r1:Журавкино/57-1-404/1835/birth/m11/child", "prokopij_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m24/deceased", "prokopij_ivanovich"))

person("dmitrij_antonovich",
       mention("r1:Журавкино/57-6-79а/1812/marriage/7/groom", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m11/father", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m14/relative1", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m4/godfather", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m52/father", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m20/father", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/7/witness2", "dmitrij_antonovich"))

person("iona_alekseevich",
       mention("r1:Журавкино/57-1-404/1835/birth/m28/child", "iona_alekseevich"),
       mention("r1:Журавкино/57-6-168/1836/death/m13/deceased", "iona_alekseevich"))

person("petr_dmitrievich",
       mention("r1:Журавкино/57-1-396/1819/birth/m11/child", "petr_dmitrievich"),
       mention("r1:Журавкино/57-6-100/1820/death/m14/deceased", "petr_dmitrievich"))

person("domna_illarionovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f25/mother", "domna_ilarionovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m23/mother", "domna_lavrentievna"),
       reject=[Reject(Name(patronymic="Лаврентиевна"))])

person("feodosija_matveevna",
       mention("r1:Журавкино/57-1-396/1819/birth/f14/child", "feodosija_matveevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/52/member5", "feodosija_matveevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m29/godmother", "feodosija_matveevna"))

person("iakim_konstantinovich",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/2/member4", "iakim_konstantinovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/2/groom", "iakim_konstantinovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/3/member7", "iakim_konstantinovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m22/father", "iakim_konstantinovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m13/relative1", "iakim_konstantinovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m19/father", "iakim_konstantinovich"))

person("matrona_agafonovna",
       mention("r1:Журавкино/57-1-396/1819/birth/f7/child", "matrona_agafonovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f8/godmother", "matrona_agafonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member3", "matrona_agafonovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f13/godmother", "matrona_agafonovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m40/godmother", "matrona_agafonovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f6/godmother", "matrona_agafonovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m23/godmother", "matrona_agafonovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m36/godmother", "matrona_agafonovna"))

person("ivan_savelievich",
       mention("r1:Журавкино/57-6-168/1836/birth/m24/child", "ivan_savvich"),
       mention("r1:Журавкино/12-1-1767/1850/household/31/member2", "ivan_savelevich"),
       name=Name(patronymic="Савельевич", aliases=["Саввич"]))

person("marija_petrovna",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member10", "marija_petrovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/2/bride", "marija_petrovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m8/godmother", "marija_petrovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/3/member8", "marija"),
       mention("r1:Журавкино/57-1-404/1835/birth/m12/godmother", "marija_petrovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m22/mother", "marija_petrovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f4/godmother", "marija_petrovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m19/mother", "marija_petrovna"))

person("marina_vasilevna",
       mention("r1:Журавкино/57-6-168/1836/birth/m8/godmother", "marina_vasilevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m26/godmother", "marina_vasilevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f26/godmother", "marina_vasilevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m38/godmother", "marina_vasilevna"))

person("nadezhda_petrovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f23/child", "nadezhda_petrovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m30/godmother", "nadezhda_petrovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m5/godmother", "nadezhda_petrovna"))

person("petr_aleksandrovich",
       mention("r1:Журавкино/57-6-52/1805/birth/f10/father", "petr_aleksandrovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/14/member3", "petr_trofimovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/10/member1", "petr_trofimovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m52/godfather", "petr_aleksandrovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/1/member1", "petr_aleksandrovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f14/godfather", "petr_aleksandrovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m9/godfather", "petr_aleksandrovich"),
       name=Name(aliases=["Трофимович"]))

person("savva_perfilovich",
       mention("r1:Журавкино/57-6-153/1833/birth/f25/father", "savva_perfilovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m23/father", "savva_perfilovich"))

person("timofej_andreevich",
       mention("r1:Журавкино/57-6-168/1836/birth/m25/child", "timofej_andreevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/27/member3", "timofej_andreevich"),
       reject=[Reject(Birth(Date(1836, 6, 3)))])

person("agrippina_ivanovna",
       mention("r1:Журавкино/12-1-229/1795/household/24/member19", "agrippina_ivanovna"),
       mention("r1:Журавкино/57-6-36/1801/marriage/7/bride", "agrippina_ivanovna"),
       mention("r1:Журавкино/57-1-391/1810/birth/f6/godmother", "agrippina_ivanovna"))

person("ekaterina_lukjanovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f53/child", "ekaterina_lukjanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/15/member7", "ekaterina_lukjanovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f18/godmother", "ekaterina_lukjanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member8", "ekaterina_lukjanovna"))

person("ekaterina_vasilevna_2",
       mention("r1:Журавкино/57-6-148/1832/marriage/17/bride", "ekaterina_stepanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f28/mother", "ekaterina_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member9", "ekaterina"),
       mention("r1:Журавкино/57-6-168/1836/birth/m30/mother", "ekaterina_vasilevna"),
       reject=[Reject(Name(patronymic="Степановна"))])

person("ivan_markovich",
       mention("r1:Журавкино/57-1-404/1835/birth/m31/child", "ivan_markovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m22/deceased", "ivan_markovich"))

person("matrona_perfilovna",
       mention("r1:Журавкино/57-1-396/1819/birth/f20/child", "matrona_perfilovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/21/member5", "matrona_perfilovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f10/godmother", "matrona_perfilovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m30/godmother", "matrona_perfilovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m31/godmother", "matrona_perfilovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m6/godmother", "matrona_perfilovna"))

person("praskovja_mihajlovna_3",
       mention("r1:Журавкино/57-6-148/1832/birth/m8/mother", "praskovja_mihajlovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member6", "praskovja"),
       mention("r1:Журавкино/57-6-168/1836/birth/f19/godmother", "praskovja_mihajlovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f4/mother", "praskovja_mihajlovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m30/godmother", "praskovja_mihajlovna"))

person("vasilisa_efimovna",
       mention("r1:Журавкино/57-6-134/1830/birth/f31/godmother", "vasilisa_efimovna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member6", "vasilisa"),
       mention("r1:Журавкино/57-6-168/1836/birth/f19/mother", "vasilisa_efimovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m30/mother", "vassa_efimovna"),
       name=Name(aliases=["Васса"]))

# ai: Родилась около 1800 года: 34 года в ревизии 1834-го, венчана в 1815-м. «41» год в ревизии 1850
# ai: года — описка.
person("akilina_egorovna",
       mention("r1:Журавкино/57-1-394/1815/marriage/1/bride", "akilina_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member5", "akilina"),
       mention("r1:Журавкино/57-1-404/1835/birth/m1/mother", "akilina_iosafovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member10", "akilina_egorovna"),
       name=Name(patronymic="Егоровна", aliases=["Евстафиевна", "Иоасафовна", "Иосафовна", "Васильевна"]))

person("efimija_trofimovna",
       mention("r1:Журавкино/57-6-65/1808/birth/f15/child", "efimija_trofimovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m15/godmother", "efimija_trofimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/83/member3", "efimija_trofimovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m37/godmother", "efimija_trofimovna"))

person("kliment_mihajlovich",
       mention("r1:Журавкино/57-1-404/1835/birth/m1/child", "kliment_mihajlovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member9", "kliment_mihajlovich"))

person("mark_mihajlovich",
       mention("r1:Журавкино/57-6-102/1821/birth/m16/child", "markell_mihajlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member10", "markej_mihajlovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member5", "mark_mihajlovich"),
       name=Name(given="Марк", aliases=["Маркелл", "Маркей"]))

person("praskovja_rodionovna",
       mention("r1:Журавкино/57-6-168/1836/birth/f24/child", "praskovja_rodionovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member12", "praskovja_rodionovna"))

person("agrippina_fedorovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f8/child", "agrippina_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member14", "agrippina_fedorovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/72/member14", "agrippina_fedorovna"))

person("darja_adrianovna",
       mention("r1:Журавкино/57-6-79а/1812/marriage/7/bride", "darja_adrianovna"),
       mention("r1:Журавкино/57-1-396/1819/death/f12/deceased", "darja_adrianovna"))

person("glikerija_matveevna",
       mention("r1:Журавкино/57-1-404/1835/marriage/9/bride", "glikerija_matveevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f27/godmother", "glikerija_matveevna"))

person("ivan_lukjanovich",
       mention("r1:Журавкино/12-1-1378/1834/household/12/member1", "ivan_lukjanovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/6/witness2", "ivan_lukjanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f15/godfather", "ivan_lukjanovich"))

person("mihail_gerasimovich",
       mention("r1:Журавкино/12-1-1378/1834/household/6б/member2", "mihail_gerasimovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/6/groom", "mihail_gerasimovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f46/father", "mihail_gerasimovich"))

person("mihail_jakovlevich",
       mention("r1:Журавкино/57-6-68/1809/birth/m16/child", "mihail_jakovlevich"),
       mention("r1:Журавкино/57-6-153/1833/death/m19/deceased", "mihail_jakovlevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/81/member5", "mihail_jakovlevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/34/member9", "mihail"))

person("olga_ivanovna",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/4/member5", "olga"),
       mention("r1:Журавкино/57-6-153/1833/birth/m15/mother", "olga_ivanovna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member4", "olga"),
       mention("r1:Журавкино/57-6-168/1836/birth/m38/mother", "olga_ivanovna"))

person("sevastjan_ivanovich",
       mention("r1:Журавкино/12-1-1378/1834/household/3а/member3", "sevastjan_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/3/witness2", "sevastjan_ivanovich"),
       fixed=[Residence("Авдалово")])

person("darja_ilarionovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f4/child", "darja_ilarionovna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member12", "darja_ilarionovna"),
       mention("r1:Журавкино/57-6-168/1836/death/f11/deceased", "darja_ilarionovna"))

person("elizar_filippovich",
       mention("r1:Журавкино/57-1-404/1835/birth/m13/child", "elizar_filippovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m3/deceased", "elizar_filippovich"))

person("fedor_savelievich",
       mention("r1:Журавкино/57-6-124/1827/birth/m28/godfather", "fedor_savelevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m32/father", "fedor_vasilevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m18/father", "fedor_savelevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f17/godfather", "fedor_savelevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/33/member3", "fedor_savelevich"),
       implied("r1:Журавкино/12-1-1767/1850/household/36", "head", "petr_fedorovich"),
       name=Name(aliases=["Васильевич"]))

person("ilja_fedorovich",
       mention("r1:Журавкино/57-6-148/1832/birth/m18/child", "ilja_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/33/member5", "ilja_fedorovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m11/deceased", "ilja_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/36/member2", "ilja_fedorovich"))

person("marija_vasilevna_2",
       mention("r1:Журавкино/57-6-148/1832/birth/m18/mother", "marija_vasilevna"),
       mention("r1:Журавкино/57-6-168/1836/death/m11/relative1", "marija_vasilevna"))

person("mark_egorovich",
       mention("r1:Журавкино/57-6-168/1836/death/m18/relative1", "mark_egorovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m23/relative1", "mark_egorovich"))

person("matrona_semenovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f51/child", "matrona_semenovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/10/member5", "matrona_semenovna"),
       mention("r1:Журавкино/57-6-168/1836/death/f12/deceased", "matrona_semenovna"))

person("stepan_iakimovich",
       mention("r1:Журавкино/12-1-229/1795/household/11/member9", "stepan_iakimovich"),
       mention("r1:Журавкино/1049-10-90/1800/marriage/2/groom", "stepan_iakimovich"))

person("terentij_vasilevich_2",
       mention("r1:Журавкино/57-6-118/1826/birth/m33/child", "terentij_vasilevich"),
       mention("r1:Журавкино/57-6-124/1827/death/m12/deceased", "terentij_vasilevich"))

person("varvara_egorovna",
       mention("r1:Журавкино/57-6-100/1820/birth/f9/godmother", "varvara_egorovna"),
       mention("r1:Журавкино/57-6-168/1836/death/f1/deceased", "varvara_egorovna"))

person("vasilij_vasilevich_3",
       mention("r1:Журавкино/57-6-118/1826/birth/m33/father", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-6-124/1827/death/m12/relative1", "vasilij_vasilevich"))

person("agafja_prohorovna",
       mention("r1:Журавкино/57-6-96/1818/birth/f14/child", "agafja_prohorovna"),
       mention("r1:Журавкино/57-6-100/1820/death/f16/deceased", "agafja_prohorovna"))

person("anastasija_gavriilovna",
       mention("r1:Журавкино/57-6-134/1830/birth/f41/child", "anastasija"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member10", "anastasija_gavriilovna"))

person("andrej_zinovevich",
       mention("r1:Журавкино/57-6-52/1805/birth/m14/child", "andrej_zinovevich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/9/witness2", "andrej_zinovevich"))

person("anna_trofimovna",
       mention("r1:Журавкино/57-6-63/1806/birth/f3/child", "anna_trofimovna"),
       mention("r1:Журавкино/57-6-65/1808/death/f8/deceased", "anna_trofimovna"))

person("dmitrij_semenovich_2",
       mention("r1:Журавкино/12-1-229/1795/household/9/member5", "dmitrij_borisovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/f6/father", "dmitrij_semenovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/f3/father", "dmitrij_semenovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f8/father", "dmitrij_semenovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m22/godfather", "dmitrij_semenovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m20/father", "dmitrij_semenovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m11/relative1", "dmitrij_semenovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/f6/father", "dmitrij_semenovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m17/father", "dmitrij_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/92/member1", "dmitrij_borisovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/106/member1", "dmitrij_semenovich"),
       name=Name(aliases=["Борисович"]))

person("domna_nikiforovna",
       mention("r1:Журавкино/12-1-229/1795/household/23/member12", "domna_nikiforovna"),
       mention("r1:Журавкино/57-6-52/1805/birth/f18/godmother", "domna_nikiforovna"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f2/godmother", "domna_nikiforovna"),
       mention("r1:Анаево/57-6-63а/1807/marriage/5/bride", "domnika_nikiforovna"),
       name=Name(aliases=["Домника"]))

person("ekaterina_antonovna",
       mention("r1:Журавкино/12-1-229/1795/household/2/member31", "ekaterina_antonovna"),
       mention("r1:Журавкино/57-6-52/1805/birth/f8/godmother", "ekaterina_antonovna"),
       mention("r1:Журавкино/57-1-395/1817/death/f9/deceased", "ekaterina_antonovna"))

person("ignatij_klimentovich",
       mention("r1:Журавкино/12-1-229/1795/household/22/member10", "ignatij_klimentovich"),
       mention("r1:Журавкино/57-1-389а/1804/marriage/1/groom", "ignatij_klimentovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f3/father", "ignatij_klimentovich"))

person("ivan_jakovlevich_3",
       mention("r1:Журавкино/57-6-52/1805/birth/m10/child", "ivan_jakovlevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/12/member7", "ivan_jakovlevich"))

person("ivan_pavlovich_3",
       mention("r1:Журавкино/57-6-52/1805/birth/m11/child", "ivan_pavlovich"),
       mention("r1:Журавкино/57-1-391/1810/death/m8/deceased", "ivan_pavlovich"))

person("ivan_pavlovich_4",
       mention("r1:Журавкино/57-6-52/1805/death/m5/deceased", "ivan_pavlovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/5/member3", "ivan_pavlovich"))

person("ivan_prohorovich",
       mention("r1:Журавкино/57-6-68/1809/birth/m8/child", "ivan_prohorovich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/9/member6", "ivan_prohorovich"),
       mention("r1:Журавкино/57-1-393/1814/death/m9/deceased", "ivan_prohorovich"))

person("kallinik_egorovich",
       mention("r1:Журавкино/57-6-52/1805/birth/m4/child", "kallinik_egorovich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m7/deceased", "kallinik_egorovich"),
       mention("r1:Журавкино/57-6-498/1866/marriage/17/witness4", "kallinik_egorovich"))

person("ljubov_ivanovna",
       mention("r1:Журавкино/57-6-52/1805/birth/f14/child", "ljubov_ivanovna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f13/godmother", "ljubov_ivanovna"))

person("longin_egorovich",
       mention("r1:Авдалово/3-1-14;part-1/1745/household/4/member2", "longin_egorovich"),
       mention("r1:Авдалово/281-1-31/1793/death/f5/relative1", "longin_egorovich"),
       mention("r1:Журавкино/57-6-52/1805/death/m1/deceased", "longin_egorovich"),
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/6/member1", "longin_egorovich"))

# ai: Умерла в 1807 году между февралём и апрелем: графа дат на этом листе заклеена при реставрации.
person("marija_maksimovna_2",
       mention("r1:Журавкино/57-6-52/1805/birth/f7/child", "marija_maksimovna"),
       mention("r1:Журавкино/57-6-63а/1807/death/f3/deceased", "marija_maksimovna"),
       fixed=[Death(Date(1807, 2, 3, range='between', end_year=1807, end_month=4, end_day=19))])

person("matrona_feofilaktovna",
       mention("r1:Авдалово/627-255-24/1778/birth/f5/child", "matrona_feofilaktovna"),
       mention("r1:Журавкино/57-6-52/1805/birth/f17/godmother", "matrona_feofilaktovna"),
       mention("r1:Журавкино/57-6-96/1818/birth/f6/godmother", "matrona_feofilaktovna"),
       mention("r1:Журавкино/57-6-124/1827/marriage/3/witness4", "matrona_feofilaktovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/2/witness4", "matrona_feofilaktovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f9/godmother", "matrona_feofilaktovna"))

person("moisej_vasilevich",
       mention("r1:Журавкино/57-6-52/1805/death/m14/deceased", "moisej_vasilevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/5/member3", "moisej_vasilevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member15", "moisej_vasilevich"))

person("savva_longinovich",
       mention("r1:Авдалово/627-255-18/1774/marriage/1/groom", "savva_longinovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/f6/father", "savva_longinovich"),
       mention("r1:Авдалово/627-298-12/1782/birth/m19/father", "savva_longinovich"),
       mention("r1:Журавкино/57-6-52/1805/death/m8/deceased", "savva_longinovich"))

person("semen_prohorovich",
       mention("r1:Журавкино/57-6-76/1811/birth/m9/child", "semen_prohorovich"),
       mention("r1:Журавкино/57-1-394/1815/death/m2/deceased", "semen_prohorovich"))

person("sisoj_mihajlovich",
       mention("r1:Журавкино/12-1-229/1795/household/43/member7", "sisoj_mihajlovich"),
       mention("r1:Журавкино/57-6-52/1805/marriage/4/groom", "sisoj_mihajlovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/f4/father", "sisoj_mihajlovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m13/father", "sisoj_mihajlovich"))

person("stepan_davidovich",
       mention("r1:Журавкино/57-6-52/1805/death/m7/deceased", "stepan_davidovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/4/member6", "stepan_davidovich"))

person("tatjana_egorovna",
       mention("r1:Журавкино/57-1-396/1819/marriage/6/bride", "tatjana_egorovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m41/mother", "tatjana_egorovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member4", "tatjana"),
       mention("r1:Журавкино/57-6-172/1837/birth/m12/mother", "tatjana_egorovna"))

person("tatjana_kondratevna",
       mention("r1:Журавкино/12-1-229/1795/household/22/member13", "tatjana_kondratevna"),
       mention("r1:Журавкино/57-6-52/1805/birth/f3/godmother", "tatjana_kondratevna"),
       mention("r1:Журавкино/57-1-397/1823/marriage/4/witness4", "tatjana_kondratevna"),
       mention("r1:Журавкино/57-6-124/1827/marriage/16/witness4", "tatjana_kondratevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/9/member3", "tatjana"),
       mention("r1:Журавкино/12-1-1767/1850/household/9/member4", "tatjana_kondratevna"))

person("varvara_karpovna",
       mention("r1:Журавкино/57-6-52/1805/birth/f14/godmother", "varvara_karpovna"),
       mention("r1:Журавкино/57-6-100/1820/death/f15/deceased", "varvara_karpovna"))

person("vasilij_arhippovich",
       mention("r1:Журавкино/12-1-229/1795/household/14/member7", "vasilij_arhippovich"),
       mention("r1:Журавкино/1049-10-90/1800/marriage/1/groom", "vasilij_arhippovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f6/father", "vasilij_arhippovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m7/father", "vasilij_arhippovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/f5/father", "vasilij_arhippovich"),
       mention("r1:Журавкино/57-6-79а/1812/death/f6/relative1", "vasilij_arhippovich"))

person("zinovij_vasilevich",
       mention("r1:Журавкино/57-6-52/1805/birth/m14/father", "zinovij_vasilevich"),
       mention("r1:Журавкино/57-6-80/1813/death/m3/deceased", "zinovij_vasilevich"))

person("akilina_jakovlevna_3",
       mention("r1:Журавкино/57-6-153/1833/birth/f3/godmother", "akilina_jakovlevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m11/godmother", "akilina_jakovlevna"))

person("ekaterina_ivanovna_6",
       mention("r1:Журавкино/57-1-402/1831/birth/m21/godmother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m31/godmother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m16/godmother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f27/godmother", "ekaterina_ivanovna"),
       fixed=[Residence("Журавкино")])

person("irina_fedorovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f3/godmother", "irina_fedorovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f5/godmother", "irina_fedorovna"))

person("ivan_ivanovich_13",
       mention("r1:Журавкино/57-6-153/1833/birth/m30/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m10/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m34/godfather", "ivan_ivanovich"))

person("matrona_grigorevna_2",
       mention("r1:Журавкино/57-6-102/1821/birth/f9/godmother", "matrona_grigorevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f3/godmother", "matrona_grigorevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f35/godmother", "matrona_grigorevna"))

person("mihail_stepanovich",
       mention("r1:Журавкино/57-6-52/1805/birth/f11/father", "mihail_stepanovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f15/father", "mihail_stepanovich"))

person("nikifor_maksimovich_2",
       mention("r1:Журавкино/57-6-153/1833/birth/f28/godfather", "nikifor_maksimovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m30/godfather", "nikifor_maksimovich"))

person("evdokija_vasilevna_2",
       mention("r1:Журавкино/57-6-153/1833/birth/f1/godmother", "evdokija_vasilevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f12/godmother", "evdokija_vasilevna"))

person("feodosija_titovna",
       mention("r1:Журавкино/12-1-229/1795/household/25/member4", "feodosija_titovna"),
       mention("r1:Журавкино/12-1-229/1795/household/45/member9", "feodosija_titovna"))

person("vasilisa_jakovlevna",
       mention("r1:Журавкино/12-1-229/1795/household/4/member17", "vasilisa_jakovlevna"),
       mention("r1:Журавкино/12-1-229/1795/household/6/member3", "vasilisa_jakovlevna"))

person("praskovja_nikitichna_2",
       mention("r1:Журавкино/12-1-229/1795/household/23/member25", "praskovja_nikitichna"),
       fixed=[Death(Date(1808, range='between', end_year=1835))])

person("marija_leontievna",
       mention("r1:Журавкино/12-1-229/1795/household/48/member9", "marija_leontievna"),
       fixed=[Death(before=1825)])

person("agrippina_maksimovna",
       mention("r1:Журавкино/12-1-229/1795/household/2/member33", "agrippina_maksimovna"),
       fixed=[Death(Date(1817, range='between', end_year=1837))])

person("jakov_iakimovich",
       mention("r1:Журавкино/12-1-1385/1834/household/27/member6", "jakov_iakimovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m10/deceased", "jakov_iakimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/30/member3", "jakov_iakimovich"))

person("neonilla_isaakievna",
       mention("r1:Журавкино/57-6-168/1836/birth/f25/child", "neonilla_isaakievna"),
       mention("r1:Журавкино/57-6-172/1837/death/f5/deceased", "neonilla_isaakievna"))

person("praskovja_semenovna_2",
       mention("r1:Журавкино/12-1-229/1795/household/4/member12", "praskovja_semenovna"))

person("tatjana_alekseevna",
       mention("r1:Журавкино/12-1-229/1795/household/13/member4", "tatjana_alekseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member11", "tatjana"))

person("matrona_fedotovna_2",
       mention("r1:Журавкино/12-1-229/1795/household/36/member8", "matrona_fedotovna"))

person("efrosinija_andreevna",
       mention("r1:Журавкино/12-1-229/1795/household/51/member4", "efrosinija_andreevna"))

person("domna_moiseevna",
       mention("r1:Авдалово/281-1-31/1793/birth/f4/godmother", "domna_moiseevna"),
       mention("r1:Журавкино/12-1-229/1795/household/45/member7", "domna_moiseevna"),
       fixed=[Residence("Журавкино")])

person("anisja_vasilevna_2",
       mention("r1:Журавкино/12-1-229/1795/household/11/member19", "anisja_vasilevna"))

person("anisja_nikiforovna",
       mention("r1:Журавкино/12-1-229/1795/household/44/member4", "anisja_nikiforovna"))

person("anastasija_vasilevna_5",
       mention("r1:Журавкино/12-1-229/1795/household/48/member36", "anastasija_vasilevna"))

person("stepan_filippovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m31/child", "stepan_filippovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m12/deceased", "stepan_filippovich"))

person("anna_prohorovna",
       mention("r1:Журавкино/57-1-395/1817/birth/f7/child", "anna_prohorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/12/member7", "anna_prokopievna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m4/godmother", "anna_prohorovna"),
       name=Name(aliases=["Прокопиевна"]))

person("anton_fedorovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m40/child", "anton_fedorovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m20/deceased", "anton_fedorovich"))

person("arefij_vasilevich",
       mention("r1:Журавкино/57-6-168/1836/birth/m36/child", "arefij_vasilevich"),
       mention("r1:Журавкино/57-6-172/1837/death/m7/deceased", "arefij_vasilevich"))

person("erofej_prohorovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m39/child", "erofej_prohorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/12/member6", "erofej_prokopievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/12/member5", "erofej_prokopievich"),
       name=Name(aliases=["Прокофьевич", "Прокопиевич"]),
       reject=[Reject(Birth(Date(1831, 1, 26)))])

person("grigorij_vasilevich_4",
       mention("r1:Журавкино/12-1-229/1795/household/26/member15", "grigorij_vasilevich"),
       mention("r1:Журавкино/627-298-32/1796/death/m1/deceased", "grigorij_vasilevich"))

person("mavra_egorovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f6/mother", "marija_egorovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/3/member5", "marija"),
       mention("r1:Журавкино/57-6-172/1837/birth/f3/mother", "mavra_egorovna"),
       name=Name(aliases=["Мавра"]))

person("moisej_gavriilovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m32/child", "moisej_gavriilovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m31/deceased", "moisej_gavriilovich"))

person("akilina_mihajlovna_3",
       mention("r1:Журавкино/57-6-172/1837/birth/f7/child", "akilina_mihajlovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f22/deceased", "akilina_mihajlovna"))

person("akilina_naumovna",
       mention("r1:Журавкино/57-6-172/1837/birth/f6/child", "akilina_naumovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/71/member8", "akilina_naumovna"))

person("aleksandr_potapovich",
       mention("r1:Журавкино/57-6-148/1832/birth/m35/godfather", "aleksandr_potapovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m13/godfather", "aleksandr_potapovich"))

person("nadezhda_nikitichna",
       mention("r1:Журавкино/57-1-396/1819/birth/f17/godmother", "nadezhda_nikitichna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m11/godmother", "nadezhda_nikitichna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f26/godmother", "nadezhda_nikitichna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m10/godmother", "nadezhda_nikitichna"))

person("sofja_pimenovna",
       mention("r1:Журавкино/12-1-1385/1834/household/51/member9", "sofja_pimenovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f22/godmother", "sofja_pimenovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m15/godmother", "sofja_pimenovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m14/godmother", "sofja_pimenovna"),
       known=[Known(Name(surname="Шумарина", maiden="Сураева"))])

person("david_spiridonovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m28/child", "david_spiridonovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m32/deceased", "david_spiridonovich"))

person("ekaterina_efimovna",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/2/member6", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f17/godmother", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-1-402/1831/marriage/3/bride", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f5/mother", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m22/mother", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m41/godmother", "ekaterina_efimovna"))

person("irina_fedorovna_2",
       mention("r1:Журавкино/57-6-168/1836/birth/f10/child", "irina_fedorovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f17/deceased", "irina_fedorovna"))

person("ksenija_ilinichna",
       mention("r1:Журавкино/57-6-100/1820/birth/f3/child", "ksenija_ilinichna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m32/godmother", "ksenija_ilinichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member4", "ksenija_ilinichna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m24/godmother", "ksenija_ilinichna"),
       known=[Known(Name(surname="Шишкова"))])

person("ksenija_onisimovna",
       mention("r1:Журавкино/12-1-1385/1834/household/35/member5", "ksenija_mihajlovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f24/godmother", "ksenija_onisimovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m19/godmother", "ksenija_onisimovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m20/godmother", "ksenija_onisimovna"),
       name=Name(aliases=["Михайловна"]))

person("prohor_fedorovich_2",
       mention("r1:Журавкино/57-1-402/1831/marriage/3/groom", "prohor_fedorovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f5/father", "prohor_fedorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m22/father", "prohor_fedorovich"))

person("anastasija_iudichna",
       mention("r1:Журавкино/57-6-148/1832/birth/f24/child", "anastasija_iudichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/64/member6", "anastasija_iudichna"),
       mention("r1:Журавкино/57-6-172/1837/death/f14/deceased", "anastasija_iudichna"))

person("daniil_iudich",
       mention("r1:Журавкино/57-6-134/1830/birth/m45/child", "daniil_iudich"),
       mention("r1:Журавкино/57-6-148/1832/death/m2/deceased", "daniil_iudich"))

person("ekaterina_aleksandrovna",
       mention("r1:Журавкино/57-6-168/1836/birth/f26/child", "ekaterina_aleksandrovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f18/deceased", "ekaterina_aleksandrovna"))

person("ekaterina_arhippovna",
       mention("r1:Журавкино/12-1-229/1795/household/55/member15", "ekaterina_arhippovna"),
       mention("r1:Журавкино/57-6-65/1808/marriage/1/bride", "ekaterina_arhippovna"),
       mention("r1:Журавкино/57-1-395/1817/birth/m11/mother", "ekaterina_arhippovna"),
       mention("r1:Журавкино/57-1-396/1819/birth/m21/mother", "ekaterina_arhippovna"))

person("elena_afanasievna",
       mention("r1:Журавкино/57-6-168/1836/birth/f14/child", "elena_afanasievna"),
       mention("r1:Журавкино/57-6-172/1837/death/f1/deceased", "elena_afanasievna"))

person("iuda_ivanovich_5",
       mention("r1:Журавкино/12-1-229/1795/household/24/member18", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-65/1808/marriage/1/groom", "iuda_ivanovich"))

person("ivan_fedorovich_4",
       mention("r1:Журавкино/57-1-404/1835/birth/m8/child", "ivan_fedorovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m1/deceased", "ivan_fedorovich"))

person("ljubov_florovna",
       mention("r1:Журавкино/57-6-65/1808/birth/f16/child", "ljubov_florovna"),
       mention("r1:Журавкино/57-6-68/1809/death/f12/deceased", "ljubov_florovna"))

person("olga_aleksandrovna",
       mention("r1:Журавкино/12-1-1378/1834/household/2в/member4", "olga_aleksandrovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f19/deceased", "olga_aleksandrovna"))

person("semen_aleksandrovich",
       mention("r1:Журавкино/12-1-1378/1834/household/2в/member2", "semen_aleksandrovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m2/deceased", "semen_aleksandrovich"))

person("stepanida_gordeevna",
       mention("r1:Журавкино/57-6-168/1836/marriage/8/witness4", "stepanida_gordeevna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/11/witness4", "stepanida_gordeevna"))

person("tatjana_iudichna",
       mention("r1:Журавкино/57-1-396/1819/birth/f1/child", "tatjana_iudichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/64/member4", "tatjana_iudichna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m27/godmother", "tatjana_iudichna"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member12", "tatjana_iudichna"))

person("vassa_fedorovna",
       mention("r1:Журавкино/57-6-100/1820/birth/f14/child", "vassa_fedorovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/2/member6", "vasilisa_fedorovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f9/deceased", "vassa_fedorovna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("anastasija_vasilevna_6",
       mention("r1:Журавкино/57-6-153/1833/birth/m13/mother", "anastasija_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member12", "anastasija"),
       mention("r1:Журавкино/57-6-172/1837/death/m14/relative1", "anastasija_vasilevna"))

person("anna_alekseevna",
       mention("r1:Журавкино/57-6-168/1836/birth/m18/godmother", "anna_alekseevna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m21/godmother", "anna_alekseevna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/16/bride", "anna_alekseevna"),
       mention("r1:Журавкино/57-6-225/1841/birth/m27/mother", "anna_alekseevna"))

person("anton_egorovich",
       mention("r1:Журавкино/57-1-402/1831/birth/f7/godfather", "anton_egorovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f6/godfather", "anton_egorovich"))

person("efrem_nikitich",
       mention("r1:Журавкино/57-6-168/1836/birth/m19/child", "efrem_nikitich"),
       mention("r1:Журавкино/57-6-172/1837/death/m6/deceased", "efrem_nikitich"))

person("georgij_sergeevich",
       mention("r1:Журавкино/57-6-168/1836/birth/m38/child", "georgij_sergeevich"),
       mention("r1:Журавкино/57-6-172/1837/death/m26/deceased", "egor_sergeevich"),
       name=Name(aliases=["Егор"]))

person("evdokija_nikitichna_2",
       mention("r1:Журавкино/57-6-168/1836/birth/m15/godmother", "evdokija_nikitichna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m28/godmother", "evdokija_nikitichna"))

person("evdokija_semenovna_3",
       mention("r1:Журавкино/57-1-404/1835/birth/f18/godmother", "evdokija_semenovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f12/godmother", "evdokija_semenovna"))

person("feodosija_semenovna",
       mention("r1:Журавкино/57-1-402/1831/birth/f18/child", "feodosija_semenovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/10/member6", "feodosija_semenovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f16/deceased", "feodosija_semenovna"))

person("feodosija_vasilevna",
       mention("r1:Журавкино/57-6-153/1833/birth/f7/child", "feodosija_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/65/member6", "feodosija_vasilevna"),
       mention("r1:Журавкино/57-6-172/1837/death/f15/deceased", "feodosija_vasilevna"))

person("filipp_florovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m30/child", "filipp_florovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m11/deceased", "filipp_florovich"))

person("ivan_matveevich",
       mention("r1:Журавкино/57-1-404/1835/birth/m16/godfather", "ivan_matveevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f8/godfather", "ivan_matveevich"))

person("kirill_semenovich_2",
       mention("r1:Журавкино/57-6-168/1836/birth/m3/child", "kirill_semenovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m22/deceased", "kirill_semenovich"))

person("marfa_sozonovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f18/child", "marfa_sozonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/47/member5", "marfa_sozonovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f4/deceased", "marfa_sozonovna"))

person("nikita_iakimovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m22/child", "nikita_iakimovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m13/deceased", "nikita_iakimovich"))

person("praskovja_sozonovna",
       mention("r1:Журавкино/57-1-404/1835/birth/f21/child", "praskovja_sozonovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f3/deceased", "praskovja_sozonovna"))

person("tatjana_petrovna",
       mention("r1:Журавкино/57-6-63/1806/birth/f7/godmother", "tatjana_petrovna"),
       mention("r1:Журавкино/57-6-100/1820/marriage/10/witness4", "tatjana_petrovna"),
       mention("r1:Журавкино/57-6-102/1821/death/f10/deceased", "tatjana_petrovna"))

person("semen_vasilevich_2",
       mention("r1:Журавкино/12-1-229/1795/household/29/member5", "semen_vasilevich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m13/father", "semen_vasilevich"),
       mention("r1:Журавкино/57-1-394/1815/birth/f5/father", "semen_vasilevich"),
       mention("r1:Журавкино/57-1-402/1831/death/m17/deceased", "semen_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member1", "semen_vasilevich"))

person("anastasija_antonovna_3",
       mention("r1:Журавкино/57-1-391/1810/marriage/1/bride", "anastasija_antonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/11/member3", "anastasija"))

person("anastasija_antonovna_2",
       mention("r1:Журавкино/57-6-153/1833/birth/f24/child", "anastasija_antonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/4/member9", "anastasija_antonovna"))

person("andrej_ilich",
       mention("r1:Журавкино/57-1-395/1817/death/m3/deceased", "andrej_ilich"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member11", "andrej_ilich"))

person("anna_petrovna",
       mention("r1:Журавкино/57-6-63/1806/marriage/6/bride", "anna_petrovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/4/member5", "anna"))

person("efrosinija_maksimovna",
       mention("r1:Журавкино/57-6-36/1801/marriage/3/bride", "efrosinija_maksimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/3/member2", "efrosinija"))

person("ekaterina_artemievna",
       mention("r1:Журавкино/57-6-131/1829/birth/f48/child", "ekaterina_artemievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member8", "ekaterina_artemievna"))

person("elena_vasilevna_2",
       mention("r1:Журавкино/12-1-229/1795/household/51/member5", "elena_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/2/member2", "elena"))

person("emeljan_emeljanovich",
       mention("r1:Журавкино/12-1-229/1795/household/23/member45", "emeljan_emeljanovich"),
       mention("r1:Журавкино/57-6-63/1806/marriage/6/groom", "emeljan_emeljanovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m15/godfather", "emeljan_emeljanovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m13/godfather", "emeljan_emeljanovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f7/father", "emeljan_emeljanovich"),
       mention("r1:Журавкино/57-1-394/1815/death/f3/relative1", "emeljan_emeljanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f14/father", "emeljan_emeljanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/4/member4", "emeljan_emeljanovich"))

person("evdokija_demidovna",
       mention("r1:Журавкино/57-6-168/1836/birth/f18/child", "evdokija_demidovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/15/member11", "evdokija_dementievna"),
       name=Name(aliases=["Дементиевна"]))

person("evdokija_fokichna_2",
       mention("r1:Журавкино/57-6-96/1818/birth/f3/child", "evdokija_fokichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/9/member6", "evdokija_fokichna"))

person("filipp_gavriilovich",
       mention("r1:Журавкино/57-6-114/1824/death/m2/deceased", "filipp_gavriilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/1/member1", "filipp_gavriilovich"))

person("glikerija_ivanovna_5",
       mention("r1:Журавкино/57-6-52/1805/marriage/3/bride", "glikerija_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/15/member3", "glikerija"))

person("irina_fedorovna_3",
       mention("r1:Журавкино/1049-10-90/1800/marriage/6/bride", "irina_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member3", "irina"))

person("ivan_nikitich_2",
       mention("r1:Журавкино/12-1-229/1795/household/23/member21", "ivan_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/12/member1", "ivan_nikitich"))

person("jakov_nikitich_4",
       mention("r1:Журавкино/12-1-229/1795/household/50/member12", "jakov_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/14/member2", "jakov_nikitich"),
       mention("r1:Журавкино/12-1-1767/1850/household/14/member1", "jakov_nikitich"))

person("justin_stepanovich",
       mention("r1:Журавкино/12-1-229/1795/household/43/member5", "justin_stepanovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m2/father", "justin_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/6/member1", "justin_stepanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/6/member1", "justin_stepanovich"))

person("kirej_ivanovich",
       mention("r1:Журавкино/12-1-1385/1834/household/11/member1", "kirill_pavlovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/11/member1", "kirill_ivanovich"),
       name=Name(aliases=["Павлович"]))

person("kondratij_nikitich",
       mention("r1:Журавкино/12-1-229/1795/household/50/member11", "kondratij_nikitich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m11/father", "kondratij_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/14/member6", "kondratij_nikitich"))

person("marina_prohorovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f16/child", "marina_prohorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/12/member8", "marija_prokopievna"),
       reject=[Reject(Name(given="Мария", patronymic="Прокопиевна"))])

person("mihail_fokich",
       mention("r1:Журавкино/57-6-96/1818/death/m1/deceased", "mihail_fokich"),
       mention("r1:Журавкино/12-1-1385/1834/household/9/member4", "mihail_fokich"))

person("natalija_ivanovna",
       mention("r1:Журавкино/12-1-1385/1834/household/14/member3", "natalja"),
       mention("r1:Журавкино/12-1-1767/1850/household/14/member2", "natalja_ivanovna"))

person("nikifor_fedorovich",
       mention("r1:Журавкино/12-1-1385/1834/household/2/member5", "nikifor_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/2/member3", "nikifor_fedorovich"))

person("olga_alekseevna",
       mention("r1:Журавкино/57-1-402/1831/birth/f24/child", "olga_alekseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/11/member9", "olga_alekseevna"),
       fixed=[Death(Date(1895, range='between', end_year=1904))])

person("praskovja_emeljanovna",
       mention("r1:Журавкино/57-6-79а/1812/birth/f7/child", "praskovja_emeljanovna"),
       mention("r1:Журавкино/57-1-394/1815/death/f3/deceased", "praskovja_emeljanovna"))

# ai: Родился около 1806 года: в ревизии 1834 года ему 28 лет, а в прежнюю было 10. «21» год в
# ai: ревизии 1850-го — описка при переписывании.
person("semen_justinovich",
       mention("r1:Журавкино/12-1-1385/1834/household/6/member3", "semen_justinovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/6/member3", "semen_justinovich"))

person("stepan_ivanovich_3",
       mention("r1:Журавкино/12-1-229/1795/household/23/member35", "stepan_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/12/member2", "stepan_ivanovich"))

person("timofej_justinovich",
       mention("r1:Журавкино/12-1-1385/1834/household/6/member2", "timofej_justinovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/6/member2", "timofej_justinovich"))

person("vasilij_mihajlovich_2",
       mention("r1:Журавкино/57-1-396/1819/death/m7/deceased", "vasilij_mihajlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/8/member2", "vasilij_mihajlovich"))

person("stepanida_alekseevna_krutina",
       mention("r1:Журавкино/12-1-1385/1834/household/11/member5", "stepanida_alekseevna"),
       known=[Known(Name(surname="Крутина", maiden="Карюкина"))],
       fixed=[Residence("Каргашино")])

person("aleksej_semenovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m9/child", "aleksej_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/32/member4", "aleksej_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/35/member3", "aleksej_semenovich"))

person("anastasija_nikitichna",
       mention("r1:Журавкино/57-6-96/1818/birth/f16/child", "anastasija_nikitichna"),
       mention("r1:Журавкино/57-6-100/1820/death/f10/deceased", "anastasija_nikitichna"))

person("darja_fedorovna",
       mention("r1:Журавкино/12-1-229/1795/household/31/member3", "darja_fedorovna"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member30", "darja_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member3", "darja"))

person("darja_feoktistovna",
       mention("r1:Журавкино/57-6-134/1830/birth/f16/child", "darja_feoktistovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/21/member11", "darja_feoktistovna"))

person("ekaterina_petrovna_2",
       mention("r1:Журавкино/57-6-45/1803/marriage/2/bride", "ekaterina_petrovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member3", "ekaterina"))

person("elena_agafonovna",
       mention("r1:Журавкино/57-1-404/1835/birth/f10/child", "elena_agafonovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/21/member7", "elena_agafonovna"))

person("ermil_pavlovich",
       mention("r1:Журавкино/12-1-1385/1834/household/19/member6", "ermil_pavlovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/19/member5", "ermil_pavlovich"),
       known=[Known(Name(surname="Шумарин"))])

person("evdokija_moiseevna",
       mention("r1:Журавкино/12-1-1385/1834/household/18/member4", "evdokija_moiseevna"),
       mention("r1:Журавкино/57-1-404/1835/death/f3/deceased", "evdokija_moiseevna"))

person("fedot_agafonovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m5/child", "fedot_agafonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/20/member5", "fedot_agafonovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/21/member4", "fedot_agafonovich"))

person("irina_agafonovna_2",
       mention("r1:Журавкино/12-1-229/1795/household/45/member17", "irina_agafonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/20/member2", "irina"))

person("ksenija_agafonovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f7/child", "ksenija_agafonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/20/member6", "ksenija_agafonovna"))

person("leontij_kirillovich",
       mention("r1:Журавкино/350-2-1074/1762/household/13/member4", "leontij_kirillovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member18", "leontij_kirillovich"))

person("marfa_perfilovna",
       mention("r1:Журавкино/12-1-1385/1834/household/21/member7", "mavra_perfilovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/22/member8", "marfa_perfilovna"),
       reject=[Reject(Name(given="Мавра"))])

person("marija_pavlovna",
       mention("r1:Журавкино/57-6-118/1826/birth/f15/child", "marija_pavlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/16/member6", "marija_pavlovna"),
       known=[Known(Name(surname="Пузыркина"), Death(after=1850))])

person("matrona_florovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f28/child", "melanija_florovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member10", "matrona_florovna"),
       reject=[Reject(Name(given="Мелания"))])

person("nikita_semenovich",
       mention("r1:Журавкино/57-6-96/1818/marriage/1/witness2", "nikita_semenovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f16/father", "nikita_semenovich"),
       mention("r1:Журавкино/57-6-100/1820/death/f10/relative1", "nikita_semenovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m2/father", "nikita_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/18/member13", "nikita_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member18", "nikita_semenovich"))

person("pavel_ivanovich_2",
       mention("r1:Журавкино/57-6-118/1826/birth/f15/father", "pavel_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/16/member3", "pavel_ivanovich"))

person("trifon_pavlovich",
       mention("r1:Журавкино/57-6-100/1820/death/m9/deceased", "trifon_pavlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member4", "trifon_pavlovich"))

person("varvara_kallinikovna",
       mention("r1:Журавкино/12-1-1385/1834/household/17/member16", "varvara_kallinikovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member13", "varvara_kallinikovna"))

person("vassa_perfilovna",
       mention("r1:Журавкино/57-6-114/1824/birth/f26/child", "vassa_perfilovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/21/member6", "vassa_perfilovna"))

person("agafja_fedorovna_2",
       mention("r1:Журавкино/57-6-134/1830/birth/f10/child", "agafja_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member22", "agafja_fedorovna"))

person("akilina_dmitrievna",
       mention("r1:Журавкино/57-1-400/1828/birth/f29/child", "akilina_dmitrievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member19", "akilina_dmitrievna"))

person("darja_vasilevna",
       mention("r1:Журавкино/57-6-131/1829/birth/f10/child", "darja_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member8", "darja_vasilevna"),
       mention("r1:Журавкино/?-?-?/1848/marriage/11/bride", "darja_vasilevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/97/member5", "darja_vasilevna"))

person("ekaterina_fedorovna_2",
       mention("r1:Журавкино/57-6-148/1832/birth/f23/child", "ekaterina_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member23", "ekaterina_fedorovna"))

person("evdokija_evdokimovna",
       mention("r1:Журавкино/57-6-114/1824/birth/f9/child", "evdokija_evdokimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member7", "evdokija_evdokimovna"))

person("fevronija_evdokimovna",
       mention("r1:Журавкино/57-1-396/1819/birth/f16/child", "fevronija_evdokimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member5", "fevronija_evdokimovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m18/godmother", "fevronija_evdokimovna"))

person("grigorij_matveevich_2",
       mention("r1:Журавкино/57-6-102/1821/birth/m12/child", "grigorij_matveevich"),
       mention("r1:Журавкино/57-1-397/1823/death/m6/deceased", "grigorij_matveevich"))

person("irina_ivanovna_7",
       mention("r1:Журавкино/57-1-393/1814/birth/f8/child", "irina_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/24/member5", "irina_ivanovna"))

person("irina_matveevna",
       mention("r1:Журавкино/57-6-100/1820/birth/f10/child", "irina_matveevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member11", "irina_matveevna"))

person("matrona_kuzminichna_2",
       mention("r1:Журавкино/12-1-1385/1834/household/24/member3", "matrona"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member8", "matrona_kuzminichna"))

person("matvej_vasilevich",
       mention("r1:Журавкино/57-6-100/1820/birth/f10/father", "matvej_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member9", "matvej_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/26/member1", "matvej_vasilevich"))

person("matvej_vasilevich_2",
       mention("r1:Журавкино/57-6-102/1821/birth/m12/father", "matvej_vasilevich"),
       mention("r1:Журавкино/57-1-397/1823/death/m6/relative1", "matvej_vasilevich"))

person("praskovja_ivanovna_10",
       mention("r1:Журавкино/57-6-68/1809/birth/f9/child", "praskovja_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/24/member4", "praskovja_ivanovna"))

person("varvara_vasilevna",
       mention("r1:Журавкино/57-6-76/1811/marriage/4/bride", "varvara_evsevievna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f35/godmother", "varvara_evsevievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member3", "varvara"))

person("vasilij_ermolaevich",
       mention("r1:Журавкино/12-1-229/1795/household/26/member8", "vasilij_ermilovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m1/godfather", "vasilij_ermilovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m9/godfather", "vasilij_ermolaevich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/11/witness1", "vasilij_ermilovich"),
       mention("r1:Журавкино/57-6-131/1829/death/m9/deceased", "vasilij_ermilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/25/member1", "vasilij_ermilovich"),
       implied("r1:Журавкино/12-1-1767/1850/household/26", "head", "matvej_vasilevich"),
       name=Name(patronymic="Ермолаевич", aliases=["Ермилович"]))

person("akilina_ivanovna_2",
       mention("r1:Журавкино/57-6-68/1809/marriage/2/bride", "akilina_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/27/member3", "akilina"))

person("efimija_efimovna",
       mention("r1:Журавкино/57-1-397/1823/birth/f9/child", "efimija_efimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/31/member8", "efimija_efimovna"))

person("efrosinija_iakimovna",
       mention("r1:Журавкино/12-1-1385/1834/household/27/member7", "efrosinija_iakimovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/30/member5", "efrosinija_iakimovna"))

person("evdokija_maksimovna_3",
       mention("r1:Журавкино/57-1-395/1817/marriage/2/bride", "evdokija_maksimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member3", "evdokija"))

person("evdokija_neofitovna_2",
       mention("r1:Журавкино/57-6-124/1827/birth/f11/child", "evdokija_mefodievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/29/member7", "evdokija_neofitovna"),
       name=Name(aliases=["Неофитовна"]))

person("foka_matveevich",
       mention("r1:Журавкино/12-1-1385/1834/household/30/member10", "foka_matveevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/33/member14", "foka_matveevich"))

person("ksenija_gordeevna",
       mention("r1:Журавкино/12-1-1385/1834/household/26/member4", "ksenija_korneevna"),
       mention("r1:Журавкино/57-1-404/1835/death/f20/deceased", "ksenija_gordeevna"),
       name=Name(aliases=["Корнеевна"]))

person("marija_savelievna",
       mention("r1:Журавкино/57-6-153/1833/birth/f11/child", "marina_savvichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/28/member4", "marija_savelevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/31/member4", "marija_savelevna"),
       name=Name(given="Мария", patronymic="Савельевна", aliases=["Марина", "Саввична"]))

person("nestor_matveevich",
       mention("r1:Журавкино/57-6-63/1806/birth/m23/child", "nestor_matveevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/30/member3", "nestor_matveevich"))

person("agafja_alekseevna_2",
       mention("r1:Журавкино/57-6-114/1824/birth/f3/child", "agafja_alekseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member11", "agafja_alekseevna"))

person("anna_savvichna",
       mention("r1:Журавкино/57-6-134/1830/birth/f33/child", "anna_savvichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member9", "anna_savvatievna"),
       name=Name(aliases=["Савватиевна"]))

person("darja_andreevna",
       mention("r1:Журавкино/57-1-400/1828/birth/f14/child", "darja_andreevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member16", "darja_andreevna"))

person("irina_semenovna_2",
       mention("r1:Журавкино/57-6-36/1801/marriage/5/bride", "irina_semenovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member3", "irina"))

person("irina_alekseevna",
       mention("r1:Журавкино/57-1-400/1828/birth/f21/child", "irina_alekseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member14", "irina_alekseevna"))

person("ksenija_alekseevna_2",
       mention("r1:Журавкино/57-6-124/1827/birth/f2/child", "ksenija_alekseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member12", "ksenija_alekseevna"))

person("marfa_semenovna",
       mention("r1:Журавкино/57-1-397/1823/birth/f19/child", "marfa_semenovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/32/member6", "marfa_semenovna"))

person("merkurij_grigorevich",
       mention("r1:Журавкино/57-1-397/1823/birth/m17/child", "merkurij_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member22", "merkurij_grigorevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member16", "merkurij_grigorevich"),
       reject=[Reject(Birth(Date(1823, 11, 8)))])

person("stepanida_perfilovna",
       mention("r1:Журавкино/57-6-118/1826/birth/f38/child", "stepanida_perfilovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member25", "stepanida_porfirevna"),
       name=Name(aliases=["Порфирьевна"]))

person("anna_kirillovna",
       mention("r1:Журавкино/57-1-394/1815/birth/f7/child", "anna_kirillovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/36/member4", "anna_kirillovna"))

person("efrosinija_mihajlovna",
       mention("r1:Журавкино/1049-10-85/1799/marriage/2/bride", "efrosinija_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/37/member3", "efrosinija"),
       mention("r1:Журавкино/12-1-1767/1850/household/41/member5", "efrosinija_klimentovna"),
       name=Name(aliases=["Климентовна"]))

person("glikerija_kuzminichna",
       mention("r1:Журавкино/12-1-1385/1834/household/37/member7", "glikerija_kuzminichna"),
       mention("r1:Журавкино/12-1-1767/1850/household/41/member7", "glikerija_kuzminichna"))

person("agafja_kondratevna_2",
       mention("r1:Журавкино/57-6-118/1826/birth/f9/child", "agafja_kondratevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member8", "agafja_kondratevna"))

person("aleksej_timofeevich_2",
       mention("r1:Журавкино/57-6-65/1808/birth/m2/child", "aleksej_timofeevich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/2/member3", "aleksej_timofeevich"))

person("aleksej_timofeevich_3",
       mention("r1:Журавкино/57-6-124/1827/birth/f33/father", "aleksej_timofeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/38/member3", "aleksej_timofeevich"))

person("anastasija_ivanovna_2",
       mention("r1:Журавкино/57-6-105/1822/birth/f19/child", "anastasija_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member6", "anastasija_ivanovna"))

person("anna_andreevna",
       mention("r1:Журавкино/57-6-118/1826/birth/f8/child", "anna_andreevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member13", "anna_andreevna"))

person("anna_ivanovna_morozova",
       mention("r1:Журавкино/57-6-124/1827/birth/f6/child", "anna_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member11", "anna_ivanovna"),
       known=[Known(Name(surname="Морозова"))])

person("evdokija_maksimovna_4",
       mention("r1:Журавкино/57-6-153/1833/birth/f3/child", "evdokija_maksimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member17", "evdokija_maksimovna"))

person("irina_kondratevna",
       mention("r1:Журавкино/57-1-397/1823/birth/f7/child", "irina_kondratevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member7", "irina_kondratevna"))

person("ivan_kondratevich",
       mention("r1:Журавкино/57-1-393/1814/birth/m4/child", "ivan_kondratevich"),
       mention("r1:Журавкино/57-1-394/1815/death/m3/deceased", "ivan_kondratevich"))

person("jakov_dmitrievich",
       mention("r1:Журавкино/57-6-114/1824/birth/m36/child", "jakov_dmitrievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member8", "jakov_dmitrievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member4", "jakov_dmitrievich"))

person("natalija_ivanovna_2",
       mention("r1:Журавкино/57-6-100/1820/birth/f16/child", "natalja_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/42/member6", "anastasija_ivanovna"),
       name=Name(aliases=["Анастасия"]))

person("natalja_dmitrievna",
       mention("r1:Журавкино/57-6-131/1829/birth/f35/child", "natalja_dmitrievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member11", "natalja_dmitrievna"))

person("natalja_vasilevna",
       mention("r1:Журавкино/12-1-1385/1834/household/43/member20", "natalja_vasilevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member13", "natalja_vasilevna"))

person("pelageja_savelievna",
       mention("r1:Журавкино/57-6-90/1816/birth/f9/child", "pelageja_savelevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/41/member7", "pelageja_savelevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f17/godmother", "pelageja_savelevna"))

person("petr_efimovich_2",
       mention("r1:Журавкино/57-6-76/1811/birth/m6/child", "petr_efimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member14", "petr_efimovich"))

person("praskovja_kondratevna",
       mention("r1:Авдалово/627-298-17/1784/marriage/5/bride", "praskovja_kondratevna"),
       mention("r1:Журавкино/57-1-396/1819/death/f4/deceased", "praskovja_kondratevna"))

person("timofej_anikievich",
       mention("r1:Журавкино/57-6-65/1808/birth/m2/father", "timofej_anikievich"),
       mention("r1:Журавкино/12-1-434;part-2/1811/household/2/member2", "timofej_anikievich"))

person("timofej_ivanovich",
       mention("r1:Журавкино/12-1-1385/1834/household/43/member4", "timofej_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member2", "timofej_ivanovich"))

person("varvara_ivanovna_2",
       mention("r1:Журавкино/57-6-114/1824/birth/f37/child", "varvara_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member10", "varvara_ivanovna"))

person("vassa_alekseevna",
       mention("r1:Журавкино/57-6-124/1827/birth/f33/child", "vassa_alekseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/38/member4", "vassa_alekseevna"))

person("vassa_ivanovna_2",
       mention("r1:Журавкино/57-6-105/1822/birth/f12/child", "vassa_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/42/member7", "vassa_ivanovna"))

person("stepanida_martinovna",
       mention("r1:Журавкино/350-2-1074/1762/household/58/member3", "stepanida_martinovna"),
       known=[Known(Death(Date(1795, range='between', end_year=1825)))],
       fixed=[Residence("Анаево")])

person("agafja_trofimovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f8/child", "agafja_trofimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/44/member6", "agafja_trofimovna"))

person("anisja_egorovna",
       mention("r1:Журавкино/12-1-1385/1834/household/47/member2", "anisja"),
       mention("r1:Журавкино/12-1-1767/1850/household/53/member4", "anisja_egorovna"))

person("efimija_vasilevna",
       mention("r1:Журавкино/12-1-229/1795/household/55/member6", "efimija_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/50/member2", "efimija"))

# ai: Отец жениха в венчании 1840 года (№ 4).
person("georgij_filippovich",
       mention("r1:Журавкино/12-1-229/1795/household/53/member7", "egor_filippovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m7/father", "egor_filippovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member2", "egor_filippovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/4/relative1", "egor_filippovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member15", "egor_filippovich"),
       name=Name(given="Георгий", aliases=["Егор"]))

person("ekaterina_ivanovna_8",
       mention("r1:Журавкино/57-6-105/1822/birth/f18/child", "ekaterina_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/45/member5", "ekaterina_ivanovna"))

person("ekaterina_leontievna_2",
       mention("r1:Журавкино/57-6-100/1820/marriage/5/bride", "ekaterina_leontievna"),
       mention("r1:Журавкино/57-6-114/1824/death/f8/deceased", "ekaterina_leontievna"))

person("evdokija_mihajlovna_3",
       mention("r1:Журавкино/57-1-397/1823/birth/f3/child", "evdokija_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/46/member4", "evdokija_mihajlovna"))

person("mavra_mihajlovna",
       mention("r1:Журавкино/57-6-100/1820/birth/f9/child", "mavra_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/46/member3", "mavra_mihajlovna"))

person("natalja_feoktistovna",
       mention("r1:Журавкино/57-1-402/1831/birth/f36/godmother", "natalja_feoktistovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/44/member3", "natalja_feoktistovna"))

person("tatjana_ivanovna_4",
       mention("r1:Журавкино/57-1-400/1828/birth/f6/child", "tatjana_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member11", "tatjana_ivanovna"))

person("trofim_feoktistovich",
       mention("r1:Журавкино/57-6-40а/1802/birth/m9/child", "trofim_feoktistovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/5/groom", "trofim_feoktistovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/4/groom", "trofim_feoktistovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f8/father", "trofim_feoktistovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m40/godfather", "trofim_feoktistovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/44/member5", "trofim_feoktistovich"))

person("zinovij_stepanovich",
       mention("r1:Журавкино/12-1-229/1795/household/16/member3", "zinovij_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/49/member5", "zinovij_stepanovich"))

person("anna_",
       mention("r1:Журавкино/57-6-40а/1801/marriage/1/bride", "anna"),
       mention("r1:Журавкино/12-1-1385/1834/household/53/member2", "anna"))

person("anton_pimenovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m42/child", "anton_pimenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/51/member8", "anton_pimenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member12", "anton_pimenovich"),
       reject=[Reject(Birth(Date(1828, 6, 22)))])

person("ekaterina_evtropievna",
       mention("r1:Журавкино/57-6-105/1822/birth/f17~нояб/child", "ekaterina_evtropievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/54/member7", "ekaterina_evtropievna"))

person("feodosija_gavriilovna",
       mention("r1:Авдалово/627-298-12/1782/marriage/1/bride", "feodosija_gavriilovna"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member38", "feodosija_nikiforovna"),
       name=Name(aliases=["Никифоровна"]),
       fixed=[Birth(place="Тихоновка")])

person("irina_vasilevna_3",
       mention("r1:Журавкино/57-1-391/1810/birth/f7/child", "irina_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/53/member3", "irina_vasilevna"))

person("ksenija_fedotovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f1/child", "ksenija_fedotovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/53/member7", "ksenija_fedotovna"))

person("marija_fedorovna_2",
       mention("r1:Журавкино/57-6-131/1829/birth/f13/child", "marija_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/52/member8", "marija_fedorovna"))

person("nadezhda_matveevna",
       mention("r1:Журавкино/57-6-124/1827/birth/f37/child", "nadezhda_matveevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/52/member6", "nadezhda_matveevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/75/member10", "nadezhda_matveevna"))

person("silan_pimenovich",
       mention("r1:Журавкино/12-1-1385/1834/household/51/member7", "silan_pimenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member11", "silan_pimenovich"))

# ai: Младенец 1833 года: в ревизии 1850 года (двор 66) о нём сказано «1 мес» и «умер 1834».
# ai: Афанасий, родившийся 7.10.1824, — его старший тёзка.
person("afanasij_avksentievich_2",
       mention("r1:Журавкино/12-1-1385/1834/household/58/member5", "afanasij_avksentievich"),
       mention("r1:Журавкино/57-1-404/1835/death/m5/deceased", "afanasij_avksentievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/66/member4", "afanasij_avksentievich"))

person("anna_fedotovna",
       mention("r1:Журавкино/350-2-1074/1762/household/35/member11", "anna_mihajlovna"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member12", "anna_fedotovna"),
       name=Name(patronymic="Федотовна", aliases=["Михайловна"]))

person("darja_rodionovna",
       mention("r1:Журавкино/57-6-90/1816/birth/f8/godmother", "darja_rodionovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/57/member2", "darja"),
       mention("r1:Журавкино/12-1-1767/1850/household/65/member4", "darja_rodionovna"))

person("darja_avksentievna",
       mention("r1:Журавкино/57-6-124/1827/birth/f13/child", "darja_avksentievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/58/member7", "darja_avksentievna"),
       known=[Known(Death(Date(1850, 5, 12, range='after')))])

person("elena_karpovna",
       mention("r1:Журавкино/12-1-1385/1834/household/55/member2", "elena"),
       mention("r1:Журавкино/12-1-1767/1850/household/63/member5", "elena_karpovna"))

person("feoktist_neofitovich",
       mention("r1:Журавкино/12-1-1385/1834/household/61/member7", "feoktist_nefedovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member10", "feoktist_nefedovich"))

# ai: Родился около 1825 года: в ревизии 1834 года ему 9 лет; рекрут 1847 года. «2» года в ревизии
# ai: 1850-го — описка при переписывании.
person("gavriil_nikitich",
       mention("r1:Журавкино/12-1-1385/1834/household/55/member12", "gavriil_nikitich"),
       mention("r1:Журавкино/12-1-1767/1850/household/62/member4", "gavriil_nikitich"))

person("gavriil_vasilevich",
       mention("r1:Журавкино/12-1-1385/1834/household/59/member1", "gavriil_vasilevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/67/member1", "gavriil_vasilevich"))

# ai: Отца пишут то «Неофит», то «Нефёд», то «Мефодий»; сам Кирей в ревизии 1834 года «Нефедов».
person("kirej_neofitovich",
       mention("r1:Журавкино/57-6-90/1816/birth/m6/child", "kirill_mefodievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/61/member6", "kirill_nefedovich"),
       name=Name(aliases=["Кирей", "Неофитович", "Нефедович"]))

person("marfa_fedorovna",
       mention("r1:Журавкино/57-6-79а/1812/marriage/4/bride", "marfa_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/61/member3", "marfa"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member11", "marfa_fedorovna"))

person("mavra_platonovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f11/child", "mavra_platonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member3", "mavra_platonovna"))

person("nikita_moiseevich_5",
       mention("r1:Авдалово/627-298-17/1784/birth/m8/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/12-1-229/1795/household/41/member3", "nikita_moiseevich"))

person("vassa_dorofeevna",
       mention("r1:Журавкино/350-2-1074/1762/household/35/member12", "vassa_dorofeevna"),
       mention("r1:Журавкино/12-1-229/1795/household/36/member14", "vasilisa_dorofeevna"),
       name=Name(given="Василиса", aliases=["Васса"]))

# ai: Андрей Бармин: родился 24.08.1809, 6 лет в ревизии 1816 года, в рекруты отдан в 1830-м.
# ai: Андрей, родившийся в 1812 году, — его тёзка Невешкин.
person("andrej_grigorevich_3",
       mention("r1:Журавкино/57-6-68/1809/birth/m14/child", "andrej_grigorevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f14/father", "andrej_grigorevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m40/father", "andrej_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member14", "andrej_grigorevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member25", "andrej_grigorevich"))

person("efrosinija_iudichna",
       mention("r1:Журавкино/57-1-400/1828/birth/f33/child", "efrosinija_iudichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/64/member5", "efrosinija_iudichna"),
       mention("r1:Журавкино/12-1-1767/1850/household/20/member8", "efrosinija_iudichna"))

person("esaf_fedorovich",
       mention("r1:Журавкино/57-6-102/1821/marriage/4/witness2", "iosaf_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/70/member1", "iosaf_fedorovich"))

person("evdokija_semenovna_4",
       mention("r1:Журавкино/12-1-1385/1834/household/63/member2", "evdokija"),
       mention("r1:Журавкино/12-1-1767/1850/household/71/member3", "evdokija_semenovna"))

person("fedor_klimentovich",
       mention("r1:Журавкино/57-6-65/1808/birth/m1/child", "fedor_klimentovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member11", "fedor_klimentovich"))

person("gavriil_agafonovich",
       mention("r1:Журавкино/57-6-114/1824/birth/m35/godfather", "gavriil_agafonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member4", "gavriil_agafonovich"))

person("irina_jakovlevna_3",
       mention("r1:Журавкино/57-1-400/1828/birth/f19/child", "irina_jakovlevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member7", "irina_jakovlevna"))

person("ksenija_grigorevna",
       mention("r1:Журавкино/57-6-118/1826/birth/f7/child", "ksenija_grigorevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/62/member4", "ksenija_grigorevna"))

person("nadezhda_feofanovna",
       mention("r1:Журавкино/57-6-168/1836/birth/f21/child", "nadezhda_feofanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/77/member6", "nadezhda_feofanovna"))

person("nikolaj_stepanovich",
       mention("r1:Журавкино/57-6-40а/1802/birth/m14/child", "nikolaj_stepanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m18/godfather", "nikolaj_stepanovich"),
       mention("r1:Журавкино/57-6-114/1824/death/m9/deceased", "nikolaj_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/68/member4", "nikolaj_stepanovich"))

person("perfil_jakovlevich",
       mention("r1:Журавкино/12-1-1385/1834/household/66/member8", "perfil_jakovlevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/75/member3", "perfil_jakovlevich"))

person("praskovja_ilinichna",
       mention("r1:Журавкино/57-6-79а/1812/marriage/6/bride", "praskovja_timofeevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/69/member2", "praskovja"),
       mention("r1:Журавкино/12-1-1767/1850/household/79/member2", "praskovja_ilinichna"),
       name=Name(patronymic="Ильинична", aliases=["Тимофеевна"]))

person("vasilij_longinovich",
       mention("r1:Журавкино/12-1-1385/1834/household/63/member11", "vasilij_longinovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/72/member2", "vasilij_longinovich"))

person("aggej_egorovich",
       mention("r1:Журавкино/12-1-1385/1834/household/75/member8", "aggej_egorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member4", "aggej_egorovich"),
       known=[Known(Name(surname="Кульков")), Known(Baptism(Date(1829, 12, 23), place="Журавкино"))])

person("kondratij_leontievich",
       mention("r1:Журавкино/1049-10-90/1800/birth/m7/father", "kondratij_leontievich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m9/godfather", "kondratij_leontievich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m12/godfather", "kondratij_leontievich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m19/godfather", "kondratij_leontievich"))

person("mavra_egorovna_2",
       mention("r1:Журавкино/57-6-105/1822/birth/f7/child", "mavra_egorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member4", "mavra_egorovna"))

# ai: Сын Кондратия Леонтьева: отец назван в записи о рождении 1800 года (мужская № 7). В ревизии
# ai: 1834 года (двор 74) есть и другой Митрофан Кондратьевич, сын Кондратия Артемова.
person("mitrofan_kondratevich",
       mention("r1:Журавкино/1049-10-90/1800/birth/m7/child", "mitrofan_kondratevich"))

# ai: Первая жена Егора Ивановича Кулькова, венчаны в 1811 году. В ревизии 1834 года (двор 75) рядом
# ai: с ним уже вторая жена, но писец оставил ей имя первой, «Наталья».
person("natalja_ivanovna",
       mention("r1:Журавкино/57-6-76/1811/marriage/3/bride", "natalja_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member17", "natalja_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member17", "natalja_ivanovna"))

person("pelageja_davidovna",
       mention("r1:Журавкино/57-1-393/1814/marriage/5/bride", "pelageja_davidovna"),
       mention("r1:Журавкино/57-1-400/1828/death/f8/deceased", "pelageja_davidovna"))

person("praskovja_antonovna",
       mention("r1:Журавкино/627-298-30/1794/marriage/5/bride", "praskovja_antonovna"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member41", "praskovja_antonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/72/member2", "praskovja"))

person("vasilij_emeljanovich",
       mention("r1:Журавкино/12-1-1385/1834/household/74/member4", "vasilij_emeljanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/84/member2", "vasilij_emeljanovich"))

person("anna_vasilevna_3",
       mention("r1:Журавкино/57-6-102/1821/birth/f22/child", "anna_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/79/member6", "anna_vasilevna"))

person("evdokija_nikolaevna",
       mention("r1:Журавкино/12-1-1385/1834/household/80/member6", "evdokija_nikolaevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/90/member6", "evdokija_nikolaevna"))

person("grigorij_ivanovich_8",
       mention("r1:Журавкино/57-1-396/1819/birth/m3/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/death/m3/relative1", "grigorij_ivanovich"))

person("ivan_grigorevich_4",
       mention("r1:Журавкино/57-6-118/1826/birth/m17/child", "ivan_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/77/member8", "ivan_grigorevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/87/member4", "ivan_grigorevich"),
       reject=[Reject(Birth(Date(1826, 2, 15)))])

person("ivan_timofeevich",
       mention("r1:Журавкино/1049-10-85/1799/birth/m4/child", "ivan_timofeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/78/member2", "ivan_timofeevich"))

person("juliana_ivanovna_2",
       mention("r1:Журавкино/12-1-1385/1834/household/77/member2", "juliana"),
       mention("r1:Журавкино/12-1-1767/1850/household/87/member6", "juliana_ivanovna"))

person("mark_ilarionovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m1/child", "markell_ilarionovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/78/member5", "mark_lavrentievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/88/member2", "mark_lavrentievich"),
       name=Name(given="Марк", aliases=["Маркелл", "Лаврентиевич"]))

person("moisej_fedorovich",
       mention("r1:Журавкино/57-1-404/1835/birth/m17/child", "moisej_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/88/member9", "moisej_fedorovich"))

# ai: В ревизии 1834 года (двор 80) ей 12 лет. Пелагея, дочь Николая Александрова, умершая
# ai: 16.08.1827 в возрасте одного года, — другая.
person("pelageja_nikolaevna",
       mention("r1:Журавкино/12-1-1385/1834/household/80/member5", "pelageja_nikolaevna"))

person("timofej_leontievich_3",
       mention("r1:Журавкино/1049-10-85/1799/birth/m4/father", "timofej_leontievich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m14/father", "timofej"),
       mention("r1:Журавкино/57-6-102/1821/death/m5/deceased", "timofej_leontievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/78/member1", "timofej_leontievich"),
       implied("r1:Журавкино/12-1-1767/1850/household/88", "head", "lavrentij_timofeevich"))

person("vasilij_grigorevich_2",
       mention("r1:Журавкино/57-6-124/1827/birth/m26/child", "vasilij_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/76/member5", "vasilij_grigorevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/86/member3", "vasilij_grigorevich"))

person("vasilij_grigorevich_3",
       mention("r1:Журавкино/57-1-396/1819/birth/m3/child", "vasilij_grigorevich"),
       mention("r1:Журавкино/57-6-102/1821/death/m3/deceased", "vasilij_grigorevich"))

person("anna_jakovlevna_3",
       mention("r1:Журавкино/57-6-102/1821/birth/f29/child", "anna_jakovlevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/81/member4", "anna_jakovlevna"))

person("anna_petrovna_2",
       mention("r1:Журавкино/57-1-394/1815/birth/f3/child", "anna_petrovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member5", "anna_petrovna"))

person("avraam_grigorevich",
       mention("r1:Журавкино/12-1-1385/1834/household/85/member9", "avraam_grigorevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/95/member3", "avraam_grigorevich"))

person("darja_petrovna",
       mention("r1:Журавкино/57-6-105/1822/birth/f6/child", "darja_petrovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member6", "darja_petrovna"))

person("efim_mihajlovich_3",
       mention("r1:Журавкино/12-1-1385/1834/household/81/member8", "efim_mihajlovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/34/member3", "efim_mihajlovich"))

person("ekaterina_mihajlovna",
       mention("r1:Журавкино/12-1-1385/1834/household/81/member7", "ekaterina_mihajlovna"),
       mention("r1:Журавкино/57-6-168/1836/death/f5/deceased", "ekaterina_mihajlovna"))

person("evdokija_semenovna_5",
       mention("r1:Журавкино/57-1-394/1815/birth/f5/child", "evdokija_semenovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member3", "evdokija_semenovna"))

person("fedor_trofimovich_2",
       mention("r1:Журавкино/57-1-394/1815/birth/m8/child", "fedor_trofimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/83/member4", "fedor_trofimovich"))

person("feodosija_semenovna_2",
       mention("r1:Журавкино/57-1-391/1810/marriage/2/bride", "feodosija_semenovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member3", "feodosija"))

person("ivan_mihajlovich_4",
       mention("r1:Журавкино/12-1-1385/1834/household/82/member11", "ivan_mihajlovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member8", "ivan_mihajlovich"))

# ai: По родословной других исследователей, вышла за Петра Епифановича Пузыркина из Каргашина; в
# ai: наших записях этого венчания нет.
person("marija_petrovna_puzyrkina",
       mention("r1:Журавкино/57-6-80/1813/birth/f7/child", "marija_petrovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member4", "marija_petrovna"),
       known=[Known(Name(surname="Пузыркина"), Residence("Каргашино"))])

# ai: Родилась около 1774 года: в ревизии 1795 года ей 21. «48» лет в ревизии 1834-го (двор 82), где
# ai: она вдова, — слишком мало.
person("melanija_moiseevna",
       mention("r1:Журавкино/12-1-229/1795/household/29/member14", "melanija_moiseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member2", "melanija"))

person("miron_trofimovich",
       mention("r1:Журавкино/12-1-1385/1834/household/83/member5", "miron_trofimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/93/member1", "miron_trofimovich"))

person("nikolaj_trofimovich",
       mention("r1:Журавкино/57-6-79а/1812/birth/m6/child", "nikolaj_trofimovich"),
       mention("r1:Журавкино/57-6-90/1816/death/m8/deceased", "nikolaj_trofimovich"))

person("petr_semenovich",
       mention("r1:Журавкино/57-6-63/1806/birth/m22/child", "petr_semenovich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m6/deceased", "petr_semenovich"))

person("semen_vasilevich_3",
       mention("r1:Журавкино/57-6-63/1806/birth/m22/father", "semen_vasilevich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m6/relative1", "semen_vasilevich"))

person("agafja_egorovna_2",
       mention("r1:Журавкино/57-6-134/1830/birth/f7/child", "agafja_egorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member7", "agafja_egorovna"))

person("aleksej_fokich",
       mention("r1:Журавкино/12-1-1385/1834/household/86/member11", "aleksej_fokich"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member9", "aleksej_fokich"))

person("andrej_vasilevich_6",
       mention("r1:Журавкино/57-6-153/1833/death/m10/deceased", "andrej_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/93/member1", "andrej_vasilevich"))

person("anton_dmitrievich",
       mention("r1:Журавкино/57-6-148/1832/birth/m2/child", "anton_dmitrievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member10", "anton_dmitrievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member7", "anton_dmitrievich"),
       reject=[Reject(Birth(Date(1832, 1, 8)))])

person("avraam_fedorovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m35/child", "avraam_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member15", "avraam_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/102/member2", "avraam_fedorovich"))

person("efim_dmitrievich",
       mention("r1:Журавкино/57-6-90/1816/death/m11/deceased", "efim_dmitrievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/92/member2", "efim_dmitrievich"))

person("evdokija_vasilevna_3",
       mention("r1:Журавкино/12-1-1385/1834/household/88/member5", "evdokija"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member13", "evdokija_vasilevna"))

person("evdokija_nikitichna_3",
       mention("r1:Журавкино/57-1-395/1817/birth/f3/child", "evdokija_nikitichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member6", "evdokija_nikitichna"))

person("ignatij_ivanovich",
       mention("r1:Журавкино/12-1-229/1795/household/42/member6", "ignatij_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member1", "ignatij_ivanovich"))

person("ivan_petrovich_4",
       mention("r1:Журавкино/57-1-389а/1804/birth/m9/child", "ivan_petrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member8", "ivan_petrovich"))

person("justina_egorovna",
       mention("r1:Журавкино/57-1-396/1819/birth/f18/child", "justina_egorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member5", "justina_egorovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m3/godmother", "justina_egorovna"),
       fixed=[Death(Date(1874, range='between', end_year=1884))])

person("kirill_ivanovich",
       mention("r1:Журавкино/57-6-96/1818/death/m4/deceased", "kirill_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member13", "kirill_ivanovich"))

person("kliment_grigorevich",
       mention("r1:Журавкино/12-1-229/1795/household/42/member3", "kliment_grigorevich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m19/godfather", "kliment_grigorevich"),
       mention("r1:Журавкино/57-6-96/1818/death/m11/deceased", "kliment_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/96/member1", "kliment_grigorevich"))

person("marfa_fokichna",
       mention("r1:Журавкино/57-6-105/1822/birth/f14/child", "marfa_fokichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member4", "marfa_fokichna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f22/godmother", "marfa_fokichna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m4/godmother", "marfa_fokichna"))

# ai: В ревизии 1795 года (двор 23) ей год, значит, родилась около 1794 года. Матрёна Павловна,
# ai: родившаяся 9.11.1796, — её младшая сестра.
person("marija_pavlovna_2",
       mention("r1:Журавкино/12-1-229/1795/household/23/member14", "marija_pavlovna"))

person("mavra_dmitrievna",
       mention("r1:Журавкино/57-1-404/1835/birth/f8/child", "mavra_dmitrievna"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member15", "mavra_dmitrievna"))

person("neonilla_andreevna",
       mention("r1:Журавкино/57-6-148/1832/birth/f21/child", "neonilla_andreevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member10", "neonilla_andreevna"))

person("petr_ilarionovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m13/child", "petr_ilarionovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/89/member6", "petr_lavrentievich"),
       name=Name(aliases=["Лаврентиевич"]))

person("praskovja_avraamovna",
       mention("r1:Журавкино/57-1-391/1810/marriage/10/bride", "praskovja_avraamovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member3", "praskovja"))

person("roman_nikitich",
       mention("r1:Журавкино/12-1-229/1795/household/15/member3", "roman_nikitich"),
       mention("r1:Журавкино/57-6-134/1830/death/m18/deceased", "roman_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member1", "roman_nikitich"),
       mention("r1:Журавкино/12-1-1767/1850/household/104/member20", "roman_nikitich"))

person("stepanida_georgievna",
       mention("r1:Журавкино/57-1-397/1823/birth/f17/child", "stepanida_georgievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member6", "stepanida_egorovna"),
       name=Name(aliases=["Егоровна"]))

person("vasilij_fedotovich",
       mention("r1:Журавкино/12-1-229/1795/household/36/member5", "vasilij_fedotovich"),
       mention("r1:Журавкино/57-1-396/1819/death/m2/deceased", "vasilij_fedotovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/95/member1", "vasilij_fedotovich"))

person("vassa_nikitichna",
       mention("r1:Журавкино/57-6-124/1827/birth/f34/child", "vassa_nikitichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/88/member8", "vassa_nikitichna"))

person("afanasija_afanasievna",
       mention("r1:Журавкино/57-6-124/1827/birth/f45/child", "afanasija_afanasievna"),
       mention("r1:Авдалово/12-1-1386/1834/household/4/member6", "afanasija_afanasievna"))

person("agafja_konstantinovna",
       mention("r1:Журавкино/57-6-105/1822/birth/f4/child", "agafja_konstantinovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/3/member3", "agafja_konstantinovna"))

person("aleksandr_mitrofanovich",
       mention("r1:Журавкино/57-1-393/1814/birth/m9/child", "aleksandr_mitrofanovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member14", "aleksandr_mitrofanovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member13", "aleksandr_mitrofanovich"))

person("anna__2",
       mention("r1:Журавкино/57-6-63/1807/marriage/1/bride", "anna"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member13", "anna"),
       mention("r1:Авдалово/12-1-1386/1834/household/2/member3", "anna"))

person("anton_mitrofanovich",
       mention("r1:Журавкино/57-6-102/1821/birth/m8/child", "anton_mitrofanovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member15", "anton_mitrofanovich"))

person("ekaterina_antonovna_2",
       mention("r1:Журавкино/57-1-395/1817/birth/f16/child", "ekaterina_antonovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member4", "ekaterina_antonovna"))

# ai: Одна девочка записана в книги двух лет подряд: рождение 15.11.1831 (женская № 49) и ещё раз
# ai: 2.01.1832 (женская № 1). Верна первая дата: по второй её крестили бы на другой день после
# ai: смерти: умерла она 3 января. Других дочерей с этим именем у Конона и Лукерьи ревизия 1834 года
# ai: не знает.
person("ekaterina_kononovna",
       mention("r1:Журавкино/57-1-402/1831/birth/f49/child", "ekaterina_kononovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f1/child", "ekaterina_kononovna"),
       mention("r1:Журавкино/57-6-148/1832/death/f1/deceased", "ekaterina_kononovna"),
       reject=[Reject(Birth(Date(1832, 1, 2)), Baptism(Date(1832, 1, 4)))])

person("evdokija_antonovna_2",
       mention("r1:Журавкино/57-6-100/1820/birth/f6/child", "evdokija_antonovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member5", "evdokija_antonovna"))

person("evdokija_egorovna",
       mention("r1:Журавкино/57-1-400/1828/birth/f12/child", "evdokija_egorovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/5/member11", "evdokija_egorovna"))

person("grigorij_grigorevich_3",
       mention("r1:Журавкино/57-6-153/1833/birth/m9/child", "grigorij_grigorevich"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member11", "grigorij_grigorevich"))

person("ivan_iakimovich_4",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member2", "ivan_iakimovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/5/member1", "ivan_iakimovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/4/member1", "ivan_iakimovich"))

person("kliment_kondratevich",
       mention("r1:Журавкино/57-6-118/1826/death/m14/deceased", "kliment_kondratevich"),
       mention("r1:Авдалово/12-1-1386/1834/household/5/member7", "kliment_kondratevich"))

person("lev_fedorovich",
       mention("r1:Журавкино/57-1-393/1814/birth/m5/child", "lev_fedorovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member14", "leontij_fedorovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/2/member4", "leontij_fedorovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/3/groom", "leontij_fedorovich"),
       name=Name(aliases=["Леонтий"]))

# ai: Дочь Артёма Константинова из Авдалова, умерла 6.09.1836, двух лет. Мавра, родившаяся
# ai: 21.04.1837, — её сестра, названная похожим именем.
person("marfa_artemievna",
       mention("r1:Журавкино/57-6-168/1836/death/f14/deceased", "marfa_artemievna"))

person("marija_artemievna",
       mention("r1:Журавкино/57-6-131/1829/birth/f29/child", "marija_artemievna"),
       mention("r1:Авдалово/12-1-1386/1834/household/3/member6", "marija_artemievna"))

person("marina_kononovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f15/child", "marina_kononovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/6/member8", "marina_kononovna"))

person("matrona_ermolaevna",
       mention("r1:Журавкино/57-6-100/1820/birth/f7/child", "matrona_ermolaevna"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member3", "matrona_ermolaevna"))

person("sisoj_fedorovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m27/child", "sisoj_fedorovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member7", "sisoj_fedorovich"))

person("tatjana_grigorevna",
       mention("r1:Журавкино/57-6-105/1822/birth/f1/child", "tatjana_grigorevna"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member10", "tatjana_grigorevna"))

person("trofim_nikitich",
       mention("r1:Журавкино/57-6-148/1832/birth/m25/child", "trofim_nikitich"),
       mention("r1:Авдалово/12-1-1386/1834/household/6/member5", "trofim_nikitich"))

person("zahar_fedorovich",
       mention("r1:Журавкино/57-6-148/1832/birth/m8/child", "zahar_fedorovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member8", "zahar_fedorovich"))

person("glikerija_lukjanovna",
       mention("r1:Журавкино/12-1-1767/1850/household/15/member9", "glikerija_lukjanovna"),
       name=Name(aliases=["Лукерья"]),
       known=[Known(Name(given="Лукерья", surname="Гуськова"), Birth(Date(1845, circa=True)), Death(Date(1894, 10, 1)), Residence("Пичевка"))])

person("mihail_alekseevich_2",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/2/member16", "mihail_alekseevich"))

person("agafja_iakimovna",
       mention("r1:Журавкино/57-6-114/1824/birth/f6/child", "agafja_iakimovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member9", "agafja_iakimovna"))

person("agafja_iakimovna_2",
       mention("r1:Журавкино/57-6-65/1808/birth/f1/child", "agafja_iakimovna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/8/member6", "agafja_iakimovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member5", "agafja_iakimovna"))

person("agapit_jakovlevich",
       mention("r1:Журавкино/57-1-397/1823/birth/m5/child", "agapit_jakovlevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/6/member4", "agapit_jakovlevich"))

person("akilina_kuzminichna_2",
       mention("r1:Журавкино/57-6-102/1821/birth/f12/child", "akilina_kuzminichna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/8/member7", "akilina_kuzminichna"))

person("aleksej_dementievich",
       mention("r1:Журавкино/57-6-90/1816/birth/m9/child", "aleksej_dementievich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/4/member10", "aleksej_dementievich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/8/member10", "aleksej_dementievich"))

person("anastasija_antonovna_4",
       mention("r1:Журавкино/57-6-124/1827/birth/f55/child", "anastasija_antonovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member6", "anastasija_antonovna"))

person("arhipp_efimovich",
       mention("r1:Журавкино/57-6-124/1827/birth/m36/child", "arhipp_efimovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/7/member9", "arhipp_efimovich"))

person("darja_grigorevna",
       mention("r1:Журавкино/1049-10-90/1800/marriage/3/bride", "darja_grigorevna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/8/member4", "darja"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member4", "darja"))

person("dmitrij_zaharovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member15", "dmitrij_zaharovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member10", "dmitrij_zaharovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/3/member7", "dmitrij_zaharovich"),
       fixed=[Residence("Авдалово")])

person("ekaterina_iakimovna",
       mention("r1:Журавкино/57-6-118/1826/birth/f39/child", "ekaterina_iakimovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member10", "ekaterina_iakimovna"))

person("evdokija_grigorevna_2",
       mention("r1:Журавкино/57-6-124/1827/birth/f32/child", "evdokija_grigorevna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/2/member6", "evdokija_grigorevna"))

person("evdokim_fedorovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m43/child", "evdokim_fedorovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/3/member5", "evdokim_fedorovich"))

person("fedor_zaharovich_2",
       mention("r1:Журавкино/57-1-400/1828/birth/m22/child", "fedor_zaharovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/4/member7", "fedor_zaharovich"))

person("feofan_antonovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m41/child", "feofan_antonovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member5", "feofan_antonovich"))

person("hariton_prokopievich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/1/member4", "hariton_prokopievich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/3/member4", "hariton_prokopievich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/5/member3", "hariton_prokopievich"))

person("trofim_ivanovich_2",
       mention("r1:Журавкино/57-6-36/1801/marriage/9/groom", "trofim_ivanovich"),
       implied("r1:Авдалово/12-1-436;Авдалово/1811/household/11", "head", "iakim_trofimovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/8/member1", "trofim_ivanovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member1", "trofim_ivanovich"))

person("ipatij_grigorevich",
       mention("r1:Журавкино/57-6-131/1829/birth/m12/child", "ipatij_grigorevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/2/member11", "ipatij_grigorevich"))

person("irina_fedotovna",
       mention("r1:Журавкино/57-1-402/1831/birth/f17/child", "irina_fedotovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member12", "irina_fedotovna"))

person("ivan_fedorovich_3",
       mention("r1:Журавкино/57-6-134/1830/birth/m43/child", "ivan_fedorovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/3/member6", "ivan_fedorovich"))

person("ivan_makarovich",
       mention("r1:Журавкино/57-6-134/1830/birth/m32/child", "ivan_makarovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member13", "ivan_makarovich"))

person("ivan_trofimovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member4", "ivan_trofimovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/1/member1", "ivan_trofimovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/1/member1", "ivan_trofimovich"))

person("marfa_iakimovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f14/child", "marfa_iakimovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member8", "marfa_iakimovna"))

person("marija_kuzminichna_2",
       mention("r1:Журавкино/57-6-118/1826/birth/f14/child", "marija_kuzminichna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/8/member8", "marija_kuzminichna"))

person("natalja_averkievna",
       mention("r1:Журавкино/57-6-134/1830/birth/f31/child", "natalja_averkievna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/5/member7", "natalja_averkievna"))

person("pelageja_ivanovna_3",
       mention("r1:Журавкино/57-6-90/1816/marriage/4/bride", "pelageja_ivanovna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/7/member6", "pelageja"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member8", "pelageja"))

person("stepanida_iakimovna",
       mention("r1:Журавкино/57-6-96/1818/birth/f18/child", "stepanida_iakimovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member7", "stepanida_iakimovna"))

person("terentij_fedorovich_2",
       mention("r1:Журавкино/57-6-118/1826/birth/m18/child", "terentij_fedorovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/3/member4", "terentij_fedorovich"))

person("tihon_fedorovich",
       mention("r1:Журавкино/57-1-397/1823/birth/m11/child", "tihon_fedorovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/3/member3", "tihon_fedorovich"))

person("timofej_ivanovich_2",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member18", "timofej_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/1/member4", "timofej_ivanovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/1/member6", "timofej_ivanovich"))

person("trofim_ivanovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member17", "trofim_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/1/member3", "trofim_ivanovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/1/member5", "trofim_ivanovich"))

person("akilina_mihajlovna_4",
       mention("r1:Журавкино/57-6-153/1833/birth/f9/child", "akilina_mihajlovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member11", "akilina_mihajlovna"))

person("jakov_ilich",
       mention("r1:Журавкино/57-1-396/1819/birth/m18/child", "jakov_ilich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/7/member5", "jakov_ilich"))

person("nikita_emmanuilovich",
       mention("r1:Журавкино/57-6-153/1833/birth/m27/child", "nikita_manuilovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member7", "nikita_emmanuilovich"),
       name=Name(patronymic="Эммануилович", aliases=["Мануилович"]))

person("salmanida_onufrievna",
       mention("r1:Журавкино/57-1-395/1817/marriage/1/bride", "solomonida_onufrievna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m27/mother", "solomonida_onufrievna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member4", "salmanida"),
       mention("r1:Журавкино/57-1-404/1835/birth/m6/godmother", "solomonida_onufrievna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m32/godmother", "solomonida_onufrievna"))

person("varvara_onisimovna",
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/10/member3", "varvara"),
       mention("r1:Журавкино/57-6-168/1836/birth/m3/mother", "varvara_onisimovna"))

person("aggej_perfilovich",
       mention("r1:Журавкино/57-6-79а/1812/birth/m20/child", "aggej_perfilovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member6", "aggej_perfilovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/11/member5", "aggej_perfilovich"))

person("aleksej_petrovich",
       mention("r1:Журавкино/57-1-394/1815/birth/m9/child", "aleksej_petrovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member12", "aleksej_petrovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/12/member5", "aleksej_petrovich"))

person("ekaterina_petrovna_3",
       mention("r1:Журавкино/57-6-96/1818/birth/f20/child", "ekaterina_petrovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/12/member3", "ekaterina_petrovna"))

person("evdokija_petrovna_2",
       mention("r1:Журавкино/57-1-397/1823/birth/f11/child", "evdokija_petrovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/12/member4", "evdokija_petrovna"))

person("tatjana_savelievna",
       mention("r1:Журавкино/57-6-134/1830/birth/f3/child", "tatjana_savelevna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/11/member3", "tatjana_savelevna"))

person("darja_sergeevna",
       mention("r1:Журавкино/57-6-102/1821/birth/f8/child", "darja_sergeevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m2/godmother", "darja_sergeevna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member6", "darja_sergeevna"))

person("efim_pavlovich_2",
       mention("r1:Журавкино/57-6-102/1821/birth/m1/child", "efim_pavlovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member9", "efim_pavlovich"))

person("ermil_ivanovich",
       mention("r1:Журавкино/57-6-131/1829/birth/m2/child", "ermil_ivanovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/6/member9", "ermil_ivanovich"))

person("evtropij_egorovich",
       mention("r1:Журавкино/57-1-396/1819/birth/m6/child", "evtropij_egorovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/6/member4", "andronik_egorovich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/10/groom", "evtropij_egorovich"),
       name=Name(aliases=["Андроник"]))

person("fedot_sergeevich",
       mention("r1:Журавкино/57-6-153/1833/birth/m15/child", "fedot_sergeevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member13", "fedot_sergeevich"))

person("filipp_savelievich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/4/member1", "filipp_savelevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/4/member1", "filipp_savelevich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m1/godfather", "filipp_savelevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member1", "filipp_savelevich"))

person("georgij_egorovich",
       mention("r1:Журавкино/57-6-79а/1812/birth/m17/child", "georgij_egorovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member6", "egor_egorovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/6/member3", "egor_egorovich"),
       name=Name(aliases=["Егор"]))

person("grigorij_rodionovich_2",
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/3/member6", "grigorij_rodionovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m8/deceased", "grigorij_rodionovich"))

person("irina_sergeevna",
       mention("r1:Журавкино/57-1-396/1819/birth/f13/child", "irina_sergeevna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member5", "irina_sergeevna"))

person("irina_vasilevna_4",
       mention("r1:Журавкино/57-6-96/1818/birth/f7/child", "irina_vasilevna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/2/member2", "irina_vasilevna"))

person("ivan_jakovlevich_4",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/3/member5", "ivan_jakovlevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/3/member3", "ivan_jakovlevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/4/member1", "ivan_jakovlevich"))

person("jakov_kireevich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/3/member2", "jakov_kirillovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/3/member2", "jakov_kirillovich"),
       implied("r1:Авдалово/12-1-1384;part-2/1834/household/4", "head", "ivan_jakovlevich"))

person("kondratij_jakovlevich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/3/member6", "kondratij_jakovlevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/3/member4", "kondratij_jakovlevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/4/member2", "kondratij_jakovlevich"))

person("mihail_sergeevich",
       mention("r1:Журавкино/57-6-114/1824/birth/m34/child", "mihail_sergeevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member10", "mihail_sergeevich"))

person("vasilij_vasilevich_2",
       mention("r1:Журавкино/57-6-124/1827/birth/m52/child", "vasilij_vasilevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member16", "vasilij_vasilevich"))

person("vassa_petrovna",
       mention("r1:Авдалово/627-255-24/1778/marriage/1/bride", "vassa_petrovna"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member2", "vasilisa"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member2", "vasilisa"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("anastasija_filippovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f23/child", "anastasija_filippovna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/1/member9", "anastasija_filippovna"))

person("anna_eliseevna",
       mention("r1:Журавкино/57-6-153/1833/birth/f23/mother", "anna_eliseevna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/1/member6", "anna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m7/godmother", "anna_eliseevna"))

person("avdej_ivanovich",
       mention("r1:Журавкино/57-1-396/1819/birth/m22/child", "avdej_ivanovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/1/member4", "avdej_ivanovich"))

person("feoktist_filippovich",
       mention("r1:Журавкино/57-1-400/1828/birth/m3/child", "feoktist_filippovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/1/member7", "feoktist_filippovich"))

person("hariton_nikiforovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m20/child", "hariton_nikiforovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/2/member11", "hariton_nikiforovich"))

# ai: Имя известно только по отчеству сыновей, Еремея и Егора Михайловичей из Авдалова.
person("mihail",
       implied("r1:Авдалово/12-1-436;Авдалово/1811/household/7", "head", "eremej_mihajlovich"),
       implied("r1:Авдалово/12-1-687;part-2/1816/household/5", "head", "eremej_mihajlovich"),
       implied("r1:Авдалово/12-1-1378;part-2/1834/household/7", "head", "eremej_mihajlovich"),
       known=[Known(Name(given="Михаил"))])

person("iakim_alekseevich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/2/member6", "iakim_alekseevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/3/member8", "iakim_alekseevich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/3/member4", "iakim_alekseevich"))

person("ivan_petrovich_5",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/14/member5", "ivan_petrovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/10/member6", "ivan_petrovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m22/father", "ivan_petrovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/1/member3", "ivan_petrovich"))

person("ksenija_efimovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f5/child", "ksenija_efimovna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/4/member3", "ksenija_efimovna"))

person("lukjan_egorovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/7/member5", "lukjan_egorovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/5/member8", "lukjan_egorovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/7/member4", "lukjan_egorovich"))

person("marina_filippovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f13/child", "marina_filippovna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member11", "marina_filippovna"))

person("merkurij_alekseevich",
       mention("r1:Журавкино/57-1-400/1828/birth/m53/child", "merkurij_alekseevich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/3/member7", "merkurij_alekseevich"))

person("natalja_perfilovna",
       mention("r1:Журавкино/57-6-124/1827/marriage/14/bride", "natalja_perfilovna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/2/member6", "natalja"))

person("neonilla_alekseevna",
       mention("r1:Журавкино/57-6-102/1821/birth/f24/child", "neonilla_alekseevna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/3/member3", "neonilla_alekseevna"))

person("nikifor_afanasievich",
       mention("r1:Журавкино/57-6-124/1827/birth/m22/child", "nikifor_afanasievich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member7", "nikifor_afanasievich"))

person("savva_afanasievich",
       mention("r1:Журавкино/57-1-402/1831/birth/m52/child", "savva_afanasievich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member8", "savelij_afanasievich"),
       name=Name(given="Савелий", aliases=["Савва"]))

person("vassa_afanasievna",
       mention("r1:Журавкино/57-6-131/1829/birth/f33/child", "vassa_afanasievna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member5", "vasilisa_afanasievna"),
       mention("r1:Журавкино/57-6-181/1838/death/f1/deceased", "vassa_afanasievna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("nikifor",
       implied("r1:Авдалово/12-1-437;Авдалово/1811/household/7", "head", "ivan_nikiforovich"),
       implied("r1:Авдалово/12-1-687;part-1/1816/household/7", "head", "ivan_nikiforovich"),
       known=[Known(Name(given="Никифор"))])

person("nikolaj_nikiforovich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/7/member3", "nikolaj_nikiforovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/7/member6", "nikolaj_nikiforovich"))

person("aleksandr_samsonovich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/8/member1", "aleksandr_samsonovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/7/member5", "aleksandr_samsonovich"))

# ai: В одной записи ошибочно «Степанович».
person("ananij_semenovich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/3/member7", "ananij_stepanovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/3/member7", "ananij_semenovich"),
       reject=[Reject(Name(patronymic="Степанович"))])

person("andronik_egorovich",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/9/member11", "andronik_egorovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/8/member15", "andronik_egorovich"))

person("anna_pavlovna_2",
       mention("r1:Журавкино/57-1-391/1810/birth/f17/child", "anna_pavlovna"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member5", "anna_pavlovna"))

person("efimija",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member4", "efimija"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/1/member4", "efimija"))

person("egor_grigorevich_3",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/1/member4", "egor_grigorevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/1/member10", "egor_grigorevich"))

person("egor_stepanovich",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/9/member3", "egor_stepanovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/8/member2", "egor_stepanovich"))

person("evlampija_egorovna",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member5", "evgenija_egorovna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/6/member5", "evlampija_egorovna"),
       name=Name(given="Евлампия", aliases=["Евгения"]))

person("feodosija",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/4/member2", "feodosija"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member2", "feodosija"))

person("egor",
       implied("r1:Авдалово/12-1-687;part-1/1816/household/9", "head", "stepan_egorovich"),
       implied("r1:Авдалово/12-1-1384;part-2/1834/household/8", "head", "stepan_egorovich"))

person("ivan_nikiforovich_2",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/7/member1", "ivan_nikiforovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/7/member1", "ivan_nikiforovich"))

person("kirej_timofeevich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/3/member1", "kirill_timofeevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/3/member1", "kirill_timofeevich"))

person("ksenofont_petrovich",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/10/member6", "ksenofont_petrovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/7/member5", "ksenofont_petrovich"))

person("kuzma_egorovich",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/9/member5", "kuzma_egorovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/8/member5", "kuzma_egorovich"))

# ai: В одной записи ошибочно «Степанович».
person("maksim_semenovich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/3/member9", "maksim_stepanovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/3/member9", "maksim_semenovich"),
       reject=[Reject(Name(patronymic="Степанович"))])

person("marfa",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/2/member2", "mavra"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/3/member2", "marfa"),
       name=Name(given="Марфа", aliases=["Мавра"]))

person("mavra_2",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member3", "mavra"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/6/member2", "mavra"))

person("mihail_sergeevich_2",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/5/member1", "mihail_sergeevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/5/member1", "mihail_sergeevich"))

person("nikolaj_stepanovich_2",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/9/member7", "nikolaj_stepanovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/8/member11", "nikolaj_stepanovich"))

person("pamfil_savelievich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/2/member1", "pamfil_savelevich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/2/member3", "pamfil_savelevich"))

person("pavel_egorovich",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/9/member6", "pavel_egorovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/8/member9", "pavel_egorovich"))

person("petr_andronikovich",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/9/member13", "petr_andronikovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/8/member16", "petr_andronikovich"))

person("petr_jakovlevich",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/10/member1", "petr_jakovlevich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/7/member1", "petr_jakovlevich"))

# ai: В одной записи ошибочно «Степанович».
person("spiridon_semenovich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/3/member8", "spiridon_stepanovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/3/member8", "spiridon_semenovich"),
       reject=[Reject(Name(patronymic="Степанович"))])

person("stepan_egorovich",
       mention("r1:Авдалово/12-1-687;part-1/1816/household/9/member1", "stepan_egorovich"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/8/member1", "stepan_egorovich"))

# ai: В одной записи ошибочно «Степан».
person("semen_kireevich",
       mention("r1:Авдалово/12-1-437;Авдалово/1811/household/3/member3", "stepan_kirillovich"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/3/member6", "semen_kirillovich"),
       reject=[Reject(Name(given="Степан"))])

person("tatjana_ivanovna_5",
       mention("r1:Журавкино/57-1-393/1814/birth/f1/child", "tatjana_ivanovna"),
       mention("r1:Авдалово/12-1-687;part-1/1816/household/6/member11", "tatjana_ivanovna"))

person("vasilij",
       implied("r1:Авдалово/12-1-437;Авдалово/1811/household/1", "head", "grigorij_vasilevich"),
       known=[Known(Name(given="Василий"))])

person("agrippina",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/8/member4", "agrippina"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/2/member3", "agrippina"))

person("agrippina_petrovna",
       mention("r1:Журавкино/57-6-105/1822/birth/f8/child", "agrippina_petrovna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member12", "agrippina_petrovna"))

person("aleksandr_prokopievich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/12/member3", "aleksandr_prokopievich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/9/member2", "aleksandr_prokopievich"))

person("anna_2",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/1/member2", "anna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/1/member2", "anna"))

person("anna_3",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/7/member9", "anna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member2", "anna"))

person("darja",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/9/member2", "darja"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/8/member6", "darja"))

person("dmitrij_florovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/13/member8", "dmitrij_florovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/9/member2", "dmitrij_florovich"))

person("efimija_2",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/13/member3", "efimija"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/9/member5", "efimija"))

person("evdokija_nikiforovna",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/8/member5", "evdokija_nikiforovna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/2/member4", "evdokija_nikiforovna"))

person("evdokija_petrovna_3",
       mention("r1:Журавкино/57-6-52/1805/birth/f10/child", "evdokija_petrovna"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/10/member3", "evdokija_petrovna"))

person("flor_nikiforovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/13/member2", "flor_nikiforovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/9/member1", "flor_nikiforovich"))

person("gerasim_prokopievich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/12/member8", "gerasim_prokopievich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/9/member6", "gerasim_prokopievich"))

person("aleksandr",
       implied("r1:Авдалово/12-1-436;Авдалово/1811/household/12", "head", "karp_aleksandrovich"),
       implied("r1:Авдалово/12-1-687;part-2/1816/household/7", "head", "karp_aleksandrovich"),
       known=[Known(Name(given="Александр"))])

person("ivan_efimovich_7",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/6/member3", "ivan_efimovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/4/member6", "ivan_efimovich"))

person("ivan_nikitich_3",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/13/member3", "ivan_nikitich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/2/member8", "ivan_nikitich"))

person("ivan_prokopievich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/12/member6", "ivan_prokopievich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/9/member4", "ivan_prokopievich"))

person("jakov_nikiforovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/8/member7", "jakov_nikiforovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/2/member10", "jakov_nikiforovich"))

person("justina",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/3/member7", "justina"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/3/member2", "justina"))

person("kirej_nikiforovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/13/member7", "kirill_nikiforovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member5", "kirill_nikiforovich"))

person("lev_evlampievich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/7/member7", "lev_evlampievich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/6/member5", "lev_evlampievich"))

person("marfa_2",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/2/member5", "marfa"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/2/member4", "marfa"))

person("marfa_ivanovna",
       mention("r1:Журавкино/57-1-391/1810/birth/f14/child", "marfa_ivanovna"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/3/member4", "marfa_ivanovna"))

person("marija_isidorovna",
       mention("r1:Журавкино/1049-10-90/1800/marriage/7/bride", "marina_isidorovna"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/3/member2", "marija"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/3/member5", "marija"),
       name=Name(given="Мария", aliases=["Марина"]))

person("nikifor_vasilevich_2",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/13/member1", "nikifor_vasilevich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/7/member1", "nikifor_vasilevich"))

person("nikita_grigorevich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/13/member1", "nikita_grigorevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/2/member9", "nikita"))

person("petr_florovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/13/member9", "petr_florovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/9/member3", "petr_florovich"))

person("petr_prokopievich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/12/member7", "petr_prokopievich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/9/member5", "petr_prokopievich"))

person("prokopij_iakimovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/12/member1", "prokopij_iakimovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/9/member1", "prokopij_iakimovich"))

person("prokopij_petrovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/10/member9", "prokopij_petrovich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/1/member10", "prokopij_petrovich"))

person("semen_prokopievich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/12/member5", "semen_prokopievich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/9/member3", "semen_prokopievich"))

person("tatjana",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/10/member2", "tatjana"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/1/member2", "tatjana"))

person("tatjana_onufrievna",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/4/member5", "tatjana_onufrievna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/4/member3", "tatjana_onufrievna"))

person("timofej_filippovich",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/1/member1", "timofej_filippovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/1/member1", "timofej_filippovich"))

person("akilina",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/7/member2", "akilina"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member2", "akilina"))

person("aleksej_trofimovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/11/member3", "aleksej_trofimovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/8/member8", "aleksej_trofimovich"))

person("anna_ivanovna_3",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/1/member5", "anna_ivanovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/1/member3", "anna_ivanovna"))

person("darja_2",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/5/member2", "darja"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member2", "darja"))

person("efim_ivanovich_3",
       mention("r1:Журавкино/57-1-391/1810/death/m3/deceased", "efim_ivanovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/4/member1", "efim_ivanovich"))

person("efimija_3",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/3/member3", "efimija"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/5/member2", "efimija"))

person("efimija_terentievna",
       mention("r1:Журавкино/627-298-30/1794/birth/f9/child", "efimija_terentevna"),
       mention("r1:Журавкино/57-6-65/1808/marriage/4/bride", "efimija_terentevna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member4", "efimija"),
       mention("r1:Журавкино/57-1-402/1831/death/f9/deceased", "efimija_terentevna"))

person("elena",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member11", "elena"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/12/member2", "elena"))

person("evdokija",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/1/member2", "evdokija"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/1/member2", "evdokija"))

person("evdokija_2",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/9/member5", "evdokija"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/15/member3", "evdokija"))

person("feofilakt",
       mention("r1:Авдалово/3-1-14;part-2/1745/household/1/member3", "feofilakt_filippovich"),
       mention("r1:Авдалово/627-255-24/1778/birth/f5/father", "feofilakt_filippovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/1/member7", "feofilakt"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/3/member11", "feofilakt_filippovich"))

person("hristina",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member14", "hristina"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/4/member2", "hristina"))

person("ksenija_prokopievna",
       mention("r1:Журавкино/57-1-391/1810/birth/f3/child", "ksenija_prokopievna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/3/member7", "ksenija_prokopievna"))

person("marija_2",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/4/member2", "marija"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/7/member2", "marija"))

person("matrona",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/4/member7", "matrona"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/8/member2", "matrona"))

person("matrona_2",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/8/member7", "matrona_iakimovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member6", "matrona_iakimovna"))

person("mavra",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member2", "mavra"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/2/member2", "mavra"))

person("vassa_petrovna_2",
       mention("r1:Журавкино/57-6-68/1809/birth/f7/child", "vassa_petrovna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member13", "vasilisa_petrovna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("agafja_2",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/5/member2", "agafja"),
       mention("r1:Авдалово/12-1-1386/1834/household/4/member2", "agafja"))

person("anna_aleksandrovna",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member3", "anna_aleksandrovna"),
       mention("r1:Журавкино/57-1-397/1823/death/f1/deceased", "anna_aleksandrovna"))

person("dmitrij_semenovich_3",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/1/member4", "dmitrij_semenovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1а/member1", "dmitrij_semenovich"))

person("ekaterina_ermolaevna",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member6", "ekaterina_ermolaevna"),
       mention("r1:Журавкино/57-1-395/1817/death/f10/deceased", "ekaterina_ermolaevna"))

person("ekaterina_petrovna_4",
       mention("r1:Журавкино/57-1-391/1810/birth/f28/child", "ekaterina_petrovna"),
       mention("r1:Журавкино/57-6-90/1816/death/f8/deceased", "ekaterina_petrovna"))

person("evdokija_3",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/2/member2", "evdokija"),
       mention("r1:Авдалово/12-1-1386/1834/household/3/member2", "evdokija"))

person("evdokija_ivanovna_5",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/5/member7", "evdokija_ivanovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/4/member3", "evdokija_ivanovna"))

person("jakov_ivanovich",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/5/member4", "jakov_ivanovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/4/member8", "jakov_ivanovich"))

person("kirill_petrovich",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member9", "kirill_petrovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member11", "kirill_petrovich"))

person("ksenija_mitrofanovna",
       mention("r1:Журавкино/57-6-80/1813/birth/f2/child", "ksenija_mitrofanovna"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member15", "ksenija_mitrofanovna"))

person("marfa_antonovna",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member10", "marfa_antonovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member3", "marfa_antonovna"))

person("pelageja",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/4/member2", "pelageja"),
       mention("r1:Авдалово/12-1-1386/1834/household/5/member2", "pelageja"))

person("praskovja",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member5", "praskovja"),
       mention("r1:Авдалово/12-1-1386/1834/household/7/member2", "praskovja"))

person("praskovja_ermolaevna",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/1/member5", "praskovja_ermolaevna"),
       mention("r1:Авдалово/12-1-1386/1834/household/1/member2", "praskovja_ermolaevna"))

person("praskovja_fedorovna_2",
       mention("r1:Журавкино/57-6-76/1811/birth/f11/child", "praskovja_fedorovna"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/3/member15", "praskovja_fedorovna"))

person("savelij_ivanovich_2",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member8", "savelij_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/4/member7", "savelij_ivanovich"))

person("elena_ivanovna_4",
       mention("r1:Журавкино/57-6-153/1833/birth/f15/mother", "elena_ivanovna"),
       mention("r1:Малышевы Дубровки/57-6-168/1836/marriage/13/bride", "elena_ivanovna"))

person("artemij_vasilevich",
       mention("r1:Анаево/57-1-404/1835/marriage/13/groom", "artemij_vasilevich"),
       known=[Known(Birth(Date(1817)), Death(Date(1858, 2, 23), place="Анаево"), Burial(Date(1858, 2, 25), place="Анаево"), CauseOfDeath("чахотка"))])

person("avgusta_stepanovna",
       mention("r1:Журавкино/57-6-168/1836/birth/m4/mother", "avgusta_stepanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f4/godmother", "avgusta_stepanovna"))

person("elizaveta_grigorevna",
       mention("r1:Журавкино/57-6-90/1816/marriage/5/bride", "elizaveta_grigorevna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/5/member5", "elizaveta"))

person("matvej_longinovich",
       mention("r1:Журавкино/57-6-181/1838/birth/m36/child", "matvej_longinovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/72/member3", "matvej_longinovich"))

person("tatjana_prohorovna",
       mention("r1:Журавкино/57-6-45/1803/birth/f1/child", "tatjana_prohorovna"),
       mention("r1:Журавкино/57-6-80/1813/death/f9/deceased", "tatjana_prohorovna"))

person("vassa_minaevna",
       mention("r1:Журавкино/57-6-118/1826/death/f5/relative1", "vassa_minaevna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f50/godmother", "vassa_minaevna"))

person("anna_efimovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f19/child", "anna_efimovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f23/godmother", "anna_efimovna"))

person("anna_nikonovna",
       mention("r1:Журавкино/12-1-229/1795/household/17/member12", "anna_nikolaevna"),
       mention("r1:Журавкино/12-1-229/1795/household/37/member6", "anna_nikonovna"),
       name=Name(patronymic="Никоновна", aliases=["Николаевна"]))

person("feodosija_borisovna",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member9", "feodosija_borisovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m17/mother", "feodosija_borisovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/8/member4", "falina"),
       mention("r1:Журавкино/57-6-181/1838/birth/f13/mother", "feodosija_borisovna"),
       mention("r1:Журавкино/57-1-406/1840/birth/m5/mother", "feodosija_borisovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/f19/mother", "feodosija_borisovna"),
       name=Name(aliases=["Фалина"]))

person("ksenija_ionovna",
       mention("r1:Журавкино/57-6-153/1833/birth/m21/godmother", "ksenija_ionovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m1/godmother", "ksenija_ionovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f24/godmother", "ksenija_ionovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m42/godmother", "ksenija_ionovna"))

person("marfa_nikolaevna",
       mention("r1:Журавкино/57-1-402/1831/birth/m42/godmother", "marija_nikolaevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/15/member4", "marfa"),
       mention("r1:Журавкино/57-6-181/1838/birth/f39/mother", "marfa_nikolaevna"),
       name=Name(given="Марфа", aliases=["Мария"]))

person("marfa_moiseevna",
       mention("r1:Журавкино/57-6-102/1821/birth/f13/child", "marfa_moiseevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f15/godmother", "marfa_moiseevna"))

person("marija_leontievna_2",
       mention("r1:Журавкино/12-1-229/1795/household/42/member11", "marija_leontievna"),
       mention("r1:Журавкино/12-1-229/1795/household/4/member8", "marija_leontievna"))

person("praskovja_ivanovna_6",
       mention("r1:Журавкино/12-1-229/1795/household/42/member7", "praskovja_ivanovna"),
       mention("r1:Журавкино/12-1-229/1795/household/43/member6", "praskovja_ivanovna"))

person("praskovja_leontievna",
       mention("r1:Журавкино/12-1-229/1795/household/31/member6", "praskovja_leontievna"),
       mention("r1:Журавкино/12-1-229/1795/household/4/member7", "praskovja_leontievna"))

person("grigorij",
       implied("r1:Журавкино/12-1-229/1795/household/42", "head", "ivan_grigorevich"),
       known=[Known(Name(given="Григорий"))])

person("praskovja_jakovlevna",
       mention("r1:Журавкино/57-6-168/1836/birth/m26/mother", "praskovja_jakovlevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m38/mother", "praskovja_jakovlevna"))

person("prohor_antonovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m26/father", "prohor_antonovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m38/father", "prohor_antonovich"))

person("melanija_prokopievna",
       mention("r1:Журавкино/57-6-105/1822/birth/m24/mother", "melanija_prokopievna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f1/godmother", "melanija_prokopievna"),
       mention("r1:Журавкино/57-1-402/1831/death/m10/relative1", "melanija_prokopievna"),
       mention("r1:Журавкино/57-6-181/1838/marriage/2/witness4", "melanija_prokopievna"))

person("zinovija_varfolomeevna",
       mention("r1:Журавкино/57-1-397/1823/birth/f8/godmother", "zinovija_varfolomeevna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/11/witness4", "zinovija_varfolomeevna"),
       mention("r1:Журавкино/57-6-181/1838/marriage/8/witness4", "zinovija_varfolomeevna"),
       fixed=[Residence("Журавкино")])

person("elena_leontievna",
       mention("r1:Журавкино/12-1-229/1795/household/10/member4", "elena_leontievna"),
       mention("r1:Журавкино/12-1-229/1795/household/48/member8", "elena_leontievna"))

# ai: В ревизии 1816 года (Авдалово, двор 6) записана «Анной»: ошибка писца.
person("akilina_daniilovna",
       mention("r1:Журавкино/57-6-76/1811/marriage/7/bride", "akilina_daniilovna"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/6/member4", "anna"),
       reject=[Reject(Name(given="Анна"))])

person("anna_semenovna_3",
       mention("r1:Журавкино/57-6-172/1837/birth/f9/child", "anna_semenovna"),
       mention("r1:Журавкино/57-6-181/1838/death/f2/deceased", "anna_semenovna"))

person("anton_ilarionovich",
       mention("r1:Журавкино/57-1-404/1835/birth/m15/child", "anton_ilarionovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m13/deceased", "anton_ilarionovich"))

person("dmitrij_moiseevich",
       mention("r1:Журавкино/57-6-168/1836/birth/m37/child", "dmitrij_moiseevich"),
       mention("r1:Журавкино/57-6-181/1838/death/m8/deceased", "dmitrij_moiseevich"))

person("elena_artemievna",
       mention("r1:Журавкино/57-6-172/1837/birth/f5/child", "elena_artemievna"),
       mention("r1:Журавкино/57-6-181/1838/death/f5/deceased", "elena_artemievna"))

person("evdokija_ilarionovna",
       mention("r1:Журавкино/57-6-181/1838/birth/f9/child", "evdokija_ilarionovna"),
       mention("r1:Журавкино/57-6-181/1838/death/f7/deceased", "evdokija_ilarionovna"))

person("gordej_stepanovich",
       mention("r1:Журавкино/57-6-181/1838/birth/m2/child", "gordej_stepanovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m17/deceased", "gordej_stepanovich"))

person("matrona_fedotovna_3",
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/13/member9", "matrona_fedotovna"),
       mention("r1:Журавкино/57-6-181/1838/death/f6/deceased", "matrona_fedotovna"),
       fixed=[Residence("Журавкино")])

person("praskovja_evdokimovna",
       mention("r1:Журавкино/57-1-404/1835/birth/f17/child", "praskovja_evdokimovna"),
       mention("r1:Журавкино/57-6-181/1838/death/f12/deceased", "praskovja_evdokimovna"))

person("marija_klimentovna",
       mention("r1:Авдалово/281-1-31/1793/marriage/1/bride", "marija_klimentovna"),
       mention("r1:Журавкино/12-1-229/1795/household/3/member14", "marina_klimentovna"),
       name=Name(aliases=["Марина"]),
       fixed=[Birth(place="Подлясово")])

person("kuzma_ivanovich_2",
       mention("r1:Журавкино/57-1-402/1831/birth/m44/godfather", "kuzma_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m26/godfather", "kuzma_ivanovich"))

person("evdokija_arhippovna",
       mention("r1:Авдалово/281-1-31/1793/birth/f9/godmother", "evdokija_arhippovna"),
       mention("r1:Журавкино/12-1-229/1795/household/14/member5", "evdokija_arhippovna"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f9/godmother", "evdokija_arhippovna"))

person("agafja_egorovna_6",
       mention("r1:Журавкино/57-1-404/1835/birth/f21/godmother", "agafja_egorovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m31/godmother", "agafja_egorovna"))

person("andrej_grigorevich_4",
       mention("r1:Журавкино/57-1-404/1835/birth/m14/godfather", "andrej_grigorevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m39/godfather", "andrej_grigorevich"))

person("evdokija_ivanovna_6",
       mention("r1:Журавкино/57-1-404/1835/birth/m14/godmother", "evdokija_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m40/godmother", "evdokija_ivanovna"))

person("petr_efimovich_3",
       mention("r1:Журавкино/57-1-404/1835/birth/f17/godfather", "petr_efimovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m29/godfather", "petr_efimovich"))

person("tatjana_andreevna_2",
       mention("r1:Журавкино/57-6-168/1836/birth/m2/godmother", "tatjana_andreevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f33/godmother", "tatjana_andreevna"))

person("georgij_pavlovich_2",
       mention("r1:Журавкино/57-6-168/1836/birth/m17/godfather", "georgij_pavlovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f21/godfather", "egor_pavlovich"),
       name=Name(aliases=["Егор"]))

person("natalja_grigorevna",
       mention("r1:Журавкино/57-6-168/1836/birth/m10/godmother", "natalja_grigorevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m34/godmother", "natalja_grigorevna"))

person("akilina_prokopievna",
       mention("r1:Журавкино/12-1-1378/1834/household/2б/member5", "akilina_prokofevna"))

person("evlampij_prokopievich",
       mention("r1:Журавкино/12-1-1378/1834/household/2б/member2", "evlampij_prokofevich"))

# ai: В ревизии 1834 года имя написано «Гарней», ему 12 лет; вероятно, это Гордей.
person("garnej_prokopievich",
       mention("r1:Журавкино/12-1-1378/1834/household/2б/member3", "gordej_prokofevich"))

person("flor",
       mention("r1:Журавкино/350-1-132/1717/household/1/member14", "flor"),
       mention("r1:Журавкино/350-2-1070/1719/household/1/member20", "flor"))

# ai: Отец невесты, Евдокии Ивановны из Крюковки, в венчании 1853 года (№ 10).
person("ivan_andreevich_shotkin",
       mention("r1:Журавкино/57-6-367/1853/marriage/10/relative2", "ivan_andreevich"))

# ai: Отец назван в метрической книге «Георгий», в ревизии «Егор»: это одно имя.
person("efim_egorovich",
       mention("r1:Журавкино/57-6-96/1818/death/m13/deceased", "efim_georgievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/56/member2", "efim_egorovich"),
       name=Name(aliases=["Егорович"]))

person("agafja_vasilevna",
       mention("r1:Журавкино/1049-10-90/1800/marriage/5/bride", "agafja_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/12/member3", "agafja"))

person("darja_kirillovna",
       mention("r1:Журавкино/57-1-391/1810/marriage/6/bride", "darja_kirillovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/60/member4", "darja"))

person("efimija_mihajlovna",
       mention("r1:Журавкино/57-6-225/1841/marriage/16/bride", "efimija_mihajlovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/27/member9", "efimija_mihajlovna"))

person("evdokija_dmitrievna",
       mention("r1:Журавкино/57-6-153/1833/marriage/1/bride", "evdokija_dmitrievna"),
       mention("r1:Журавкино/12-1-1378/1834/household/11/member4", "evdokija"))

person("evdokija_sergeevna",
       mention("r1:Журавкино/57-1-406/1840/marriage/2/bride", "evdokija_sergeevna"),
       mention("r1:Журавкино/57-6-225/1841/birth/f10/mother", "evdokija_sergeevna"))

person("iona",
       mention("r1:Журавкино/57-6-45/1803/birth/m16/child", "iona_ivanovich"),
       mention("r1:Журавкино/57-6-65/1808/death/m5/deceased", "iona_ivanovich"))

person("ksenija_feoktistovna",
       mention("r1:Журавкино/350-2-1074/1762/household/38/member13", "ksenija_feoktistovna"),
       mention("r1:Журавкино/12-1-229/1795/household/42/member4", "ksenija_konstantinovna"),
       name=Name(aliases=["Константиновна"]))

person("mavra_ivanovna",
       mention("r1:Журавкино/57-1-391/1810/marriage/9/bride", "mavra_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member11", "mavra"))

person("mefodij",
       mention("r1:Журавкино/57-1-404/1835/birth/m6/child", "mefodij_makarovich"),
       mention("r1:Журавкино/57-1-405/1839/death/m18/deceased", "mefodij_makarovich"))

person("arhipp",
       mention("r1:Журавкино/57-6-96/1818/birth/m20/child", "arhipp_alekseevich"),
       mention("r1:Журавкино/57-1-396/1819/death/m6/deceased", "arhipp_alekseevich"))

person("pelageja_1820",
       mention("r1:Журавкино/57-6-100/1820/birth/f15/child", "pelageja_ilinichna"),
       mention("r1:Журавкино/57-6-102/1821/death/f2/deceased", "pelageja_ilinichna"))

person("ekaterina",
       mention("r1:Журавкино/57-6-118/1826/birth/f40/child", "ekaterina_petrovna"),
       mention("r1:Журавкино/57-6-124/1827/death/f12/deceased", "ekaterina_petrovna"))

# ai: Родился 1.01.1842 (мужская № 1), умер 16.11.1842 (мужская № 20). В записи о смерти «полгода»,
# ai: хотя прошло десять с половиной месяцев: другого Феоктиста Власовича в книгах нет.
person("feoktist_vlasovich_1842",
       mention("r1:Журавкино/57-1-409/1842/birth/m1/child", "feoktist_vlasovich"),
       mention("r1:Журавкино/57-1-409/1842/death/m20/deceased", "feoktist_vlasovich"))

person("mihail_egorovich_1841",
       mention("r1:Журавкино/57-6-225/1841/birth/m37/child", "mihail_egorovich"),
       mention("r1:Журавкино/57-1-409/1842/death/m17/deceased", "mihail_egorovich"))

# ai: Жена священника Александра Прохоровича, родилась около 1763–1765 года; умерла в 1842 году
# ai: (женская № 20) вдовой, 79 лет.
person("irina_aleksandrovna",
       mention("r1:Журавкино/12-1-511/1815/household/1/member3", "irina_aleksandrovna"),
       mention("r1:Журавкино/57-1-409/1842/death/f20/deceased", "irina_aleksandrovna"))

# ai: Умерла в 1807 году между февралём и апрелем: графа дат на этом листе заклеена при реставрации.
person("evdokija_vasilevna_4",
       mention("r1:Журавкино/57-6-63а/1807/death/f2/deceased", "evdokija_vasilevna"),
       fixed=[Death(Date(1807, 2, 3, range='between', end_year=1807, end_month=4, end_day=19))])

# ai: Умер в 1807 году между февралём и апрелем: графа дат на этом листе заклеена при реставрации.
person("erofej_ignatievich",
       mention("r1:Журавкино/57-6-63а/1807/death/m3/deceased", "erofej_ignatievich"),
       fixed=[Death(Date(1807, 2, 3, range='between', end_year=1807, end_month=4, end_day=19))])

# ai: Умер в 1807 году между февралём и апрелем: графа дат на этом листе заклеена при реставрации.
person("petr_onisimovich",
       mention("r1:Журавкино/57-6-63а/1807/death/m4/deceased", "petr_onisimovich"),
       fixed=[Death(Date(1807, 2, 3, range='between', end_year=1807, end_month=4, end_day=19))])

# ai: Умерла в 1807 году между маем и декабрём: графа дат на этом листе заклеена при реставрации.
person("fevronija_haritonovna",
       mention("r1:Журавкино/57-6-63а/1807/death/f5/deceased", "fevronija_haritonovna"),
       fixed=[Death(Date(1807, 5, 8, range='between', end_year=1807, end_month=12, end_day=3))])

# ai: Умерла в 1807 году между маем и декабрём: графа дат на этом листе заклеена при реставрации.
person("semenovna_1807",
       mention("r1:Журавкино/57-6-63а/1807/death/f6/deceased", "semenovna"),
       fixed=[Death(Date(1807, 5, 8, range='between', end_year=1807, end_month=12, end_day=3))])

# ai: Умер в 1807 году между маем и декабрём: графа дат на этом листе заклеена при реставрации.
# ai: Максим Васильев, умерший 9.03.1805, — другой.
person("maksim_vasilevich_3",
       mention("r1:Журавкино/57-6-63а/1807/death/m11/deceased", "maksim_vasilevich"),
       fixed=[Death(Date(1807, 5, 8, range='between', end_year=1807, end_month=12, end_day=3))])

person("trifilij_zaharovich_1852",
       mention("r1:Журавкино/57-1-425а/1852/birth/m8/father", "trifilij_zaharovich"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f8/father", "trifilij_zaharovich"))

person("praskovja_antonovna_1852",
       mention("r1:Журавкино/57-1-425а/1852/birth/m8/mother", "praskovja_antonovna"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f8/mother", "praskovja_antonovna"))
