# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Burial, Date, Death, Known, Name, Reject, mention, person

# ai: Отец в записи о рождении и в записи о смерти назван по-разному: «Маркев» и «Марков».
person("marja_gavrilovna_markova",
       mention("r1:Журавкино/57-6-498/1866/birth/f10/child", "marija_gavriilovna_markeva"),
       mention("r1:Журавкино/57-6-498/1866/death/f9/deceased", "marija_gavriilovna"),
       name=Name(maiden="Маркова", aliases=["Маркева"]))

# ai: Фамилия при отчестве стоит в одной записи: в 1842 году (№ 8) он «Степан Марков Маркеев». В
# ai: метриках он «Степан» или «Стефан Марков», где «Марков» — отчество, а в ревизиях 1834 (двор 73)
# ai: и 1850 годов (двор 83) «Степан Маркеев».
person("stepan_markovich_markov",
       mention("r1:Журавкино/12-1-229/1795/household/59/member8", "stepan_markovich"),
       mention("r1:Журавкино/57-6-63/1806/marriage/1/groom", "stepan_markovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/f14/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-68/1809/birth/m12/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m2/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m19/godfather", "stepan_markovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m18/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m19/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m12/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f2/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m6/godfather", "stepan_markovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m12/relative1", "stepan_markovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m13/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m14/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f14/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f19/father", "stepan_markovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m51/father", "stepan_markovich"),
       mention("r1:Журавкино/57-6-131/1829/death/m4/relative1", "stepan_markovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member3", "stepan_markovich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/8/relative1", "stepan_markovich_markeev"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member1", "stepan_markovich"),
       name=Name(surname="Марков", aliases=["Маркеев"]))

person("anastasija_stepanovna_markova",
       mention("r1:Журавкино/57-6-63а/1807/birth/f14/child", "anastasija_stepanovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m47/godmother", "anastasija_stepanovna"),
       mention("r1:Вадовские Селищи/57-6-153/1833/marriage/1/bride", "anastasija_stepanovna"),
       name=Name(surname="Маркова", aliases=["Маркеева"]))

person("maksim_stepanovich_markov",
       mention("r1:Журавкино/57-6-68/1809/birth/m12/child", "maksim_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member7", "maksim_stepanovich"),
       name=Name(surname="Марков", aliases=["Маркеев"]))

# ai: В 1837 году отдан в рекруты (ревизия 1850 года, двор 83); в записях 1847 года «военнослужащий»
# ai: (женская № 19) и «отпущенный по билету» (женская № 32). Жена в 1838 году «солдатская жена»
# ai: (женская № 30), с 1841-го «солдатка».
person("gavriil_stepanovich_markov",
       mention("r1:Журавкино/57-6-76/1811/birth/m2/child", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/4/groom", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f27/father", "gavriil_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member8", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m32/father", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m31/relative1", "gavriil_stepanovich"),
       mention("r1:Журавкино/57-6-304/1847/birth/f19/godfather", "gavriil_stepanovich_markeev"),
       mention("r1:Журавкино/57-6-304/1847/birth/f32/father", "gavriil_stepanovich_markev"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member2", "gavriil_stepanovich"),
       name=Name(surname="Марков", aliases=["Маркеев", "Маркев"]))

person("ananij_stepanovich_markov",
       mention("r1:Журавкино/57-6-79а/1812/birth/m19/child", "ananij_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member11", "ananij_stepanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f11/father", "ananij_stepanovich"),
       mention("r1:Журавкино/57-6-245/1843/death/f1/relative1", "ananij_stepanovich_markeev"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member4", "ananij_stepanovich"),
       mention("r1:Журавкино/627-298-56/1880/death/m6/deceased", "ananij_stepanovich_markev"),
       name=Name(surname="Марков", aliases=["Маркеев", "Маркев"]))

person("evtihij_stepanovich_markov",
       mention("r1:Журавкино/57-6-90/1816/birth/m12/child", "evtihij_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member13", "evtihij_stepanovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/8/groom", "evtihij_stepanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f19/father", "evtihij_stepanovich_markeev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m20/father", "evtihij_stepanovich_markeev"),
       mention("r1:Журавкино/57-6-225/1841/death/f15/relative1", "evtihij_stepanovich_markeev"),
       mention("r1:Журавкино/?-?-?/1848/birth/f28/father", "feofan_stepanovich_markov"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member5", "evtihij_stepanovich"),
       mention("r1:Журавкино/57-1-425а/1850/death/m36/relative1", "evtihij_stepanovich_markov"),
       mention("r1:Журавкино/57-1-426/1851/birth/m3/father", "evtihij_stepanovich_markeev"),
       mention("r1:Журавкино/57-6-367/1853/birth/m23/father", "evtihij_stepanovich_markeev"),
       mention("r1:Журавкино/57-6-367/1853/death/m22/relative1", "evtihij_stepanovich_markeev"),
       mention("r1:Журавкино/57-6-498/1866/death/f20/relative1", "feofan_stepanovich_markev"),
       name=Name(surname="Марков", aliases=["Маркеев", "Феофан", "Маркев"]),
       reject=[Reject(Birth(Date(1818, 2, 1)))])

person("agafja_stepanovna_markova",
       mention("r1:Журавкино/57-6-96/1818/birth/f2/child", "agafja_stepanovna"),
       name=Name(surname="Маркова", aliases=["Маркеева"]))

# ai: Сын Степана Марковича, родился 1.11.1821 (мужская № 14); ревизия 1850 года (двор 83) ставит
# ai: 6.11.1821, отец в ней записан «Маркеев». Первая жена, Наталья Григорьевна, умерла 4.04.1851
# ai: (женская № 8); 13.05.1851 венчан с Еленой Ивановной (№ 13). Другой Михаил того же двора, сын
# ai: Гавриила Степановича, умер в 1841 году (мужская № 13).
person("mihail_stepanovich_markov",
       mention("r1:Журавкино/57-6-102/1821/birth/m14/child", "mihail_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member14", "mihail_stepanovich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/8/groom", "mihail_stepanovich_markeev"),
       mention("r1:Журавкино/57-6-245/1843/birth/m15/father", "mihail_stepanovich_markeev"),
       mention("r1:Журавкино/57-6-245/1843/death/m21/relative1", "mihail_stepanovich_markeev"),
       mention("r1:Журавкино/57-1-413/1845/birth/m42/father", "mihail_stepanovich_markeev"),
       mention("r1:Журавкино/57-1-416/1846/death/m12/relative1", "mihail_markeev"),
       mention("r1:Журавкино/?-?-?/1848/birth/m14/father", "mihail_stepanovich_markeev"),
       mention("r1:Журавкино/?-?-?/1848/death/m31/relative1", "mihail_stepanovich_markov"),
       mention("r1:Журавкино/57-1-423/1849/birth/m21/father", "mihail_stepanovich_markeev"),
       mention("r1:Журавкино/57-1-425а/1850/birth/m2/godfather", "mihail_stepanovich_markov"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member8", "mihail_stepanovich"),
       mention("r1:Журавкино/57-1-426/1851/death/f8/relative1", "mihail_stepanovich_markeev"),
       mention("r1:Журавкино/57-1-426/1851/marriage/13/groom", "mihail_stepanovich_markeev"),
       mention("r1:Журавкино/57-1-426/1851/death/m13/relative1", "mihail_stepanovich_markov"),
       name=Name(surname="Марков", aliases=["Маркеев"]),
       fixed=[Birth(Date(1821, 11, 1))])

# ai: Сын Михаила Степановича: родился 24.03.1848, умер 18.08.1848, «полгода».
person("tit_mihajlovich_markov",
       mention("r1:Журавкино/?-?-?/1848/birth/m14/child", "tit_mihajlovich_markeev"),
       mention("r1:Журавкино/?-?-?/1848/death/m31/deceased", "tit_mihajlovich_markov"),
       name=Name(surname="Марков", aliases=["Маркеев"]))

# ai: Урождённая Невешкина, жена Михаила Степановича. Фамилию мужа пишут «Марков» и «Маркеев», её
# ai: саму — «Маркеева».
person("natalja_grigorevna_markova",
       mention("r1:Журавкино/57-1-397/1823/birth/f13/child", "anastasija_grigorevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/62/member3", "natalja_grigorevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f7/godmother", "natalja_grigorevna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f14/godmother", "natalja_grigorevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f3/godmother", "natalja_grigorevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m27/godmother", "natalja_grigorevna_neveshkina"),
       mention("r1:Журавкино/57-1-406/1840/birth/m6/godmother", "natalja_grigorevna_neveshkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f42/godmother", "natalja_grigorevna_neveshkina"),
       mention("r1:Журавкино/57-1-409/1842/marriage/8/bride", "anastasija_grigorevna_neveshkina"),
       mention("r1:Журавкино/57-6-245/1843/birth/m15/mother", "natalja_grigorevna_markeeva"),
       mention("r1:Журавкино/57-1-413/1845/birth/m42/mother", "anastasija_grigorevna_markeeva"),
       mention("r1:Журавкино/?-?-?/1848/birth/m14/mother", "natalja_grigorevna_markeeva"),
       mention("r1:Журавкино/57-1-423/1849/birth/m21/mother", "natalja_grigorevna_markeeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member15", "natalja_grigorevna"),
       mention("r1:Журавкино/57-1-426/1851/death/f8/deceased", "natalja_grigorevna_markeeva"),
       name=Name(given="Наталья", surname="Маркова", maiden="Невешкина", aliases=["Маркеева", "Анастасия"]))

person("matrona_stepanovna_markova",
       mention("r1:Журавкино/57-6-114/1824/birth/f14/child", "matrona_stepanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member5", "matrona_stepanovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f12/godmother", "matrona_stepanovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m32/godmother", "matrona_stepanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f19/godmother", "matrona_stepanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f30/godmother", "matrona_stepanovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/f31/godmother", "matrona_stepanovna"),
       name=Name(surname="Маркова", aliases=["Маркеева"]))

person("jakov_stepanovich_markov",
       mention("r1:Журавкино/57-1-400/1828/birth/m51/child", "jakov_stepanovich"),
       mention("r1:Журавкино/57-6-131/1829/death/m4/deceased", "jakov_stepanovich"),
       name=Name(surname="Марков", aliases=["Маркеев"]))

person("efrosinija_evtihievna_markova",
       mention("r1:Журавкино/?-?-?/1848/birth/f28/child", "efrosinija_feofanovna_markova"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member14", "efrosinija_evtihievna"),
       name=Name(patronymic="Евтихиевна", aliases=["Феофановна", "Маркеева"]))

person("evdokija_ananievna_markova",
       mention("r1:Журавкино/57-6-172/1837/birth/f11/child", "evdokija_ananievna"),
       mention("r1:Журавкино/57-1-423/1849/birth/m21/godmother", "evdokija_ananievna_markeeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member12", "evdokija_ananievna"),
       name=Name(maiden="Маркова"))

# ai: Отец его, Евтихий Степанович, в книгах назван и «Феофаном», поэтому и сын то «Евтихиев», то
# ai: «Феофанов». Поручитель 1880 года (№ 32); жив в августе 1903-го, когда умерла его жена Васса
# ai: Ильинична (женская № 52).
person("gavriil_evtihievich_markov",
       mention("r1:Журавкино/57-6-225/1841/birth/m20/child", "gavriil_evtihievich_markeev"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member6", "gavriil_evtihievich"),
       mention("r1:Журавкино/57-6-441/1860/marriage/6/groom", "gavriil_evtihievich_markeev"),
       mention("r1:Журавкино/57-6-498/1866/birth/f10/father", "gavriil_evtihievich_markev"),
       mention("r1:Журавкино/57-6-498/1866/death/f9/relative1", "gavriil_evtihievich_markov"),
       mention("r1:Журавкино/627-298-56/1880/death/m14/relative1", "gavriil_evtihievich_markev"),
       mention("r1:Журавкино/627-298-56/1880/marriage/32/witness2", "gavriil_feofanovich_markev"),
       mention("r1:Журавкино/57-7-81/1903/death/f52/relative1", "gavriil_feofanovich_kotaev"),
       name=Name(surname="Марков", aliases=["Котаев", "Маркев", "Маркеев", "Феофанович"]),
       known=[Known(Death(Date(1903, 8, 17, range='after')))])

person("mihail_gavriilovich_markov",
       mention("r1:Журавкино/12-1-1385/1834/household/73/member10", "mihail_gavriilovich"),
       mention("r1:Журавкино/57-6-225/1841/death/m13/deceased", "mihail_gavriilovich_markov"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member3", "mihail_gavriilovich"),
       fixed=[Name(aliases=["Маркеев"])])

# ai: Дочь Гавриила Степановича и Евдокии Минаевны: родилась 8.10.1847 (женская № 32), в ревизии
# ai: 1850 года (двор 83) ей 3 года, умерла 9.11.1851 (женская № 45).
person("praskovja_gavriilovna_markova",
       mention("r1:Журавкино/57-6-304/1847/birth/f32/child", "praskovja_gavriilovna_markeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member11", "praskovja_gavriilovna"),
       mention("r1:Журавкино/57-1-426/1851/death/f45/deceased", "praskovja"),
       name=Name(maiden="Маркова", aliases=["Маркеева"]))

# ai: Дочь Гавриила Степановича и Евдокии Минаевны: родилась 1.09.1838 (женская № 30), умерла
# ai: 7.08.1841 (женская № 9), «2 года».
person("marfa_gavriilovna_markova",
       mention("r1:Журавкино/57-6-181/1838/birth/f30/child", "marfa_markeeva"),
       mention("r1:Журавкино/57-6-225/1841/death/f9/deceased", "marfa_gavriilovna"),
       name=Name(maiden="Маркова", aliases=["Маркеева"]))

# ai: Жена Гавриила Степановича. Отчество в большинстве записей «Минаева» или «Минова»; при венчании
# ai: 1827 года (№ 4) она «Иванова», а в записи о смерти дочери Прасковьи в 1843 году (женская № 7)
# ai: «Матвеева», вероятно, по описке.
person("evdokija_minaevna_markova",
       mention("r1:Журавкино/57-6-124/1827/marriage/4/bride", "evdokija_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/73/member9", "evdokija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m32/mother", "evdokija_minaevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f30/mother", "evdokija_minaevna_markeeva"),
       mention("r1:Журавкино/57-6-225/1841/death/f9/relative1", "evdokija_minaevna_markeeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/m27/mother", "evdokija_minaevna_markeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/f31/mother", "evdokija_minaevna_markeva"),
       mention("r1:Журавкино/57-6-245/1843/death/f7/relative1", "evdokija_matveevna_markeva"),
       mention("r1:Журавкино/57-1-413/1845/death/m26/relative1", "evdokija_minaevna_markeeva"),
       mention("r1:Журавкино/57-6-304/1847/birth/f32/mother", "evdokija_minaevna_markeva"),
       mention("r1:Журавкино/?-?-?/1848/birth/f28/godmother", "evdokija_minaevna"),
       mention("r1:Журавкино/57-1-426/1851/death/f45/relative1", "evdokija_minaevna_markeeva"),
       name=Name(surname="Маркова", aliases=["Маркеева", "Маркева", "Матвеевна"]),
       reject=[Reject(Name(patronymic="Ивановна")), Reject(Name(patronymic="Матвеевна"))])

# ai: Марков, родился 14.08.1849; ревизия 1850 года ставит тот же день годом раньше.
person("avraam_mihajlovich",
       mention("r1:Журавкино/57-1-423/1849/birth/m21/child", "avraam_mihajlovich_markeev"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member9", "avraam_mihajlovich"),
       mention("r1:Журавкино/57-1-426/1851/death/m13/deceased", "avraam_mihajlovich_markov"),
       name=Name(surname="Марков", aliases=["Маркеев"]),
       reject=[Reject(Birth(Date(1848, 8, 14)))])

person("david_evtihievich",
       mention("r1:Журавкино/12-1-1767/1850/household/83/member7", "david_evtihievich"),
       mention("r1:Журавкино/57-1-425а/1850/death/m36/deceased", "david_evtihievich_markov"))

# ai: Жена Евтихия Степановича Маркова, который назван и «Феофаном». Умерла 6.12.1866 (женская №
# ai: 20), 50 лет.
person("vasilisa_filippovna",
       mention("r1:Журавкино/57-1-404/1835/marriage/8/bride", "vassa_filippovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f19/mother", "vassa_filippovna_markeeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/m20/mother", "vassa_filippovna_markeeva"),
       mention("r1:Журавкино/?-?-?/1848/birth/f28/mother", "vassa_filippovna_markova"),
       mention("r1:Журавкино/12-1-1767/1850/household/83/member13", "vasilisa_filippovna"),
       mention("r1:Журавкино/57-1-426/1851/birth/m3/mother", "vassa_filippovna_markeeva"),
       mention("r1:Журавкино/57-6-367/1853/birth/m23/mother", "vassa_filippovna_markeeva"),
       mention("r1:Журавкино/57-6-498/1866/death/f20/deceased", "vassa_filippovna_markeva"),
       name=Name(given="Василиса", surname="Маркова", aliases=["Васса", "Маркеева", "Маркева"]))

person("stepan_ivanovich_kotaev",
       mention("r1:Журавкино/57-7-81/1904/birth/m98/child", "stepan_ivanovich_kotaev"),
       mention("r1:Журавкино/card/wwii/memorial-chelovek_donesenie51644486/person", "stepan_ivanovich_markov"),
       mention("r1:Журавкино/card/wwii/memorial-chelovek_donesenie1163793193/person", "stepan_ivanovich_markov"),
       name=Name(surname="Марков", aliases=["Котаев"]),
       known=[Known(Death(Date(1942, 1, 1), place="Татаринцы"), Burial(place="Татаринцы"))])

person("agafja_timofeevna",
       mention("r1:Журавкино/57-7-81/1904/birth/m98/mother", "agafja_timofeevna_kotaeva"),
       mention("r1:Журавкино/57-7-81/1907/birth/m56/mother", "agafja_timofeevna_kotaeva"),
       mention("r1:Журавкино/57-8-87/1909/birth/f25/mother", "agafja_timofeevna_kotaeva"),
       mention("r1:Журавкино/57-8-87/1911/birth/m40/mother", "agafja_timofeevna_kotaeva"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f20/mother", "agafja_timofeevna_kotaeva"),
       name=Name(surname="Маркова", aliases=["Котаева"]))

# ai: Сын Евтихия Степановича и Василисы Филипповны, родился 24.01.1851 (мужская № 3); в этой записи
# ai: фамилия «Маркеев».
person("ignatij_evtihievich_markov",
       mention("r1:Журавкино/57-1-426/1851/birth/m3/child", "ignatij_evtihievich_markeev"),
       name=Name(surname="Марков", aliases=["Маркеев"]))

# ai: Сын Евтихия Степановича и Василисы Филипповны: родился 14.08.1853, умер 23.08.1853 от поноса.
person("andrej_evtihievich_markeev",
       mention("r1:Журавкино/57-6-367/1853/birth/m23/child", "andrej_evtihievich_markeev"),
       mention("r1:Журавкино/57-6-367/1853/death/m22/deceased", "andrej_evtihievich_markeev"),
       name=Name(surname="Марков", aliases=["Маркеев"]))

person("vassa_ilinichna_markeeva",
       mention("r1:Журавкино/57-6-441/1860/marriage/6/bride", "vassa_ilinichna"),
       mention("r1:Журавкино/57-6-498/1866/birth/f10/mother", "vassa_ilinichna_markeva"),
       mention("r1:Журавкино/57-7-81/1903/death/f52/deceased", "vassa_ilinichna_kotaeva"),
       name=Name(surname="Маркова", aliases=["Маркеева", "Котаева"]))

# ai: Когда он отец, пишут «Котаев» (в 1911 году «Катаев»), когда восприемник или свидетель — обычно
# ai: «Марков». Исключений два: в 1905 году (женская № 37) он крестил у брата Онисима Гавриловича
# ai: Котаева, а в 1910-м (мужская № 36) у Гавриила Яковлевича Никулкина, и оба раза записан
# ai: «Котаевым».
person("ivan_gavriilovich_kotaev",
       mention("r1:Журавкино/57-7-81/1903/birth/f105/godfather", "ivan_gavriilovich_markov"),
       mention("r1:Журавкино/57-7-81/1904/birth/f38/godfather", "ivan_gavriilovich_markov"),
       mention("r1:Журавкино/57-7-81/1904/birth/m39/godfather", "ivan_gavriilovich_markov"),
       mention("r1:Журавкино/57-7-81/1904/birth/m98/father", "ivan_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1905/marriage/5/witness4", "ivan_markov"),
       mention("r1:Журавкино/57-7-81/1905/birth/f37/godfather", "ivan_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1906/marriage/38/witness2", "ivan_gavriilovich_markov"),
       mention("r1:Журавкино/57-7-81/1907/birth/m56/father", "ivan_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-7-81/1907/birth/m82/godfather", "ivan_gavriilovich_markov"),
       mention("r1:Журавкино/57-7-81/1907/birth/m90/godfather", "ivan_gavriilovich_markov"),
       mention("r1:Журавкино/57-8-87/1909/birth/f25/father", "ivan_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-8-87/1911/birth/m40/father", "ivan_gavriilovich_kotaev"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f20/father", "ivan_gavriilovich_kotaev"),
       name=Name(aliases=["Котаев"]))

person("ivan_alekseevich_markov",
       mention("r1:Журавкино/57-6-367/1853/birth/f41/father", "ivan_alekseevich_markov"),
       mention("r1:Журавкино/57-6-378/1854/death/f1/relative1", "ivan_alekseevich_markov"),
       mention("r1:Журавкино/57-6-407/1857/birth/m17/father", "ivan_alekseevich_markov"),
       mention("r1:Журавкино/57-1-434/1859/birth/m37/father", "ivan_alekseevich_markov"))

person("pelageja_antonovna_markova",
       mention("r1:Журавкино/57-6-367/1853/birth/f41/mother", "pelageja_antonovna_markova"),
       mention("r1:Журавкино/57-6-407/1857/birth/m17/mother", "pelageja_antonovna_markova"),
       mention("r1:Журавкино/57-1-434/1859/birth/m37/mother", "pelageja_antonovna_markova"))

person("aleksej_ivanovich_markov",
       mention("r1:Журавкино/57-6-397/1856/marriage/3/groom", "aleksej_ivanovich_markov"),
       mention("r1:Журавкино/57-6-422/1858/birth/m8/father", "aleksej_ivanovich_markov"))

person("nadezhda_nikitichna_markova",
       mention("r1:Журавкино/57-6-397/1856/marriage/3/bride", "nadezhda_nikitichna"),
       mention("r1:Журавкино/57-6-422/1858/birth/m8/mother", "nadezhda_nikitichna_markova"))

person("vassa_ivanovna_3",
       mention("r1:Журавкино/57-6-367/1853/birth/f41/child", "vassa_ivanovna_markova"),
       mention("r1:Журавкино/57-6-378/1854/death/f1/deceased", "vassa_ivanovna"))
